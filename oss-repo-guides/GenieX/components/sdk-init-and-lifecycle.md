# SDK initialization and process lifecycle

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files:** 1

## File-by-file explanation

| File | What it owns |
|---|---|
| [`sdk/src/ml.cpp`](../../../../OSS/GenieX/sdk/src/ml.cpp#L1-L317) | Implements the C library's process-level initialization, plugin scan, explicit plugin registration, shutdown, logging callbacks/levels, QAIRT path configuration, memory deallocation, version queries, and plugin/device enumeration. |

## Lifecycle walkthrough

- `geniex_init` sets Windows console encoding, checks the CPU instruction baseline before loading a backend, scans plugins, then locks the QAIRT runtime path. It is explicitly not thread-safe ([`ml.cpp:L78-L103`](../../../../OSS/GenieX/sdk/src/ml.cpp#L78-L103)).
- `geniex_register_plugin` supports statically linked or embedding applications that supply plugin factory functions directly ([`ml.cpp:L105-L117`](../../../../OSS/GenieX/sdk/src/ml.cpp#L105-L117)).
- `geniex_deinit` clears the singleton registry, which destroys model/plugin instances and finally closes dynamic libraries ([`ml.cpp:L119-L137`](../../../../OSS/GenieX/sdk/src/ml.cpp#L119-L137)). A caller must destroy model handles before deinitializing.
- Logging uses a default bridge and allows a client callback plus threshold selection ([`ml.cpp:L139-L157`](../../../../OSS/GenieX/sdk/src/ml.cpp#L139-L157)). Bindings must keep callback objects alive as long as the SDK may call them.
- `geniex_set_qairt_runtime_path` rejects changes after initialization because QNN libraries remain resident across deinit/reinit. A different runtime path requires a fresh process, not just a reset ([`ml.cpp:L159-L181`](../../../../OSS/GenieX/sdk/src/ml.cpp#L159-L181)).
- `geniex_free` is the paired deallocator for memory returned by the SDK ([`ml.cpp:L183-L187`](../../../../OSS/GenieX/sdk/src/ml.cpp#L183-L187)). The plugin/device enumeration functions allocate arrays and define how callers must release them ([`ml.cpp:L193-L317`](../../../../OSS/GenieX/sdk/src/ml.cpp#L193-L317)).

## Model the process state explicitly

Keep a lifecycle chart in your notes:

`uninitialized → initialized/plugins discovered → model handles alive → handles destroyed → deinitialized`

The SDK API says some calls are not thread-safe, and plugin loading is process-wide. A service that creates multiple models concurrently must serialize init/deinit and honor per-model concurrency guarantees; the existence of a registry mutex does not make initialization or every backend operation thread-safe.

## Practice questions

1. What fails if `geniex_set_qairt_runtime_path` is called after `geniex_init`? Why can deinit not make the path mutable again?
2. If init partially scans plugins and one plugin fails, what remains usable and how does the next request distinguish “missing” from “failed to load”?
3. Which returned strings are static plugin-owned strings and which arrays must be freed? Read each API comment and producer.
4. What ordering must a host application use for callback registration, model creation, model destruction, and deinit?
