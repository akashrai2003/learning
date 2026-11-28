# SDK plugin registry and loader

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files:** 2

The registry is the runtime selection seam. The common SDK asks for an implementation by plugin ID; the registry finds or constructs the plugin, and the plugin creates a fresh model object implementing `ILlm` or `IVlm`.

## Files in this component

| File | Explanation |
|---|---|
| [`sdk/include/registry.h`](../../../../OSS/GenieX/sdk/include/registry.h#L1-L104) | Defines `PluginFactory`, load/not-found exception types, and the singleton `Registry`. It owns factories, failed-plugin names, a mutex, and the last dispatched plugin ID. |
| [`sdk/src/registry.cpp`](../../../../OSS/GenieX/sdk/src/registry.cpp#L1-L224) | Implements platform dynamic-library loading, symbol lookup, factory lifecycle, plugin-directory scanning, explicit registration, singleton access, and registry clearing. |

## Lifecycle from directory scan to model object

1. `geniex_init` calls `Registry::instance().scan_plugins()` after checking CPU features. The initializer is in [`ml.cpp`](../../../../OSS/GenieX/sdk/src/ml.cpp#L78-L103).
2. `scan_plugins` reads `GENIEX_PLUGIN_PATH`, otherwise finds the shared-library directory, then searches child plugin folders for the platform-specific library name. Each candidate becomes a `PluginFactory` ([`registry.cpp:L98-L200`](../../../../OSS/GenieX/sdk/src/registry.cpp#L98-L200)).
3. `PluginFactory(path)` loads the shared object/DLL and resolves `create_plugin` and `plugin_id` ([`registry.cpp:L32-L54`](../../../../OSS/GenieX/sdk/src/registry.cpp#L32-L54)). The exported functions use C linkage so the loader does not depend on C++ name mangling; see [`Plugin.h`](../../../../OSS/GenieX/sdk/include/plugin/Plugin.h#L45-L52).
4. The factory caches one `Plugin` instance, but the plugin creates new `ILlm`/`IVlm` model objects for requests. `Registry::get<M>` selects which virtual factory method to call ([`registry.h:L50-L104`](../../../../OSS/GenieX/sdk/include/registry.h#L50-L104)).
5. When the requested plugin changes, `notify_foreign_plugins_locked` calls `on_foreign_plugin_load` on already-cached foreign plugins. The comment explains the hardware reason: process-global resources such as Hexagon FastRPC sessions may conflict. The mutex remains held, so plugin callbacks must not re-enter the registry.
6. `geniex_deinit` clears the registry. `PluginFactory` destroys its cached plugin before closing its dynamic library. Reversing that order would leave virtual destructors and vtables pointing into unloaded code ([`registry.cpp:L73-L96`](../../../../OSS/GenieX/sdk/src/registry.cpp#L73-L96)).

## Ownership and failure model

- The `Registry` owns `unique_ptr<PluginFactory>` values; each factory owns the OS library handle and its cached plugin.
- The model handle returned to a caller is a backend object, not the cached plugin itself. Its destroy operation dispatches through the interface while the plugin library remains loaded.
- A library can fail to open, lack a required symbol, return a null plugin ID, or return a null instance. The scan catches candidate failures, logs them, and records the failed plugin directory so later selection can distinguish “plugin failed to load” from “plugin not installed.”
- `get` serializes registry access with a mutex. This protects the map and last-dispatch state; it does not by itself promise that a model handle supports concurrent generation.
- Plugin IDs are strings. Compare against [`build_config.h`](../../../../OSS/GenieX/sdk/include/build_config.h#L1-L12) and the concrete export in each plugin. The registry does not decide whether a model format is supported; that belongs to the plugin/model loader.

## Read the implementation in this order

1. Read the members and template selection in [`registry.h:L22-L104`](../../../../OSS/GenieX/sdk/include/registry.h#L22-L104). Draw ownership and identify each pointer that is borrowed versus owned.
2. Read the two constructors and destructor in [`registry.cpp:L32-L77`](../../../../OSS/GenieX/sdk/src/registry.cpp#L32-L77). Explain what must be true before `close_library()` runs.
3. Compare Windows and POSIX implementations in [`load_library`](../../../../OSS/GenieX/sdk/src/registry.cpp#L98-L141). `LoadLibraryExW` uses restricted search flags; POSIX uses `dlopen` with `RTLD_NOW | RTLD_LOCAL`.
4. Trace plugin discovery and recovery from a failed plugin in [`scan_plugins`](../../../../OSS/GenieX/sdk/src/registry.cpp#L142-L200).
5. Follow `Registry::get` to `Plugin::create_llm` and then back up to the C ABI bridge in [`llm.cpp`](../../../../OSS/GenieX/sdk/src/llm.cpp#L19-L43).
6. Compare the resource handoff to `LlamaPlugin::on_foreign_plugin_load` and its HTP session helper. Identify which resources are instance-local and which are process-global.

## Contribution drills

- Add a test plan for a plugin directory containing: no libraries, one valid library, a library with a missing symbol, a factory returning null, and two plugins with the same ID. State expected log/error and cleanup behavior.
- Draw the lock graph for `Registry::get`, `notify_foreign_plugins_locked`, and backend switching. Explain why the callback comment forbids re-entry.
- Propose how a plugin capability query could be added without making the base plugin ABI force every backend to support it.
- Explain why `RTLD_LOCAL` and DLL search flags matter when multiple vendor runtimes are loaded in one process.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 20: Backend comparison and inference infrastructure](../../../originals/edge-inference-roadmap/weeks/week-20.md)

### Combined weekly plans
- [Week 29: ExecuTorch export and a host edge baseline](../../../weeks/week-29.md)
- [Week 31: Edge lifecycle, sustained load and optional accelerator survey](../../../weeks/week-31.md)
- [Week 33: Runtime alternatives and deployment choices](../../../weeks/week-33.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
