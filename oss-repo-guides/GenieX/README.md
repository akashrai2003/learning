# GenieX repository traversal guide

This guide walks from the public user API down through the C ABI, plugin boundary, and Qualcomm inference backends, then back up through the CLI, Python, Android, and server surfaces. It is a learning route and file map pinned to one checkout; it is not a claim that every generated, binary, vendored, and test file has received a human line-by-line review.

## Snapshot and scope

| Item | Value |
|---|---|
| Checkout | [`Desktop/OSS/GenieX`](../../../OSS/GenieX) |
| Revision | `cbc93b313d6524b056d67975b8cc9f1f9977727b` |
| Upstream | [qualcomm/GenieX at this revision](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) |
| Working tree | Clean when this guide was written |
| Tracked paths | 609 (`git ls-files` at the revision above) |
| Main languages | Go CLI/server, C/C++ SDK and plugins, Rust model manager, Python ctypes binding, Kotlin/JNI Android binding |
| Important boundary | `third-party/` contains submodule pins; its nested repositories are not part of GenieX's 609-path inventory |
| CUDA | GenieX's own tracked code does not implement CUDA kernels. Its llama.cpp plugin can route through upstream llama.cpp backends; study CUDA in the separate llama.cpp, PyTorch, vLLM, and Basalt guides. |

Agent-Reach is intentionally excluded from this guide set. The other OSS checkouts are covered separately in the [guide index](../README.md).

## First build the mental model

GenieX is a multi-language product around one native contract. The SDK owns stable model/device operations; the plugins own runtime-specific behavior. The CLI, Python package, and Android library are callers of that same contract. The Go server is an additional application layer that translates HTTP requests into model operations.

```mermaid
flowchart TD
    CLI[Go CLI: geniex infer / serve]
    PY[Python: AutoModelForCausalLM]
    AND[Android Kotlin / Java]
    HTTP[OpenAI-compatible HTTP handlers]
    GM[Model manager: Rust]
    FFI[Language FFI surfaces]
    ABI[Public C ABI: sdk/include/geniex.h]
    CORE[SDK core: device, registry, errors, LLM/VLM]
    PLUG[Plugin interface: Plugin / ILlm / IVlm]
    LL[llama.cpp plugin: GGUF, CPU / GPU / Hexagon]
    Q[QAIRT plugin: packaged bundle, Hexagon NPU]
    CLI --> FFI
    PY --> ABI
    AND --> FFI
    HTTP --> FFI
    CLI --> GM
    PY --> GM
    AND --> GM
    FFI --> ABI
    ABI --> CORE
    CORE --> PLUG
    PLUG --> LL
    PLUG --> Q
```

The two plugins are not interchangeable implementations of the same model path. The llama.cpp plugin primarily consumes GGUF and exposes CPU, Adreno, and Hexagon paths through its build/runtime configuration. QAIRT consumes compiled Qualcomm bundles and runs on the NPU. Model format, available operations, profiling, device selection, and failure modes differ. Start with the [SDK overview](../../../OSS/GenieX/sdk/README.md), then read the [runtime notes](../../../OSS/GenieX/notes/run.md).

## Repository map

| Path | Responsibility | Start reading |
|---|---|---|
| `sdk/include/` | Public C ABI, plugin contracts, common types and helpers | [`geniex.h`](../../../OSS/GenieX/sdk/include/geniex.h#L1-L80), [`Plugin.h`](../../../OSS/GenieX/sdk/include/plugin/Plugin.h#L1-L52), [`ILlm.h`](../../../OSS/GenieX/sdk/include/plugin/ILlm.h#L1-L54) |
| `sdk/src/` | Runtime-independent C ABI implementation, registry, device aliases, errors and logging | [`llm.cpp`](../../../OSS/GenieX/sdk/src/llm.cpp#L19-L44), [`registry.cpp`](../../../OSS/GenieX/sdk/src/registry.cpp#L98-L200), [`device.cpp`](../../../OSS/GenieX/sdk/src/device.cpp#L88-L159) |
| `sdk/plugins/llama_cpp/` | llama.cpp-backed LLM/VLM implementation and Qualcomm-specific device setup | [`plugin.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/plugin.cpp#L60-L201), [`llm.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L34-L148) |
| `sdk/plugins/qairt/` | QAIRT-backed LLM/VLM and runtime bridge | [`plugin.cpp`](../../../OSS/GenieX/sdk/plugins/qairt/src/plugin.cpp#L17-L69), [`llm.cpp`](../../../OSS/GenieX/sdk/plugins/qairt/src/llm.cpp#L45-L123) |
| `sdk/model-manager/` | Async model discovery/download, source adapters, resumable transfer, cache metadata, Rust-to-C FFI | [`pull.rs`](../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L29-L85), [`pull.rs`](../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L133-L202) |
| `cli/` | Cobra command tree, model operations, local API server, Go SDK wrapper and release packaging | [`main.go`](../../../OSS/GenieX/cli/cmd/geniex/main.go#L30-L128), [`infer.go`](../../../OSS/GenieX/cli/cmd/geniex/infer.go#L131-L210) |
| `bindings/python/` | Public Python API, native library resolution, ctypes declarations, model manager, streaming | [`auto.py`](../../../OSS/GenieX/bindings/python/geniex/auto.py#L380-L469), [`_lib.py`](../../../OSS/GenieX/bindings/python/geniex/_ffi/_lib.py#L130-L197), [`modeling.py`](../../../OSS/GenieX/bindings/python/geniex/modeling.py#L239-L360) |
| `bindings/go/` | Go-friendly wrapper around the C ABI; allocation and callback conversions | [`llm.go`](../../../OSS/GenieX/bindings/go/llm.go#L1-L145) |
| `bindings/android/` | Kotlin API, JNI bridge, Gradle packaging | [`GenieXSdk.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt), native bridge under `app/src/main/cpp/` |
| `tests/` and `bindings/python/tests/` | API behavior, backend integration, FFI edge cases, device tests | [`tests/README.md`](../../../OSS/GenieX/tests/README.md), Python unit tests under `bindings/python/tests/unit/` |
| `docs/`, `notes/`, `examples/` | User/developer docs, build/run/benchmark playbooks, examples | [build notes](../../../OSS/GenieX/notes/build.md), [benchmark notes](../../../OSS/GenieX/notes/bench.md) |
| `.github/`, `scripts/`, Bazel/CMake/Gradle files | CI, packaging, generated configuration, multi-platform builds | [contribution rules](../../../OSS/GenieX/CONTRIBUTING.md), [build notes](../../../OSS/GenieX/notes/build.md) |

The complete 609-path inventory is in the collapsed appendix at the end. Use it to make sure a study session covers one whole family, not just the files that happen to have familiar names.

The [component index](components/INDEX.md) assigns all 609 tracked paths once across 83 component pages. Each page carries its assigned file set and navigation/symbol map; the public C ABI, process lifecycle, plugin registry, device selection, model-manager transfer path, Python boundary, and LLM/VLM dispatch have focused flow explanations. Start there for the precise subsystem boundary and code links.

Top-level coverage at this revision:

| Area | Tracked paths | What to learn there |
|---|---:|---|
| `cli/` | 166 | Go command surface, API server, wrappers, packaging |
| `sdk/` | 161 | C ABI, common core, both backend plugins, Rust model manager |
| `bindings/` | 125 | Python, Go, and Android language boundaries |
| `docs/` | 58 | User-facing Mintlify documentation |
| `.github/` | 34 | CI, release, and repository automation |
| repository root | 23 | Policies, Bazel entrypoints, metadata and developer guides |
| `tests/` | 23 | API/backend/device integration tests |
| `notes/` | 6 | Build, runtime, benchmark and release playbooks |
| `.claude/` | 4 | Repository-local workflow skills |
| `scripts/` | 4 | Build helpers |
| `examples/` | 3 | SDK and Python starting points |
| `third-party/` | 2 | Submodule declarations/pins; inspect the nested checkout separately |

## End-to-end traversal A: load and generate from Python

Follow one `model.generate(...)` call all the way to a backend and back:

1. **Public factory and input normalization.** [`AutoModelForCausalLM.from_pretrained`](../../../OSS/GenieX/bindings/python/geniex/auto.py#L380-L469) initializes the SDK, resolves a local or hub model, applies runtime hints, selects a plugin/device, classifies LLM versus VLM, constructs a ctypes input structure, and creates a native handle. Write down which decisions belong to the Python convenience layer and which are ultimately revalidated natively.
2. **Native library discovery.** [`load_library`](../../../OSS/GenieX/bindings/python/geniex/_ffi/_lib.py#L130-L196) checks an explicit override, wheel layout, in-tree development layout, then the OS loader. It prepares sibling-library search before opening the SDK because dynamic-linker search behavior differs across Linux and Windows.
3. **ctypes ABI and errors.** [`_bind_all`](../../../OSS/GenieX/bindings/python/geniex/_ffi/_api.py#L166-L220) declares argument and return types before native calls; [`_check`](../../../OSS/GenieX/bindings/python/geniex/_ffi/_api.py#L137-L165) maps integer status codes into Python exceptions. Verify pointer width, string encoding, callback signatures, and output ownership against the C declarations in [`geniex.h`](../../../OSS/GenieX/sdk/include/geniex.h#L616-L795).
4. **C ABI dispatch.** [`geniex_llm_create`](../../../OSS/GenieX/sdk/src/llm.cpp#L19-L43) resolves the plugin, calls its `create`, converts exceptions into stable error codes, and returns an opaque public handle. [`geniex_llm_generate`](../../../OSS/GenieX/sdk/src/llm.cpp#L123-L165) applies callback/UTF-8 handling and profiling around backend generation.
5. **Plugin factory and runtime.** The [`Registry`](../../../OSS/GenieX/sdk/src/registry.cpp#L32-L77) owns plugin factories. It scans plugin directories and resolves the `plugin_id` and `create_plugin` exports in [`scan_plugins`](../../../OSS/GenieX/sdk/src/registry.cpp#L98-L200). The plugin then constructs `LlamaLlm` or `QairtLlm`; follow [`LlamaLlm::create`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L34-L148) into model/context setup and [`LlamaLlm::generate`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp#L252-L584) for decode behavior.
6. **Return, stream, and cleanup.** [`GenieXLLM.generate`](../../../OSS/GenieX/bindings/python/geniex/modeling.py#L329-L458) validates user input, builds sampler/config structures, and chooses blocking or streaming behavior. Read its cleanup and context-manager methods at [`modeling.py`](../../../OSS/GenieX/bindings/python/geniex/modeling.py#L524-L535). Then trace who frees each native allocation and when callback data remains alive.

At each layer, record the input/output contract, owned state, error translation, and one invariant. Useful invariants include: the opaque handle is created by exactly one backend and destroyed through that backend; C-allocated memory is freed with the SDK's matching free function; callback state remains valid until generation returns; and no C++ exception crosses the public C ABI.

## End-to-end traversal B: CLI request and model cache

The CLI shows how a production command combines model management with inference:

1. The Cobra root command registers subcommands and global configuration in [`main.go`](../../../OSS/GenieX/cli/cmd/geniex/main.go#L30-L128).
2. [`infer`](../../../OSS/GenieX/cli/cmd/geniex/infer.go#L131-L210) parses the model/precision request, retrieves or pulls a model, chooses the requested runtime, initializes the SDK, resolves power and device policy, and dispatches LLM versus VLM.
3. [`inferLLM`](../../../OSS/GenieX/cli/cmd/geniex/infer.go#L399-L620) owns the interactive generation loop. Follow prompt acquisition, sampler construction, callback output, cancellation, and SDK cleanup; compare it with the Python API rather than assuming their defaults are identical.
4. The model manager turns a `Hub` and target into a typed `PullIntent` in [`pull.rs`](../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L29-L131). [`pull`](../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L133-L202) plans and fetches artifacts; continue through `source/`, `executor/`, `store.rs`, and `manifest/` to understand provider adapters, resumable chunks, and cache publication.
5. The cache uses an in-flight marker and only publishes its final manifest after the pull succeeds. Trace disk-space checks, cancellation, partial-file cleanup, and retry/resume behavior in [`pull.rs`](../../../OSS/GenieX/sdk/model-manager/src/pull.rs#L193-L277) and the executor files. This is a valuable systems exercise in making interrupted work recoverable.

## Production Python lessons grounded in this repo

Treat the Python binding as a small systems library, not as a thin collection of convenience functions.

- **Separate policy from mechanics.** `auto.py` resolves names, runtime hints, and model type; `modeling.py` owns the user-facing handle behavior; `_ffi/` owns native loading, signatures, and status conversion. Keep new code in the layer that owns its invariant.
- **Make the boundary typed.** Public methods use annotations for optional parameters and union return types. ctypes structures mirror the C ABI in `_ffi/_types.py`; annotate every ABI argument and return value exactly. A wrong `argtypes` or callback signature can corrupt memory while Python appears to work.
- **Validate before entering native code.** `generate` rejects missing prompts and malformed embedding shapes. Do cheap, deterministic shape/range checks at the Python boundary; keep native validation too because the C ABI has callers other than Python.
- **Define ownership and lifetime explicitly.** Copy native output before freeing it; free native output in `finally`; retain Python objects referenced by C pointers in a keepalive collection; close model handles deterministically with a context manager. Never rely on garbage collection to release a device/runtime resource.
- **Design streaming as a concurrency API.** The streamer owns a worker thread, queue, completion signal, and final output. Specify what iteration does on generation error, cancellation, early consumer exit, and native callback failure. Read `generation/streamer.py` beside `modeling.py`.
- **Use narrow exceptions.** Translate native status codes once into stable domain exceptions. Add model name/backend context without swallowing the original cause. Do not turn every failure into `ValueError` or `RuntimeError` if a caller can act differently on not-found, unsupported, invalid input, and unavailable runtime.
- **Make loading deterministic and observable.** The library loader has an explicit precedence and warning when both wheel and development builds exist. Do not hide which binary was selected; log the path and runtime choice at debug level.
- **Keep public APIs boring.** Prefer explicit keyword-only controls, documented defaults, stable return types, and a small number of convenience layers. Compatibility is part of the API; an internal refactor should not silently change `None`, `0`, or default behavior.
- **Test contracts at the cheapest level.** Pure helpers get unit tests; ctypes decisions can be tested with fakes; ABI behavior gets native/API coverage; device/runtime claims need actual target hardware. Follow existing tests under [`bindings/python/tests`](../../../OSS/GenieX/bindings/python/tests) and [`tests/`](../../../OSS/GenieX/tests/).
- **Package the native dependency intentionally.** `setup.py`, `_shared_setup.py`, `_sdk_fetch.py`, and `_geniex_backend.py` cooperate to choose a runtime-specific wheel/backend. Test clean install, editable/in-tree loading, missing binary, wrong architecture, and dependency resolution separately.

Suggested practice: implement a typed pure-Python device-alias parser with table-driven edge cases, then compare it to native [`geniex_resolve_device`](../../../OSS/GenieX/sdk/src/device.cpp#L88-L159). Next, add one validation test to the closest existing unit test. Do not patch the native SDK until you can state the same contract in both languages.

## C, C++, FFI, and low-level systems lessons

GenieX's most instructive C++ design choice is the seam between the stable C interface and replaceable C++ implementations.

1. The public header uses C-compatible structs, fixed-width integers, opaque handles, explicit counts, callbacks, and status codes. Read the [initialization and plugin functions](../../../OSS/GenieX/sdk/include/geniex.h#L169-L221), [device-resolution contract](../../../OSS/GenieX/sdk/include/geniex.h#L356-L433), and [LLM lifecycle/generation API](../../../OSS/GenieX/sdk/include/geniex.h#L616-L795).
2. The internal [`Plugin`, `ILlm`, and `IVlm` interfaces](../../../OSS/GenieX/sdk/include/plugin/Plugin.h#L13-L52) use virtual dispatch, while plugin exports use `extern "C"` so the dynamic loader can find stable symbol names.
3. [`PluginFactory`](../../../OSS/GenieX/sdk/src/registry.cpp#L32-L97) owns the library handle and cached plugin. Understand the destruction order: destroy plugin objects before `dlclose`/`FreeLibrary`, or virtual destructors and vtables can point into unmapped code.
4. The C ABI layer catches C++ exceptions and translates them to numeric errors. It must also validate null pointers, initialize output structs before failure paths, and define who allocates/frees returned memory. Check every API against `geniex_free` and the binding's cleanup code.
5. Backend code should implement runtime-specific behavior behind `ILlm`/`IVlm`, not leak backend-specific types into the public ABI. Optional operations return `PARAM_NOT_SUPPORTED`; callers must preserve this capability distinction instead of pretending every backend supports identical features.
6. Go cgo, Python ctypes, and JNI each have their own allocation, callback, threading, and string rules. For a header change, update every binding together as required by [`CONTRIBUTING.md`](../../../OSS/GenieX/CONTRIBUTING.md).

There are no GenieX-owned CUDA kernels to study in this checkout. For the requested CUDA depth, use the llama.cpp guide for GGML CUDA dispatch and kernels, the vLLM guide for Triton/CUDA serving kernels, the PyTorch guide for ATen/CUDA and stream semantics, and the Basalt guide for explicit C++/CUDA engine design. GenieX is still useful for studying backend ABI design and device/runtime selection.

## Build, test, debug, and contribute

The build graph is intentionally multi-tool: CMake builds/installs the native SDK and plugins; Bazel builds the Go CLI; Gradle packages Android; Python packaging assembles the binding and runtime-specific native artifacts. Follow [`notes/build.md`](../../../OSS/GenieX/notes/build.md) instead of inventing one cross-platform command. Platform and SDK requirements differ, especially QAIRT and Android.

The project documents model-free API/CPU coverage, device-backed tests, and nightly/full matrix paths in [`CONTRIBUTING.md`](../../../OSS/GenieX/CONTRIBUTING.md) and [`notes/build.md`](../../../OSS/GenieX/notes/build.md). This guide does not run them. Before a real contribution:

1. Read the current issue/PR context and agree on large scope before coding.
2. Choose one layer and one behavior. If a public SDK header changes, update the C/C++ core and all language FFI surfaces in the same patch.
3. Add the narrowest regression test at the same layer as the bug, plus hardware validation when the claim depends on QAIRT, Android, or device scheduling.
4. Run the required lint/build/test matrix for every backend/platform the change touches. Report passed, failed, and unrun checks separately; never present static reading as a hardware measurement.
5. Use the repository's Conventional Commit format, scope the area, sign off the commit (DCO), and follow the PR title/body rules. Never edit `third-party/`; upstream patches belong in `sdk/patches/`.

Useful study references:

- [SDK build and test matrix](../../../OSS/GenieX/notes/build.md)
- [Runtime/device selection and profiling](../../../OSS/GenieX/notes/run.md)
- [Benchmark pipeline and interpretation](../../../OSS/GenieX/notes/bench.md)
- [Contribution contract](../../../OSS/GenieX/CONTRIBUTING.md)
- [Python package API](../../../OSS/GenieX/bindings/python/README.md)
- [SDK overview](../../../OSS/GenieX/sdk/README.md)

## A staged traversal plan

Use this sequence; keep a notebook with each stage's boundary diagram, important types, tests, and unresolved questions.

### Stage 1 — public contract and build

Read the root `README.md`, `CONTRIBUTING.md`, `notes/build.md`, `sdk/README.md`, then the public header `sdk/include/geniex.h`. Make a one-page map of each API family (init/log/device, LLM, VLM, model manager, profiling). Learn what is stable and what is a plugin capability.

**Checkpoint:** explain the meaning of an opaque handle, an ABI-stable struct, a callback/user-data pair, a status code, and a matching deallocator.

### Stage 2 — core and plugin lifecycle

Trace `Registry::scan_plugins` → `PluginFactory` → plugin exports → `Plugin::create_llm` → `geniex_llm_create` → `ILlm::create`. Compare dynamic plugin loading on Windows and POSIX. Then trace one error and one destroy path.

**Checkpoint:** draw ownership from library handle to plugin object to model handle; show where exceptions stop and where status codes begin.

### Stage 3 — one backend operation

Follow `LlamaLlm::create` and `generate` in full. Annotate model/context ownership, prompt inputs, sampling state, token callback, profiling, and teardown. Repeat the same outline for QAIRT and list capabilities that differ.

**Checkpoint:** compare the two backend paths without claiming they share model formats, operators, or device semantics.

### Stage 4 — model management and serving

Trace `Hub::resolve` → source adapter → transfer executor → `.inflight` state → final manifest. Then follow a CLI `infer` request and one OpenAI-compatible chat request through validation and streaming response.

**Checkpoint:** describe recovery after a partial download, an unsupported model, a missing runtime, and a consumer disconnect.

### Stage 5 — language bindings

Implement the same read-only operation from Python, Go, and Android in your notes: build inputs, call C, translate errors, convert outputs, free allocations. Read the tests that guard edge cases. Then study Python streaming and model cache helpers.

**Checkpoint:** produce a memory/ownership table for each FFI language and identify where callbacks cross threads.

### Stage 6 — contribution rehearsal

Pick a small behavior with a nearby test. Write a reproducer, locate the owning layer, outline affected bindings, and propose the test/build matrix before changing code. A documentation-only or focused test improvement is a good first contribution if it follows the project's issue and PR rules.

**Checkpoint:** your change explanation names the contract, failure, regression test, supported platforms, and unverified hardware assumptions.

## Complete tracked-path inventory

The list below is generated from `git ls-files` at the pinned revision. It is a path-coverage ledger; the preceding traversal identifies the architecture paths to read deeply. Binary images, lockfiles, generated assets, and nested third-party submodules need different review methods from handwritten source. Expand the list and use your editor's file search to walk it by directory.

<details>
<summary>All 609 tracked paths at cbc93b313d6524b056d67975b8cc9f1f9977727b</summary>

<!-- Generated from git ls-files at cbc93b313d6524b056d67975b8cc9f1f9977727b -->
- [ ] [`.bazelignore`](../../../OSS/GenieX/.bazelignore)
- [ ] [`.bazelrc`](../../../OSS/GenieX/.bazelrc)
- [ ] [`.bazelversion`](../../../OSS/GenieX/.bazelversion)
- [ ] [`.clang-format`](../../../OSS/GenieX/.clang-format)
- [ ] [`.claude/settings.json`](../../../OSS/GenieX/.claude/settings.json)
- [ ] [`.claude/skills/build/SKILL.md`](../../../OSS/GenieX/.claude/skills/build/SKILL.md)
- [ ] [`.claude/skills/geniex/SKILL.md`](../../../OSS/GenieX/.claude/skills/geniex/SKILL.md)
- [ ] [`.claude/skills/release/SKILL.md`](../../../OSS/GenieX/.claude/skills/release/SKILL.md)
- [ ] [`.github/ISSUE_TEMPLATE/bug_report.md`](../../../OSS/GenieX/.github/ISSUE_TEMPLATE/bug_report.md)
- [ ] [`.github/ISSUE_TEMPLATE/feature_request.md`](../../../OSS/GenieX/.github/ISSUE_TEMPLATE/feature_request.md)
- [ ] [`.github/PULL_REQUEST_TEMPLATE/pr_template.md`](../../../OSS/GenieX/.github/PULL_REQUEST_TEMPLATE/pr_template.md)
- [ ] [`.github/actions/changed-files/action.yml`](../../../OSS/GenieX/.github/actions/changed-files/action.yml)
- [ ] [`.github/actions/install-qdc-sdk/action.yml`](../../../OSS/GenieX/.github/actions/install-qdc-sdk/action.yml)
- [ ] [`.github/actions/run-in-ubuntu24/action.yml`](../../../OSS/GenieX/.github/actions/run-in-ubuntu24/action.yml)
- [ ] [`.github/actions/setup-snapdragon-sdks/action.yml`](../../../OSS/GenieX/.github/actions/setup-snapdragon-sdks/action.yml)
- [ ] [`.github/actions/setup-vcvars/action.yml`](../../../OSS/GenieX/.github/actions/setup-vcvars/action.yml)
- [ ] [`.github/actions/version/action.yml`](../../../OSS/GenieX/.github/actions/version/action.yml)
- [ ] [`.github/certs/hexagon/README.md`](../../../OSS/GenieX/.github/certs/hexagon/README.md)
- [ ] [`.github/certs/hexagon/ggml-htp-v1.cer`](../../../OSS/GenieX/.github/certs/hexagon/ggml-htp-v1.cer)
- [ ] [`.github/dependabot.yaml`](../../../OSS/GenieX/.github/dependabot.yaml)
- [ ] [`.github/docker/toolchain-android.Dockerfile`](../../../OSS/GenieX/.github/docker/toolchain-android.Dockerfile)
- [ ] [`.github/docker/toolchain-linux.Dockerfile`](../../../OSS/GenieX/.github/docker/toolchain-linux.Dockerfile)
- [ ] [`.github/scripts/release.js`](../../../OSS/GenieX/.github/scripts/release.js)
- [ ] [`.github/workflows/_build-android-aar.yml`](../../../OSS/GenieX/.github/workflows/_build-android-aar.yml)
- [ ] [`.github/workflows/_build-cli.yml`](../../../OSS/GenieX/.github/workflows/_build-cli.yml)
- [ ] [`.github/workflows/_build-docker.yml`](../../../OSS/GenieX/.github/workflows/_build-docker.yml)
- [ ] [`.github/workflows/_build-python-sdist.yml`](../../../OSS/GenieX/.github/workflows/_build-python-sdist.yml)
- [ ] [`.github/workflows/_build-sdk.yml`](../../../OSS/GenieX/.github/workflows/_build-sdk.yml)
- [ ] [`.github/workflows/_build-toolchain-docker.yml`](../../../OSS/GenieX/.github/workflows/_build-toolchain-docker.yml)
- [ ] [`.github/workflows/_lint.yml`](../../../OSS/GenieX/.github/workflows/_lint.yml)
- [ ] [`.github/workflows/_qdc-test.yml`](../../../OSS/GenieX/.github/workflows/_qdc-test.yml)
- [ ] [`.github/workflows/_test-rust.yml`](../../../OSS/GenieX/.github/workflows/_test-rust.yml)
- [ ] [`.github/workflows/_unit-test.yml`](../../../OSS/GenieX/.github/workflows/_unit-test.yml)
- [ ] [`.github/workflows/accuracy.yml`](../../../OSS/GenieX/.github/workflows/accuracy.yml)
- [ ] [`.github/workflows/bench.yml`](../../../OSS/GenieX/.github/workflows/bench.yml)
- [ ] [`.github/workflows/docs-check.yml`](../../../OSS/GenieX/.github/workflows/docs-check.yml)
- [ ] [`.github/workflows/docs.yml`](../../../OSS/GenieX/.github/workflows/docs.yml)
- [ ] [`.github/workflows/pr-check.yml`](../../../OSS/GenieX/.github/workflows/pr-check.yml)
- [ ] [`.github/workflows/qcom-preflight-checks.yml`](../../../OSS/GenieX/.github/workflows/qcom-preflight-checks.yml)
- [ ] [`.github/workflows/release.yml`](../../../OSS/GenieX/.github/workflows/release.yml)
- [ ] [`.github/workflows/stale-issues.yaml`](../../../OSS/GenieX/.github/workflows/stale-issues.yaml)
- [ ] [`.github/workflows/test.yml`](../../../OSS/GenieX/.github/workflows/test.yml)
- [ ] [`.gitignore`](../../../OSS/GenieX/.gitignore)
- [ ] [`.gitmodules`](../../../OSS/GenieX/.gitmodules)
- [ ] [`.mailmap`](../../../OSS/GenieX/.mailmap)
- [ ] [`.semgrepignore`](../../../OSS/GenieX/.semgrepignore)
- [ ] [`BUILD.bazel`](../../../OSS/GenieX/BUILD.bazel)
- [ ] [`CLAUDE.md`](../../../OSS/GenieX/CLAUDE.md)
- [ ] [`CODE-OF-CONDUCT.md`](../../../OSS/GenieX/CODE-OF-CONDUCT.md)
- [ ] [`CODEOWNERS`](../../../OSS/GenieX/CODEOWNERS)
- [ ] [`CONTRIBUTING.md`](../../../OSS/GenieX/CONTRIBUTING.md)
- [ ] [`GenieX-Logo-Hor-1-Black.png`](../../../OSS/GenieX/GenieX-Logo-Hor-1-Black.png)
- [ ] [`GenieX-Logo-Hor-1-White.png`](../../../OSS/GenieX/GenieX-Logo-Hor-1-White.png)
- [ ] [`LICENSE`](../../../OSS/GenieX/LICENSE)
- [ ] [`MODULE.bazel`](../../../OSS/GenieX/MODULE.bazel)
- [ ] [`MODULE.bazel.lock`](../../../OSS/GenieX/MODULE.bazel.lock)
- [ ] [`NOTICE`](../../../OSS/GenieX/NOTICE)
- [ ] [`README.md`](../../../OSS/GenieX/README.md)
- [ ] [`README_zh-CN.md`](../../../OSS/GenieX/README_zh-CN.md)
- [ ] [`SECURITY.md`](../../../OSS/GenieX/SECURITY.md)
- [ ] [`bindings/android/.gitignore`](../../../OSS/GenieX/bindings/android/.gitignore)
- [ ] [`bindings/android/README.md`](../../../OSS/GenieX/bindings/android/README.md)
- [ ] [`bindings/android/app/build.gradle.kts`](../../../OSS/GenieX/bindings/android/app/build.gradle.kts)
- [ ] [`bindings/android/app/extLibs/arm64-v8a/libomp.so`](../../../OSS/GenieX/bindings/android/app/extLibs/arm64-v8a/libomp.so)
- [ ] [`bindings/android/app/src/main/AndroidManifest.xml`](../../../OSS/GenieX/bindings/android/app/src/main/AndroidManifest.xml)
- [ ] [`bindings/android/app/src/main/cpp/CMakeLists.txt`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/CMakeLists.txt)
- [ ] [`bindings/android/app/src/main/cpp/android_utils.cpp`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/android_utils.cpp)
- [ ] [`bindings/android/app/src/main/cpp/android_utils.h`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/android_utils.h)
- [ ] [`bindings/android/app/src/main/cpp/geniex_sdk.cpp`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/geniex_sdk.cpp)
- [ ] [`bindings/android/app/src/main/cpp/jni_cb.cpp`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/jni_cb.cpp)
- [ ] [`bindings/android/app/src/main/cpp/jni_cb.h`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/jni_cb.h)
- [ ] [`bindings/android/app/src/main/cpp/jniutils.cpp`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/jniutils.cpp)
- [ ] [`bindings/android/app/src/main/cpp/jniutils.h`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/jniutils.h)
- [ ] [`bindings/android/app/src/main/cpp/llm_bridge_jni.cpp`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/llm_bridge_jni.cpp)
- [ ] [`bindings/android/app/src/main/cpp/model_manager_jni.cpp`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/model_manager_jni.cpp)
- [ ] [`bindings/android/app/src/main/cpp/qnn/CMakeLists.txt`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/qnn/CMakeLists.txt)
- [ ] [`bindings/android/app/src/main/cpp/vlm_bridge_jni.cpp`](../../../OSS/GenieX/bindings/android/app/src/main/cpp/vlm_bridge_jni.cpp)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/GenieXSdk.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/LlmWrapper.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/LlmWrapper.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/ModelManagerWrapper.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/ModelManagerWrapper.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/VlmWrapper.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/VlmWrapper.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatMessage.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatMessage.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatTemplateGrammar.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ChatTemplateGrammar.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ChipsetInfo.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ChipsetInfo.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/CreateInputBase.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/CreateInputBase.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/FileProgress.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/FileProgress.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/GenerationConfig.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/GenerationConfig.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/GrammarTrigger.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/GrammarTrigger.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/HubModel.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/HubModel.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/HubSource.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/HubSource.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/InputPluginBase.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/InputPluginBase.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LLMTokenCallback.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LLMTokenCallback.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmApplyChatTemplateOutput.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmApplyChatTemplateOutput.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmCreateInput.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmCreateInput.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmGenerateResult.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmGenerateResult.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmStreamResult.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/LlmStreamResult.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelConfig.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelConfig.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelDetail.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelDetail.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPaths.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPaths.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPullInput.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelPullInput.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelQuery.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelQuery.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelType.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ModelType.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/PrecisionCandidate.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/PrecisionCandidate.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ProfilingData.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ProfilingData.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/SamplerConfig.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/SamplerConfig.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/ToolCall.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/ToolCall.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCapabilities.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCapabilities.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmChatMessage.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmChatMessage.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmContent.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmContent.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCreateInput.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/bean/VlmCreateInput.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/callback/DownloadProgressCallback.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/callback/DownloadProgressCallback.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/jni/LLm.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/jni/LLm.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/jni/ModelManager.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/jni/ModelManager.kt)
- [ ] [`bindings/android/app/src/main/java/com/geniex/sdk/jni/Vlm.kt`](../../../OSS/GenieX/bindings/android/app/src/main/java/com/geniex/sdk/jni/Vlm.kt)
- [ ] [`bindings/android/build.gradle.kts`](../../../OSS/GenieX/bindings/android/build.gradle.kts)
- [ ] [`bindings/android/gradle.properties`](../../../OSS/GenieX/bindings/android/gradle.properties)
- [ ] [`bindings/android/gradle/libs.versions.toml`](../../../OSS/GenieX/bindings/android/gradle/libs.versions.toml)
- [ ] [`bindings/android/gradle/wrapper/gradle-wrapper.jar`](../../../OSS/GenieX/bindings/android/gradle/wrapper/gradle-wrapper.jar)
- [ ] [`bindings/android/gradle/wrapper/gradle-wrapper.properties`](../../../OSS/GenieX/bindings/android/gradle/wrapper/gradle-wrapper.properties)
- [ ] [`bindings/android/gradlew`](../../../OSS/GenieX/bindings/android/gradlew)
- [ ] [`bindings/android/gradlew.bat`](../../../OSS/GenieX/bindings/android/gradlew.bat)
- [ ] [`bindings/android/pom.xml`](../../../OSS/GenieX/bindings/android/pom.xml)
- [ ] [`bindings/android/settings.gradle.kts`](../../../OSS/GenieX/bindings/android/settings.gradle.kts)
- [ ] [`bindings/go/BUILD.bazel`](../../../OSS/GenieX/bindings/go/BUILD.bazel)
- [ ] [`bindings/go/common.go`](../../../OSS/GenieX/bindings/go/common.go)
- [ ] [`bindings/go/common_test.go`](../../../OSS/GenieX/bindings/go/common_test.go)
- [ ] [`bindings/go/crash_handler.c`](../../../OSS/GenieX/bindings/go/crash_handler.c)
- [ ] [`bindings/go/device.go`](../../../OSS/GenieX/bindings/go/device.go)
- [ ] [`bindings/go/go.mod`](../../../OSS/GenieX/bindings/go/go.mod)
- [ ] [`bindings/go/helpers.go`](../../../OSS/GenieX/bindings/go/helpers.go)
- [ ] [`bindings/go/llm.go`](../../../OSS/GenieX/bindings/go/llm.go)
- [ ] [`bindings/go/ml.go`](../../../OSS/GenieX/bindings/go/ml.go)
- [ ] [`bindings/go/model_manager.go`](../../../OSS/GenieX/bindings/go/model_manager.go)
- [ ] [`bindings/go/model_manager_test.go`](../../../OSS/GenieX/bindings/go/model_manager_test.go)
- [ ] [`bindings/go/vlm.go`](../../../OSS/GenieX/bindings/go/vlm.go)
- [ ] [`bindings/python-llama-cpp/.gitignore`](../../../OSS/GenieX/bindings/python-llama-cpp/.gitignore)
- [ ] [`bindings/python-llama-cpp/setup.py`](../../../OSS/GenieX/bindings/python-llama-cpp/setup.py)
- [ ] [`bindings/python-qairt/.gitignore`](../../../OSS/GenieX/bindings/python-qairt/.gitignore)
- [ ] [`bindings/python-qairt/setup.py`](../../../OSS/GenieX/bindings/python-qairt/setup.py)
- [ ] [`bindings/python/.gitignore`](../../../OSS/GenieX/bindings/python/.gitignore)
- [ ] [`bindings/python/BUILD.bazel`](../../../OSS/GenieX/bindings/python/BUILD.bazel)
- [ ] [`bindings/python/BUILD.md`](../../../OSS/GenieX/bindings/python/BUILD.md)
- [ ] [`bindings/python/LICENSE`](../../../OSS/GenieX/bindings/python/LICENSE)
- [ ] [`bindings/python/MANIFEST.in`](../../../OSS/GenieX/bindings/python/MANIFEST.in)
- [ ] [`bindings/python/README.md`](../../../OSS/GenieX/bindings/python/README.md)
- [ ] [`bindings/python/_geniex_backend.py`](../../../OSS/GenieX/bindings/python/_geniex_backend.py)
- [ ] [`bindings/python/_sdk_fetch.py`](../../../OSS/GenieX/bindings/python/_sdk_fetch.py)
- [ ] [`bindings/python/_shared_setup.py`](../../../OSS/GenieX/bindings/python/_shared_setup.py)
- [ ] [`bindings/python/geniex/__init__.py`](../../../OSS/GenieX/bindings/python/geniex/__init__.py)
- [ ] [`bindings/python/geniex/_ffi/__init__.py`](../../../OSS/GenieX/bindings/python/geniex/_ffi/__init__.py)
- [ ] [`bindings/python/geniex/_ffi/_api.py`](../../../OSS/GenieX/bindings/python/geniex/_ffi/_api.py)
- [ ] [`bindings/python/geniex/_ffi/_lib.py`](../../../OSS/GenieX/bindings/python/geniex/_ffi/_lib.py)
- [ ] [`bindings/python/geniex/_ffi/_types.py`](../../../OSS/GenieX/bindings/python/geniex/_ffi/_types.py)
- [ ] [`bindings/python/geniex/_progress.py`](../../../OSS/GenieX/bindings/python/geniex/_progress.py)
- [ ] [`bindings/python/geniex/_version.py`](../../../OSS/GenieX/bindings/python/geniex/_version.py)
- [ ] [`bindings/python/geniex/auto.py`](../../../OSS/GenieX/bindings/python/geniex/auto.py)
- [ ] [`bindings/python/geniex/chat_template.py`](../../../OSS/GenieX/bindings/python/geniex/chat_template.py)
- [ ] [`bindings/python/geniex/cli.py`](../../../OSS/GenieX/bindings/python/geniex/cli.py)
- [ ] [`bindings/python/geniex/generation/__init__.py`](../../../OSS/GenieX/bindings/python/geniex/generation/__init__.py)
- [ ] [`bindings/python/geniex/generation/config.py`](../../../OSS/GenieX/bindings/python/geniex/generation/config.py)
- [ ] [`bindings/python/geniex/generation/output.py`](../../../OSS/GenieX/bindings/python/geniex/generation/output.py)
- [ ] [`bindings/python/geniex/generation/streamer.py`](../../../OSS/GenieX/bindings/python/geniex/generation/streamer.py)
- [ ] [`bindings/python/geniex/model_manager.py`](../../../OSS/GenieX/bindings/python/geniex/model_manager.py)
- [ ] [`bindings/python/geniex/modeling.py`](../../../OSS/GenieX/bindings/python/geniex/modeling.py)
- [ ] [`bindings/python/geniex/tokenizer.py`](../../../OSS/GenieX/bindings/python/geniex/tokenizer.py)
- [ ] [`bindings/python/pyproject.toml`](../../../OSS/GenieX/bindings/python/pyproject.toml)
- [ ] [`bindings/python/setup.py`](../../../OSS/GenieX/bindings/python/setup.py)
- [ ] [`bindings/python/tests/__init__.py`](../../../OSS/GenieX/bindings/python/tests/__init__.py)
- [ ] [`bindings/python/tests/conftest.py`](../../../OSS/GenieX/bindings/python/tests/conftest.py)
- [ ] [`bindings/python/tests/test_cli.py`](../../../OSS/GenieX/bindings/python/tests/test_cli.py)
- [ ] [`bindings/python/tests/test_local_aihub_pull.py`](../../../OSS/GenieX/bindings/python/tests/test_local_aihub_pull.py)
- [ ] [`bindings/python/tests/test_model_manager.py`](../../../OSS/GenieX/bindings/python/tests/test_model_manager.py)
- [ ] [`bindings/python/tests/test_progress.py`](../../../OSS/GenieX/bindings/python/tests/test_progress.py)
- [ ] [`bindings/python/tests/unit/test_chat_template_grammar.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_chat_template_grammar.py)
- [ ] [`bindings/python/tests/unit/test_cli_load_banner.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_cli_load_banner.py)
- [ ] [`bindings/python/tests/unit/test_decide_ffi.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_decide_ffi.py)
- [ ] [`bindings/python/tests/unit/test_ensure_cached.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_ensure_cached.py)
- [ ] [`bindings/python/tests/unit/test_error_messages.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_error_messages.py)
- [ ] [`bindings/python/tests/unit/test_modeling_decode.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_modeling_decode.py)
- [ ] [`bindings/python/tests/unit/test_qairt_coerce.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_qairt_coerce.py)
- [ ] [`bindings/python/tests/unit/test_quant_validation.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_quant_validation.py)
- [ ] [`bindings/python/tests/unit/test_sampler_config.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_sampler_config.py)
- [ ] [`bindings/python/tests/unit/test_sdk_variant.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_sdk_variant.py)
- [ ] [`bindings/python/tests/unit/test_streamer.py`](../../../OSS/GenieX/bindings/python/tests/unit/test_streamer.py)
- [ ] [`bindings/sync_siblings.py`](../../../OSS/GenieX/bindings/sync_siblings.py)
- [ ] [`cli/BUILD.bazel`](../../../OSS/GenieX/cli/BUILD.bazel)
- [ ] [`cli/README.md`](../../../OSS/GenieX/cli/README.md)
- [ ] [`cli/README_zh.md`](../../../OSS/GenieX/cli/README_zh.md)
- [ ] [`cli/cmd/geniex/BUILD.bazel`](../../../OSS/GenieX/cli/cmd/geniex/BUILD.bazel)
- [ ] [`cli/cmd/geniex/common/BUILD.bazel`](../../../OSS/GenieX/cli/cmd/geniex/common/BUILD.bazel)
- [ ] [`cli/cmd/geniex/common/console_other.go`](../../../OSS/GenieX/cli/cmd/geniex/common/console_other.go)
- [ ] [`cli/cmd/geniex/common/console_windows.go`](../../../OSS/GenieX/cli/cmd/geniex/common/console_windows.go)
- [ ] [`cli/cmd/geniex/common/error.go`](../../../OSS/GenieX/cli/cmd/geniex/common/error.go)
- [ ] [`cli/cmd/geniex/common/error_test.go`](../../../OSS/GenieX/cli/cmd/geniex/common/error_test.go)
- [ ] [`cli/cmd/geniex/common/log.go`](../../../OSS/GenieX/cli/cmd/geniex/common/log.go)
- [ ] [`cli/cmd/geniex/common/process.go`](../../../OSS/GenieX/cli/cmd/geniex/common/process.go)
- [ ] [`cli/cmd/geniex/common/process_test.go`](../../../OSS/GenieX/cli/cmd/geniex/common/process_test.go)
- [ ] [`cli/cmd/geniex/common/repl.go`](../../../OSS/GenieX/cli/cmd/geniex/common/repl.go)
- [ ] [`cli/cmd/geniex/common/sdk.go`](../../../OSS/GenieX/cli/cmd/geniex/common/sdk.go)
- [ ] [`cli/cmd/geniex/common/util_linux.go`](../../../OSS/GenieX/cli/cmd/geniex/common/util_linux.go)
- [ ] [`cli/cmd/geniex/common/util_windows.go`](../../../OSS/GenieX/cli/cmd/geniex/common/util_windows.go)
- [ ] [`cli/cmd/geniex/config.go`](../../../OSS/GenieX/cli/cmd/geniex/config.go)
- [ ] [`cli/cmd/geniex/decide.go`](../../../OSS/GenieX/cli/cmd/geniex/decide.go)
- [ ] [`cli/cmd/geniex/decide_test.go`](../../../OSS/GenieX/cli/cmd/geniex/decide_test.go)
- [ ] [`cli/cmd/geniex/help.go`](../../../OSS/GenieX/cli/cmd/geniex/help.go)
- [ ] [`cli/cmd/geniex/infer.go`](../../../OSS/GenieX/cli/cmd/geniex/infer.go)
- [ ] [`cli/cmd/geniex/infer_test.go`](../../../OSS/GenieX/cli/cmd/geniex/infer_test.go)
- [ ] [`cli/cmd/geniex/main.go`](../../../OSS/GenieX/cli/cmd/geniex/main.go)
- [ ] [`cli/cmd/geniex/model.go`](../../../OSS/GenieX/cli/cmd/geniex/model.go)
- [ ] [`cli/cmd/geniex/model_test.go`](../../../OSS/GenieX/cli/cmd/geniex/model_test.go)
- [ ] [`cli/cmd/geniex/run.go`](../../../OSS/GenieX/cli/cmd/geniex/run.go)
- [ ] [`cli/cmd/geniex/run_test.go`](../../../OSS/GenieX/cli/cmd/geniex/run_test.go)
- [ ] [`cli/cmd/geniex/serve.go`](../../../OSS/GenieX/cli/cmd/geniex/serve.go)
- [ ] [`cli/cmd/geniex/serve_test.go`](../../../OSS/GenieX/cli/cmd/geniex/serve_test.go)
- [ ] [`cli/cmd/geniex/update.go`](../../../OSS/GenieX/cli/cmd/geniex/update.go)
- [ ] [`cli/cmd/geniex/version.go`](../../../OSS/GenieX/cli/cmd/geniex/version.go)
- [ ] [`cli/go.mod`](../../../OSS/GenieX/cli/go.mod)
- [ ] [`cli/go.sum`](../../../OSS/GenieX/cli/go.sum)
- [ ] [`cli/internal/config/BUILD.bazel`](../../../OSS/GenieX/cli/internal/config/BUILD.bazel)
- [ ] [`cli/internal/config/chipset.go`](../../../OSS/GenieX/cli/internal/config/chipset.go)
- [ ] [`cli/internal/config/chipset_test.go`](../../../OSS/GenieX/cli/internal/config/chipset_test.go)
- [ ] [`cli/internal/config/config.go`](../../../OSS/GenieX/cli/internal/config/config.go)
- [ ] [`cli/internal/config/config_test.go`](../../../OSS/GenieX/cli/internal/config/config_test.go)
- [ ] [`cli/internal/decision/BUILD.bazel`](../../../OSS/GenieX/cli/internal/decision/BUILD.bazel)
- [ ] [`cli/internal/decision/decision.go`](../../../OSS/GenieX/cli/internal/decision/decision.go)
- [ ] [`cli/internal/decision/decision_test.go`](../../../OSS/GenieX/cli/internal/decision/decision_test.go)
- [ ] [`cli/internal/downloader/BUILD.bazel`](../../../OSS/GenieX/cli/internal/downloader/BUILD.bazel)
- [ ] [`cli/internal/downloader/http.go`](../../../OSS/GenieX/cli/internal/downloader/http.go)
- [ ] [`cli/internal/downloader/http_test.go`](../../../OSS/GenieX/cli/internal/downloader/http_test.go)
- [ ] [`cli/internal/readline/BUILD.bazel`](../../../OSS/GenieX/cli/internal/readline/BUILD.bazel)
- [ ] [`cli/internal/readline/action.go`](../../../OSS/GenieX/cli/internal/readline/action.go)
- [ ] [`cli/internal/readline/buffer.go`](../../../OSS/GenieX/cli/internal/readline/buffer.go)
- [ ] [`cli/internal/readline/history.go`](../../../OSS/GenieX/cli/internal/readline/history.go)
- [ ] [`cli/internal/readline/package_test.go`](../../../OSS/GenieX/cli/internal/readline/package_test.go)
- [ ] [`cli/internal/readline/readline.go`](../../../OSS/GenieX/cli/internal/readline/readline.go)
- [ ] [`cli/internal/readline/terminal.go`](../../../OSS/GenieX/cli/internal/readline/terminal.go)
- [ ] [`cli/internal/readline/terminal_linux.go`](../../../OSS/GenieX/cli/internal/readline/terminal_linux.go)
- [ ] [`cli/internal/readline/terminal_windows.go`](../../../OSS/GenieX/cli/internal/readline/terminal_windows.go)
- [ ] [`cli/internal/record/BUILD.bazel`](../../../OSS/GenieX/cli/internal/record/BUILD.bazel)
- [ ] [`cli/internal/record/package_test.go`](../../../OSS/GenieX/cli/internal/record/package_test.go)
- [ ] [`cli/internal/record/record.go`](../../../OSS/GenieX/cli/internal/record/record.go)
- [ ] [`cli/internal/record/stream_record.go`](../../../OSS/GenieX/cli/internal/record/stream_record.go)
- [ ] [`cli/internal/render/BUILD.bazel`](../../../OSS/GenieX/cli/internal/render/BUILD.bazel)
- [ ] [`cli/internal/render/progressbar.go`](../../../OSS/GenieX/cli/internal/render/progressbar.go)
- [ ] [`cli/internal/render/spinner.go`](../../../OSS/GenieX/cli/internal/render/spinner.go)
- [ ] [`cli/internal/render/theme.go`](../../../OSS/GenieX/cli/internal/render/theme.go)
- [ ] [`cli/internal/render/theme_test.go`](../../../OSS/GenieX/cli/internal/render/theme_test.go)
- [ ] [`cli/internal/store/BUILD.bazel`](../../../OSS/GenieX/cli/internal/store/BUILD.bazel)
- [ ] [`cli/internal/store/config.go`](../../../OSS/GenieX/cli/internal/store/config.go)
- [ ] [`cli/internal/store/manager.go`](../../../OSS/GenieX/cli/internal/store/manager.go)
- [ ] [`cli/internal/store/package_test.go`](../../../OSS/GenieX/cli/internal/store/package_test.go)
- [ ] [`cli/internal/testutil/BUILD.bazel`](../../../OSS/GenieX/cli/internal/testutil/BUILD.bazel)
- [ ] [`cli/internal/testutil/capture.go`](../../../OSS/GenieX/cli/internal/testutil/capture.go)
- [ ] [`cli/internal/thinkfsm/BUILD.bazel`](../../../OSS/GenieX/cli/internal/thinkfsm/BUILD.bazel)
- [ ] [`cli/internal/thinkfsm/thinkfsm.go`](../../../OSS/GenieX/cli/internal/thinkfsm/thinkfsm.go)
- [ ] [`cli/internal/thinkfsm/thinkfsm_test.go`](../../../OSS/GenieX/cli/internal/thinkfsm/thinkfsm_test.go)
- [ ] [`cli/release/linux/BUILD.bazel`](../../../OSS/GenieX/cli/release/linux/BUILD.bazel)
- [ ] [`cli/release/linux/check.sh`](../../../OSS/GenieX/cli/release/linux/check.sh)
- [ ] [`cli/release/linux/dedup_tar.bzl`](../../../OSS/GenieX/cli/release/linux/dedup_tar.bzl)
- [ ] [`cli/release/linux/entrypoint.sh`](../../../OSS/GenieX/cli/release/linux/entrypoint.sh)
- [ ] [`cli/release/linux/install.sh`](../../../OSS/GenieX/cli/release/linux/install.sh)
- [ ] [`cli/release/linux/trixie.lock.json`](../../../OSS/GenieX/cli/release/linux/trixie.lock.json)
- [ ] [`cli/release/linux/trixie.yaml`](../../../OSS/GenieX/cli/release/linux/trixie.yaml)
- [ ] [`cli/release/windows/BUILD.bazel`](../../../OSS/GenieX/cli/release/windows/BUILD.bazel)
- [ ] [`cli/release/windows/geniex-cli-setup.iss`](../../../OSS/GenieX/cli/release/windows/geniex-cli-setup.iss)
- [ ] [`cli/release/windows/geniex.ico`](../../../OSS/GenieX/cli/release/windows/geniex.ico)
- [ ] [`cli/release/windows/iscc.bzl`](../../../OSS/GenieX/cli/release/windows/iscc.bzl)
- [ ] [`cli/release/windows/iss_manifest.bzl`](../../../OSS/GenieX/cli/release/windows/iss_manifest.bzl)
- [ ] [`cli/server/BUILD.bazel`](../../../OSS/GenieX/cli/server/BUILD.bazel)
- [ ] [`cli/server/docs/BUILD.bazel`](../../../OSS/GenieX/cli/server/docs/BUILD.bazel)
- [ ] [`cli/server/docs/package_test.go`](../../../OSS/GenieX/cli/server/docs/package_test.go)
- [ ] [`cli/server/docs/swagger.go`](../../../OSS/GenieX/cli/server/docs/swagger.go)
- [ ] [`cli/server/docs/swagger.yaml`](../../../OSS/GenieX/cli/server/docs/swagger.yaml)
- [ ] [`cli/server/docs/ui/favicon-16x16.png`](../../../OSS/GenieX/cli/server/docs/ui/favicon-16x16.png)
- [ ] [`cli/server/docs/ui/favicon-32x32.png`](../../../OSS/GenieX/cli/server/docs/ui/favicon-32x32.png)
- [ ] [`cli/server/docs/ui/index.css`](../../../OSS/GenieX/cli/server/docs/ui/index.css)
- [ ] [`cli/server/docs/ui/index.html`](../../../OSS/GenieX/cli/server/docs/ui/index.html)
- [ ] [`cli/server/docs/ui/oauth2-redirect.html`](../../../OSS/GenieX/cli/server/docs/ui/oauth2-redirect.html)
- [ ] [`cli/server/docs/ui/swagger-initializer.js`](../../../OSS/GenieX/cli/server/docs/ui/swagger-initializer.js)
- [ ] [`cli/server/docs/ui/swagger-ui-bundle.js`](../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-bundle.js)
- [ ] [`cli/server/docs/ui/swagger-ui-es-bundle-core.js`](../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-es-bundle-core.js)
- [ ] [`cli/server/docs/ui/swagger-ui-es-bundle.js`](../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-es-bundle.js)
- [ ] [`cli/server/docs/ui/swagger-ui-standalone-preset.js`](../../../OSS/GenieX/cli/server/docs/ui/swagger-ui-standalone-preset.js)
- [ ] [`cli/server/docs/ui/swagger-ui.css`](../../../OSS/GenieX/cli/server/docs/ui/swagger-ui.css)
- [ ] [`cli/server/docs/ui/swagger-ui.js`](../../../OSS/GenieX/cli/server/docs/ui/swagger-ui.js)
- [ ] [`cli/server/handler/BUILD.bazel`](../../../OSS/GenieX/cli/server/handler/BUILD.bazel)
- [ ] [`cli/server/handler/chat.go`](../../../OSS/GenieX/cli/server/handler/chat.go)
- [ ] [`cli/server/handler/chat_messages.go`](../../../OSS/GenieX/cli/server/handler/chat_messages.go)
- [ ] [`cli/server/handler/chat_messages_test.go`](../../../OSS/GenieX/cli/server/handler/chat_messages_test.go)
- [ ] [`cli/server/handler/chat_response.go`](../../../OSS/GenieX/cli/server/handler/chat_response.go)
- [ ] [`cli/server/handler/chat_response_test.go`](../../../OSS/GenieX/cli/server/handler/chat_response_test.go)
- [ ] [`cli/server/handler/chat_stream.go`](../../../OSS/GenieX/cli/server/handler/chat_stream.go)
- [ ] [`cli/server/handler/chat_stream_test.go`](../../../OSS/GenieX/cli/server/handler/chat_stream_test.go)
- [ ] [`cli/server/handler/chat_test.go`](../../../OSS/GenieX/cli/server/handler/chat_test.go)
- [ ] [`cli/server/handler/chat_token.go`](../../../OSS/GenieX/cli/server/handler/chat_token.go)
- [ ] [`cli/server/handler/chat_token_test.go`](../../../OSS/GenieX/cli/server/handler/chat_token_test.go)
- [ ] [`cli/server/handler/completion.go`](../../../OSS/GenieX/cli/server/handler/completion.go)
- [ ] [`cli/server/handler/completion_test.go`](../../../OSS/GenieX/cli/server/handler/completion_test.go)
- [ ] [`cli/server/handler/decisions.go`](../../../OSS/GenieX/cli/server/handler/decisions.go)
- [ ] [`cli/server/handler/decisions_liquid_test.go`](../../../OSS/GenieX/cli/server/handler/decisions_liquid_test.go)
- [ ] [`cli/server/handler/decisions_test.go`](../../../OSS/GenieX/cli/server/handler/decisions_test.go)
- [ ] [`cli/server/handler/health.go`](../../../OSS/GenieX/cli/server/handler/health.go)
- [ ] [`cli/server/handler/health_test.go`](../../../OSS/GenieX/cli/server/handler/health_test.go)
- [ ] [`cli/server/handler/logits.go`](../../../OSS/GenieX/cli/server/handler/logits.go)
- [ ] [`cli/server/handler/metrics.go`](../../../OSS/GenieX/cli/server/handler/metrics.go)
- [ ] [`cli/server/handler/metrics_test.go`](../../../OSS/GenieX/cli/server/handler/metrics_test.go)
- [ ] [`cli/server/handler/model.go`](../../../OSS/GenieX/cli/server/handler/model.go)
- [ ] [`cli/server/handler/status.go`](../../../OSS/GenieX/cli/server/handler/status.go)
- [ ] [`cli/server/handler/status_test.go`](../../../OSS/GenieX/cli/server/handler/status_test.go)
- [ ] [`cli/server/middleware/BUILD.bazel`](../../../OSS/GenieX/cli/server/middleware/BUILD.bazel)
- [ ] [`cli/server/middleware/auth.go`](../../../OSS/GenieX/cli/server/middleware/auth.go)
- [ ] [`cli/server/middleware/cors.go`](../../../OSS/GenieX/cli/server/middleware/cors.go)
- [ ] [`cli/server/middleware/gil.go`](../../../OSS/GenieX/cli/server/middleware/gil.go)
- [ ] [`cli/server/middleware/gil_test.go`](../../../OSS/GenieX/cli/server/middleware/gil_test.go)
- [ ] [`cli/server/middleware/package_test.go`](../../../OSS/GenieX/cli/server/middleware/package_test.go)
- [ ] [`cli/server/route.go`](../../../OSS/GenieX/cli/server/route.go)
- [ ] [`cli/server/server.go`](../../../OSS/GenieX/cli/server/server.go)
- [ ] [`cli/server/server_test.go`](../../../OSS/GenieX/cli/server/server_test.go)
- [ ] [`cli/server/service/BUILD.bazel`](../../../OSS/GenieX/cli/server/service/BUILD.bazel)
- [ ] [`cli/server/service/keepalive.go`](../../../OSS/GenieX/cli/server/service/keepalive.go)
- [ ] [`cli/server/service/keepalive_test.go`](../../../OSS/GenieX/cli/server/service/keepalive_test.go)
- [ ] [`cli/server/service/service.go`](../../../OSS/GenieX/cli/server/service/service.go)
- [ ] [`cli/server/types/BUILD.bazel`](../../../OSS/GenieX/cli/server/types/BUILD.bazel)
- [ ] [`cli/server/types/model.go`](../../../OSS/GenieX/cli/server/types/model.go)
- [ ] [`cli/server/types/response_metadata.go`](../../../OSS/GenieX/cli/server/types/response_metadata.go)
- [ ] [`cli/server/types/response_metadata_test.go`](../../../OSS/GenieX/cli/server/types/response_metadata_test.go)
- [ ] [`cli/server/utils/BUILD.bazel`](../../../OSS/GenieX/cli/server/utils/BUILD.bazel)
- [ ] [`cli/server/utils/common.go`](../../../OSS/GenieX/cli/server/utils/common.go)
- [ ] [`cli/server/utils/common_test.go`](../../../OSS/GenieX/cli/server/utils/common_test.go)
- [ ] [`cli/server/utils/hash.go`](../../../OSS/GenieX/cli/server/utils/hash.go)
- [ ] [`cli/server/utils/toolcall.go`](../../../OSS/GenieX/cli/server/utils/toolcall.go)
- [ ] [`cli/server/utils/toolcall_gemma4.go`](../../../OSS/GenieX/cli/server/utils/toolcall_gemma4.go)
- [ ] [`cli/server/utils/toolcall_gemma4_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_gemma4_test.go)
- [ ] [`cli/server/utils/toolcall_gptoss.go`](../../../OSS/GenieX/cli/server/utils/toolcall_gptoss.go)
- [ ] [`cli/server/utils/toolcall_gptoss_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_gptoss_test.go)
- [ ] [`cli/server/utils/toolcall_json.go`](../../../OSS/GenieX/cli/server/utils/toolcall_json.go)
- [ ] [`cli/server/utils/toolcall_json_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_json_test.go)
- [ ] [`cli/server/utils/toolcall_lfm2.go`](../../../OSS/GenieX/cli/server/utils/toolcall_lfm2.go)
- [ ] [`cli/server/utils/toolcall_lfm2_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_lfm2_test.go)
- [ ] [`cli/server/utils/toolcall_minicpm5.go`](../../../OSS/GenieX/cli/server/utils/toolcall_minicpm5.go)
- [ ] [`cli/server/utils/toolcall_minicpm5_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_minicpm5_test.go)
- [ ] [`cli/server/utils/toolcall_ministral3.go`](../../../OSS/GenieX/cli/server/utils/toolcall_ministral3.go)
- [ ] [`cli/server/utils/toolcall_ministral3_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_ministral3_test.go)
- [ ] [`cli/server/utils/toolcall_qwen3.go`](../../../OSS/GenieX/cli/server/utils/toolcall_qwen3.go)
- [ ] [`cli/server/utils/toolcall_qwen35.go`](../../../OSS/GenieX/cli/server/utils/toolcall_qwen35.go)
- [ ] [`cli/server/utils/toolcall_qwen35_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_qwen35_test.go)
- [ ] [`cli/server/utils/toolcall_scanner.go`](../../../OSS/GenieX/cli/server/utils/toolcall_scanner.go)
- [ ] [`cli/server/utils/toolcall_scanner_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_scanner_test.go)
- [ ] [`cli/server/utils/toolcall_spark2_5.go`](../../../OSS/GenieX/cli/server/utils/toolcall_spark2_5.go)
- [ ] [`cli/server/utils/toolcall_spark2_5_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_spark2_5_test.go)
- [ ] [`cli/server/utils/toolcall_test.go`](../../../OSS/GenieX/cli/server/utils/toolcall_test.go)
- [ ] [`docs/.gitignore`](../../../OSS/GenieX/docs/.gitignore)
- [ ] [`docs/Images/FeedBack/thumbs-down.svg`](../../../OSS/GenieX/docs/Images/FeedBack/thumbs-down.svg)
- [ ] [`docs/Images/FeedBack/thumbs-up.svg`](../../../OSS/GenieX/docs/Images/FeedBack/thumbs-up.svg)
- [ ] [`docs/Images/qdc/qdc-1.png`](../../../OSS/GenieX/docs/Images/qdc/qdc-1.png)
- [ ] [`docs/Images/qdc/qdc-2.png`](../../../OSS/GenieX/docs/Images/qdc/qdc-2.png)
- [ ] [`docs/Images/qdc/qdc-3.png`](../../../OSS/GenieX/docs/Images/qdc/qdc-3.png)
- [ ] [`docs/Images/server/curl-1.png`](../../../OSS/GenieX/docs/Images/server/curl-1.png)
- [ ] [`docs/Images/server/curl-2.png`](../../../OSS/GenieX/docs/Images/server/curl-2.png)
- [ ] [`docs/Images/server/curl-3.png`](../../../OSS/GenieX/docs/Images/server/curl-3.png)
- [ ] [`docs/Images/server/curl-4.png`](../../../OSS/GenieX/docs/Images/server/curl-4.png)
- [ ] [`docs/Images/server/curl-5.png`](../../../OSS/GenieX/docs/Images/server/curl-5.png)
- [ ] [`docs/Mintlify-image/GenieX-Logo-Icon-Black.png`](../../../OSS/GenieX/docs/Mintlify-image/GenieX-Logo-Icon-Black.png)
- [ ] [`docs/Mintlify-image/GenieX-Logo-Icon-White.png`](../../../OSS/GenieX/docs/Mintlify-image/GenieX-Logo-Icon-White.png)
- [ ] [`docs/Mintlify-image/geniex_arch.png`](../../../OSS/GenieX/docs/Mintlify-image/geniex_arch.png)
- [ ] [`docs/Mintlify-image/geniex_arch_v2.png`](../../../OSS/GenieX/docs/Mintlify-image/geniex_arch_v2.png)
- [ ] [`docs/README.md`](../../../OSS/GenieX/docs/README.md)
- [ ] [`docs/cn/get-started/platforms.mdx`](../../../OSS/GenieX/docs/cn/get-started/platforms.mdx)
- [ ] [`docs/cn/get-started/quickstart.mdx`](../../../OSS/GenieX/docs/cn/get-started/quickstart.mdx)
- [ ] [`docs/cn/get-started/what-is-geniex.mdx`](../../../OSS/GenieX/docs/cn/get-started/what-is-geniex.mdx)
- [ ] [`docs/cn/models/supported.mdx`](../../../OSS/GenieX/docs/cn/models/supported.mdx)
- [ ] [`docs/cn/resources/faq.mdx`](../../../OSS/GenieX/docs/cn/resources/faq.mdx)
- [ ] [`docs/cn/resources/troubleshooting.mdx`](../../../OSS/GenieX/docs/cn/resources/troubleshooting.mdx)
- [ ] [`docs/cn/run/android/api-reference.mdx`](../../../OSS/GenieX/docs/cn/run/android/api-reference.mdx)
- [ ] [`docs/cn/run/android/install.mdx`](../../../OSS/GenieX/docs/cn/run/android/install.mdx)
- [ ] [`docs/cn/run/android/quickstart.mdx`](../../../OSS/GenieX/docs/cn/run/android/quickstart.mdx)
- [ ] [`docs/cn/run/cli/install.mdx`](../../../OSS/GenieX/docs/cn/run/cli/install.mdx)
- [ ] [`docs/cn/run/cli/local-server.mdx`](../../../OSS/GenieX/docs/cn/run/cli/local-server.mdx)
- [ ] [`docs/cn/run/cli/quickstart.mdx`](../../../OSS/GenieX/docs/cn/run/cli/quickstart.mdx)
- [ ] [`docs/cn/run/cli/reference.mdx`](../../../OSS/GenieX/docs/cn/run/cli/reference.mdx)
- [ ] [`docs/cn/run/linux/install.mdx`](../../../OSS/GenieX/docs/cn/run/linux/install.mdx)
- [ ] [`docs/cn/run/python/api-reference.mdx`](../../../OSS/GenieX/docs/cn/run/python/api-reference.mdx)
- [ ] [`docs/cn/run/python/install.mdx`](../../../OSS/GenieX/docs/cn/run/python/install.mdx)
- [ ] [`docs/cn/run/python/quickstart.mdx`](../../../OSS/GenieX/docs/cn/run/python/quickstart.mdx)
- [ ] [`docs/cn/tutorials/benchmarking.mdx`](../../../OSS/GenieX/docs/cn/tutorials/benchmarking.mdx)
- [ ] [`docs/docs.json`](../../../OSS/GenieX/docs/docs.json)
- [ ] [`docs/en/get-started/platforms.mdx`](../../../OSS/GenieX/docs/en/get-started/platforms.mdx)
- [ ] [`docs/en/get-started/quickstart.mdx`](../../../OSS/GenieX/docs/en/get-started/quickstart.mdx)
- [ ] [`docs/en/get-started/what-is-geniex.mdx`](../../../OSS/GenieX/docs/en/get-started/what-is-geniex.mdx)
- [ ] [`docs/en/models/supported.mdx`](../../../OSS/GenieX/docs/en/models/supported.mdx)
- [ ] [`docs/en/resources/faq.mdx`](../../../OSS/GenieX/docs/en/resources/faq.mdx)
- [ ] [`docs/en/resources/troubleshooting.mdx`](../../../OSS/GenieX/docs/en/resources/troubleshooting.mdx)
- [ ] [`docs/en/run/android/api-reference.mdx`](../../../OSS/GenieX/docs/en/run/android/api-reference.mdx)
- [ ] [`docs/en/run/android/install.mdx`](../../../OSS/GenieX/docs/en/run/android/install.mdx)
- [ ] [`docs/en/run/android/quickstart.mdx`](../../../OSS/GenieX/docs/en/run/android/quickstart.mdx)
- [ ] [`docs/en/run/cli/install.mdx`](../../../OSS/GenieX/docs/en/run/cli/install.mdx)
- [ ] [`docs/en/run/cli/local-server.mdx`](../../../OSS/GenieX/docs/en/run/cli/local-server.mdx)
- [ ] [`docs/en/run/cli/quickstart.mdx`](../../../OSS/GenieX/docs/en/run/cli/quickstart.mdx)
- [ ] [`docs/en/run/cli/reference.mdx`](../../../OSS/GenieX/docs/en/run/cli/reference.mdx)
- [ ] [`docs/en/run/linux/install.mdx`](../../../OSS/GenieX/docs/en/run/linux/install.mdx)
- [ ] [`docs/en/run/python/api-reference.mdx`](../../../OSS/GenieX/docs/en/run/python/api-reference.mdx)
- [ ] [`docs/en/run/python/install.mdx`](../../../OSS/GenieX/docs/en/run/python/install.mdx)
- [ ] [`docs/en/run/python/quickstart.mdx`](../../../OSS/GenieX/docs/en/run/python/quickstart.mdx)
- [ ] [`docs/en/tutorials/audio-input.mdx`](../../../OSS/GenieX/docs/en/tutorials/audio-input.mdx)
- [ ] [`docs/en/tutorials/benchmarking.mdx`](../../../OSS/GenieX/docs/en/tutorials/benchmarking.mdx)
- [ ] [`docs/en/tutorials/speculative-decoding-mtp.mdx`](../../../OSS/GenieX/docs/en/tutorials/speculative-decoding-mtp.mdx)
- [ ] [`docs/javascript/updateStars.js`](../../../OSS/GenieX/docs/javascript/updateStars.js)
- [ ] [`docs/snippets/page-feedback.mdx`](../../../OSS/GenieX/docs/snippets/page-feedback.mdx)
- [ ] [`docs/style.css`](../../../OSS/GenieX/docs/style.css)
- [ ] [`examples/python/windows.ipynb`](../../../OSS/GenieX/examples/python/windows.ipynb)
- [ ] [`examples/sdk/power-mode.md`](../../../OSS/GenieX/examples/sdk/power-mode.md)
- [ ] [`examples/sdk/qairt-lib.md`](../../../OSS/GenieX/examples/sdk/qairt-lib.md)
- [ ] [`notes/AI.md`](../../../OSS/GenieX/notes/AI.md)
- [ ] [`notes/README.md`](../../../OSS/GenieX/notes/README.md)
- [ ] [`notes/bench.md`](../../../OSS/GenieX/notes/bench.md)
- [ ] [`notes/build.md`](../../../OSS/GenieX/notes/build.md)
- [ ] [`notes/release.md`](../../../OSS/GenieX/notes/release.md)
- [ ] [`notes/run.md`](../../../OSS/GenieX/notes/run.md)
- [ ] [`repolint.json`](../../../OSS/GenieX/repolint.json)
- [ ] [`scripts/BUILD.bazel`](../../../OSS/GenieX/scripts/BUILD.bazel)
- [ ] [`scripts/cgo_test.bzl`](../../../OSS/GenieX/scripts/cgo_test.bzl)
- [ ] [`scripts/multirun.bzl`](../../../OSS/GenieX/scripts/multirun.bzl)
- [ ] [`scripts/runfiles_symlink.bzl`](../../../OSS/GenieX/scripts/runfiles_symlink.bzl)
- [ ] [`sdk/.gitignore`](../../../OSS/GenieX/sdk/.gitignore)
- [ ] [`sdk/BUILD.bazel`](../../../OSS/GenieX/sdk/BUILD.bazel)
- [ ] [`sdk/CMakeLists.txt`](../../../OSS/GenieX/sdk/CMakeLists.txt)
- [ ] [`sdk/CMakePresets.json`](../../../OSS/GenieX/sdk/CMakePresets.json)
- [ ] [`sdk/README.md`](../../../OSS/GenieX/sdk/README.md)
- [ ] [`sdk/benchmark/CMakeLists.txt`](../../../OSS/GenieX/sdk/benchmark/CMakeLists.txt)
- [ ] [`sdk/benchmark/README.md`](../../../OSS/GenieX/sdk/benchmark/README.md)
- [ ] [`sdk/benchmark/bench.h`](../../../OSS/GenieX/sdk/benchmark/bench.h)
- [ ] [`sdk/benchmark/benchmark.c`](../../../OSS/GenieX/sdk/benchmark/benchmark.c)
- [ ] [`sdk/benchmark/options.c`](../../../OSS/GenieX/sdk/benchmark/options.c)
- [ ] [`sdk/benchmark/qdc/_qdc.py`](../../../OSS/GenieX/sdk/benchmark/qdc/_qdc.py)
- [ ] [`sdk/benchmark/qdc/bench-models.json`](../../../OSS/GenieX/sdk/benchmark/qdc/bench-models.json)
- [ ] [`sdk/benchmark/qdc/linux/run_linux.sh`](../../../OSS/GenieX/sdk/benchmark/qdc/linux/run_linux.sh)
- [ ] [`sdk/benchmark/qdc/prompts/accuracy_prompts.txt`](../../../OSS/GenieX/sdk/benchmark/qdc/prompts/accuracy_prompts.txt)
- [ ] [`sdk/benchmark/qdc/prompts/grade-rules.md`](../../../OSS/GenieX/sdk/benchmark/qdc/prompts/grade-rules.md)
- [ ] [`sdk/benchmark/qdc/run_qdc_jobs.py`](../../../OSS/GenieX/sdk/benchmark/qdc/run_qdc_jobs.py)
- [ ] [`sdk/benchmark/qdc/tests/conftest.py`](../../../OSS/GenieX/sdk/benchmark/qdc/tests/conftest.py)
- [ ] [`sdk/benchmark/qdc/tests/requirements.txt`](../../../OSS/GenieX/sdk/benchmark/qdc/tests/requirements.txt)
- [ ] [`sdk/benchmark/qdc/tests/test_bench.py`](../../../OSS/GenieX/sdk/benchmark/qdc/tests/test_bench.py)
- [ ] [`sdk/benchmark/qdc/tests/utils.py`](../../../OSS/GenieX/sdk/benchmark/qdc/tests/utils.py)
- [ ] [`sdk/benchmark/qdc/windows/run_windows.ps1`](../../../OSS/GenieX/sdk/benchmark/qdc/windows/run_windows.ps1)
- [ ] [`sdk/benchmark/report.c`](../../../OSS/GenieX/sdk/benchmark/report.c)
- [ ] [`sdk/benchmark/resolve.c`](../../../OSS/GenieX/sdk/benchmark/resolve.c)
- [ ] [`sdk/benchmark/run.c`](../../../OSS/GenieX/sdk/benchmark/run.c)
- [ ] [`sdk/benchmark/stats.c`](../../../OSS/GenieX/sdk/benchmark/stats.c)
- [ ] [`sdk/benchmark/util.c`](../../../OSS/GenieX/sdk/benchmark/util.c)
- [ ] [`sdk/cmake/arm64-android-llvm-cpu.cmake`](../../../OSS/GenieX/sdk/cmake/arm64-android-llvm-cpu.cmake)
- [ ] [`sdk/cmake/arm64-android-llvm.cmake`](../../../OSS/GenieX/sdk/cmake/arm64-android-llvm.cmake)
- [ ] [`sdk/cmake/arm64-linux-gnu-cpu.cmake`](../../../OSS/GenieX/sdk/cmake/arm64-linux-gnu-cpu.cmake)
- [ ] [`sdk/cmake/arm64-linux-gnu.cmake`](../../../OSS/GenieX/sdk/cmake/arm64-linux-gnu.cmake)
- [ ] [`sdk/cmake/arm64-windows-llvm.cmake`](../../../OSS/GenieX/sdk/cmake/arm64-windows-llvm.cmake)
- [ ] [`sdk/include/build_config.h`](../../../OSS/GenieX/sdk/include/build_config.h)
- [ ] [`sdk/include/external/date.h`](../../../OSS/GenieX/sdk/include/external/date.h)
- [ ] [`sdk/include/external/fmt/args.h`](../../../OSS/GenieX/sdk/include/external/fmt/args.h)
- [ ] [`sdk/include/external/fmt/base.h`](../../../OSS/GenieX/sdk/include/external/fmt/base.h)
- [ ] [`sdk/include/external/fmt/chrono.h`](../../../OSS/GenieX/sdk/include/external/fmt/chrono.h)
- [ ] [`sdk/include/external/fmt/color.h`](../../../OSS/GenieX/sdk/include/external/fmt/color.h)
- [ ] [`sdk/include/external/fmt/compile.h`](../../../OSS/GenieX/sdk/include/external/fmt/compile.h)
- [ ] [`sdk/include/external/fmt/core.h`](../../../OSS/GenieX/sdk/include/external/fmt/core.h)
- [ ] [`sdk/include/external/fmt/format-inl.h`](../../../OSS/GenieX/sdk/include/external/fmt/format-inl.h)
- [ ] [`sdk/include/external/fmt/format.h`](../../../OSS/GenieX/sdk/include/external/fmt/format.h)
- [ ] [`sdk/include/external/fmt/os.h`](../../../OSS/GenieX/sdk/include/external/fmt/os.h)
- [ ] [`sdk/include/external/fmt/ostream.h`](../../../OSS/GenieX/sdk/include/external/fmt/ostream.h)
- [ ] [`sdk/include/external/fmt/printf.h`](../../../OSS/GenieX/sdk/include/external/fmt/printf.h)
- [ ] [`sdk/include/external/fmt/ranges.h`](../../../OSS/GenieX/sdk/include/external/fmt/ranges.h)
- [ ] [`sdk/include/external/fmt/std.h`](../../../OSS/GenieX/sdk/include/external/fmt/std.h)
- [ ] [`sdk/include/external/fmt/xchar.h`](../../../OSS/GenieX/sdk/include/external/fmt/xchar.h)
- [ ] [`sdk/include/external/httplib.h`](../../../OSS/GenieX/sdk/include/external/httplib.h)
- [ ] [`sdk/include/external/json.hpp`](../../../OSS/GenieX/sdk/include/external/json.hpp)
- [ ] [`sdk/include/geniex.h`](../../../OSS/GenieX/sdk/include/geniex.h)
- [ ] [`sdk/include/image_utils.h`](../../../OSS/GenieX/sdk/include/image_utils.h)
- [ ] [`sdk/include/logging.h`](../../../OSS/GenieX/sdk/include/logging.h)
- [ ] [`sdk/include/plugin/ILlm.h`](../../../OSS/GenieX/sdk/include/plugin/ILlm.h)
- [ ] [`sdk/include/plugin/IVlm.h`](../../../OSS/GenieX/sdk/include/plugin/IVlm.h)
- [ ] [`sdk/include/plugin/Plugin.h`](../../../OSS/GenieX/sdk/include/plugin/Plugin.h)
- [ ] [`sdk/include/power_mode_alias.h`](../../../OSS/GenieX/sdk/include/power_mode_alias.h)
- [ ] [`sdk/include/profile.h`](../../../OSS/GenieX/sdk/include/profile.h)
- [ ] [`sdk/include/registry.h`](../../../OSS/GenieX/sdk/include/registry.h)
- [ ] [`sdk/include/utils.h`](../../../OSS/GenieX/sdk/include/utils.h)
- [ ] [`sdk/model-manager/.gitignore`](../../../OSS/GenieX/sdk/model-manager/.gitignore)
- [ ] [`sdk/model-manager/Cargo.lock`](../../../OSS/GenieX/sdk/model-manager/Cargo.lock)
- [ ] [`sdk/model-manager/Cargo.toml`](../../../OSS/GenieX/sdk/model-manager/Cargo.toml)
- [ ] [`sdk/model-manager/include/geniex_model.h`](../../../OSS/GenieX/sdk/model-manager/include/geniex_model.h)
- [ ] [`sdk/model-manager/include/geniex_model.ld`](../../../OSS/GenieX/sdk/model-manager/include/geniex_model.ld)
- [ ] [`sdk/model-manager/src/config.rs`](../../../OSS/GenieX/sdk/model-manager/src/config.rs)
- [ ] [`sdk/model-manager/src/error.rs`](../../../OSS/GenieX/sdk/model-manager/src/error.rs)
- [ ] [`sdk/model-manager/src/executor/chunk.rs`](../../../OSS/GenieX/sdk/model-manager/src/executor/chunk.rs)
- [ ] [`sdk/model-manager/src/executor/mod.rs`](../../../OSS/GenieX/sdk/model-manager/src/executor/mod.rs)
- [ ] [`sdk/model-manager/src/executor/resume.rs`](../../../OSS/GenieX/sdk/model-manager/src/executor/resume.rs)
- [ ] [`sdk/model-manager/src/ffi/chipset.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/chipset.rs)
- [ ] [`sdk/model-manager/src/ffi/hub_models.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/hub_models.rs)
- [ ] [`sdk/model-manager/src/ffi/init.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/init.rs)
- [ ] [`sdk/model-manager/src/ffi/logging.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/logging.rs)
- [ ] [`sdk/model-manager/src/ffi/mapping.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/mapping.rs)
- [ ] [`sdk/model-manager/src/ffi/mod.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/mod.rs)
- [ ] [`sdk/model-manager/src/ffi/pull.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/pull.rs)
- [ ] [`sdk/model-manager/src/ffi/query.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/query.rs)
- [ ] [`sdk/model-manager/src/ffi/store.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/store.rs)
- [ ] [`sdk/model-manager/src/ffi/types.rs`](../../../OSS/GenieX/sdk/model-manager/src/ffi/types.rs)
- [ ] [`sdk/model-manager/src/host.rs`](../../../OSS/GenieX/sdk/model-manager/src/host.rs)
- [ ] [`sdk/model-manager/src/lib.rs`](../../../OSS/GenieX/sdk/model-manager/src/lib.rs)
- [ ] [`sdk/model-manager/src/logging.rs`](../../../OSS/GenieX/sdk/model-manager/src/logging.rs)
- [ ] [`sdk/model-manager/src/manifest/gguf.rs`](../../../OSS/GenieX/sdk/model-manager/src/manifest/gguf.rs)
- [ ] [`sdk/model-manager/src/manifest/infer.rs`](../../../OSS/GenieX/sdk/model-manager/src/manifest/infer.rs)
- [ ] [`sdk/model-manager/src/manifest/mod.rs`](../../../OSS/GenieX/sdk/model-manager/src/manifest/mod.rs)
- [ ] [`sdk/model-manager/src/model_ref.rs`](../../../OSS/GenieX/sdk/model-manager/src/model_ref.rs)
- [ ] [`sdk/model-manager/src/pull.rs`](../../../OSS/GenieX/sdk/model-manager/src/pull.rs)
- [ ] [`sdk/model-manager/src/query.rs`](../../../OSS/GenieX/sdk/model-manager/src/query.rs)
- [ ] [`sdk/model-manager/src/source/ai_hub/catalog.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/catalog.rs)
- [ ] [`sdk/model-manager/src/source/ai_hub/dto.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/dto.rs)
- [ ] [`sdk/model-manager/src/source/ai_hub/index.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/index.rs)
- [ ] [`sdk/model-manager/src/source/ai_hub/mod.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/mod.rs)
- [ ] [`sdk/model-manager/src/source/ai_hub/selector.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/ai_hub/selector.rs)
- [ ] [`sdk/model-manager/src/source/dockerhub.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/dockerhub.rs)
- [ ] [`sdk/model-manager/src/source/hf.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/hf.rs)
- [ ] [`sdk/model-manager/src/source/localfs.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/localfs.rs)
- [ ] [`sdk/model-manager/src/source/mod.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/mod.rs)
- [ ] [`sdk/model-manager/src/source/modelscope.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/modelscope.rs)
- [ ] [`sdk/model-manager/src/source/zip.rs`](../../../OSS/GenieX/sdk/model-manager/src/source/zip.rs)
- [ ] [`sdk/model-manager/src/store.rs`](../../../OSS/GenieX/sdk/model-manager/src/store.rs)
- [ ] [`sdk/model-manager/src/test_support.rs`](../../../OSS/GenieX/sdk/model-manager/src/test_support.rs)
- [ ] [`sdk/model-manager/src/transport.rs`](../../../OSS/GenieX/sdk/model-manager/src/transport.rs)
- [ ] [`sdk/model-manager/tests/ai_hub_live.rs`](../../../OSS/GenieX/sdk/model-manager/tests/ai_hub_live.rs)
- [ ] [`sdk/model-manager/tests/ai_hub_pull.rs`](../../../OSS/GenieX/sdk/model-manager/tests/ai_hub_pull.rs)
- [ ] [`sdk/model-manager/tests/ai_hub_release_index.rs`](../../../OSS/GenieX/sdk/model-manager/tests/ai_hub_release_index.rs)
- [ ] [`sdk/model-manager/tests/executor.rs`](../../../OSS/GenieX/sdk/model-manager/tests/executor.rs)
- [ ] [`sdk/model-manager/tests/hf_live.rs`](../../../OSS/GenieX/sdk/model-manager/tests/hf_live.rs)
- [ ] [`sdk/model-manager/tests/local_aihub_pull.rs`](../../../OSS/GenieX/sdk/model-manager/tests/local_aihub_pull.rs)
- [ ] [`sdk/model-manager/tests/modelscope_live.rs`](../../../OSS/GenieX/sdk/model-manager/tests/modelscope_live.rs)
- [ ] [`sdk/model-manager/tests/proxy_smoke.rs`](../../../OSS/GenieX/sdk/model-manager/tests/proxy_smoke.rs)
- [ ] [`sdk/model-manager/tests/pull_resume.rs`](../../../OSS/GenieX/sdk/model-manager/tests/pull_resume.rs)
- [ ] [`sdk/patches/.gitattributes`](../../../OSS/GenieX/sdk/patches/.gitattributes)
- [ ] [`sdk/patches/llama-hexagon-power-mode-setter.patch`](../../../OSS/GenieX/sdk/patches/llama-hexagon-power-mode-setter.patch)
- [ ] [`sdk/patches/llama-hexagon-release-sessions.patch`](../../../OSS/GenieX/sdk/patches/llama-hexagon-release-sessions.patch)
- [ ] [`sdk/patches/llama-opencl-adreno-cpy-constreg.patch`](../../../OSS/GenieX/sdk/patches/llama-opencl-adreno-cpy-constreg.patch)
- [ ] [`sdk/patches/llama-opencl-adreno-f16-mrow-wgsize.patch`](../../../OSS/GenieX/sdk/patches/llama-opencl-adreno-f16-mrow-wgsize.patch)
- [ ] [`sdk/patches/llama-opencl-adreno-xmem-gemm-off.patch`](../../../OSS/GenieX/sdk/patches/llama-opencl-adreno-xmem-gemm-off.patch)
- [ ] [`sdk/plugins/CMakeLists.txt`](../../../OSS/GenieX/sdk/plugins/CMakeLists.txt)
- [ ] [`sdk/plugins/llama_cpp/CMakeLists.txt`](../../../OSS/GenieX/sdk/plugins/llama_cpp/CMakeLists.txt)
- [ ] [`sdk/plugins/llama_cpp/include/decision.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/decision.h)
- [ ] [`sdk/plugins/llama_cpp/include/htp_session.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/htp_session.h)
- [ ] [`sdk/plugins/llama_cpp/include/liquid-decision.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/liquid-decision.h)
- [ ] [`sdk/plugins/llama_cpp/include/llm.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/llm.h)
- [ ] [`sdk/plugins/llama_cpp/include/params.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/params.h)
- [ ] [`sdk/plugins/llama_cpp/include/profiler.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/profiler.h)
- [ ] [`sdk/plugins/llama_cpp/include/threadpool.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/threadpool.h)
- [ ] [`sdk/plugins/llama_cpp/include/vlm.h`](../../../OSS/GenieX/sdk/plugins/llama_cpp/include/vlm.h)
- [ ] [`sdk/plugins/llama_cpp/src/CMakeLists.txt`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/CMakeLists.txt)
- [ ] [`sdk/plugins/llama_cpp/src/decision.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/decision.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/htp_session.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/htp_session.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/liquid-decision.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/liquid-decision.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/llm.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/llm.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/params.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/params.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/plugin.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/plugin.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/profiler.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/profiler.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/threadpool.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/threadpool.cpp)
- [ ] [`sdk/plugins/llama_cpp/src/vlm.cpp`](../../../OSS/GenieX/sdk/plugins/llama_cpp/src/vlm.cpp)
- [ ] [`sdk/plugins/qairt/CMakeLists.txt`](../../../OSS/GenieX/sdk/plugins/qairt/CMakeLists.txt)
- [ ] [`sdk/plugins/qairt/include/chat_message_utils.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/chat_message_utils.h)
- [ ] [`sdk/plugins/qairt/include/llm.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/llm.h)
- [ ] [`sdk/plugins/qairt/include/metadata_utils.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/metadata_utils.h)
- [ ] [`sdk/plugins/qairt/include/path_utils.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/path_utils.h)
- [ ] [`sdk/plugins/qairt/include/power_mode_utils.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/power_mode_utils.h)
- [ ] [`sdk/plugins/qairt/include/qnn_runtime_utils.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/qnn_runtime_utils.h)
- [ ] [`sdk/plugins/qairt/include/sampler_config_utils.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/sampler_config_utils.h)
- [ ] [`sdk/plugins/qairt/include/vlm.h`](../../../OSS/GenieX/sdk/plugins/qairt/include/vlm.h)
- [ ] [`sdk/plugins/qairt/src/CMakeLists.txt`](../../../OSS/GenieX/sdk/plugins/qairt/src/CMakeLists.txt)
- [ ] [`sdk/plugins/qairt/src/llm.cpp`](../../../OSS/GenieX/sdk/plugins/qairt/src/llm.cpp)
- [ ] [`sdk/plugins/qairt/src/log_filter.cpp`](../../../OSS/GenieX/sdk/plugins/qairt/src/log_filter.cpp)
- [ ] [`sdk/plugins/qairt/src/plugin.cpp`](../../../OSS/GenieX/sdk/plugins/qairt/src/plugin.cpp)
- [ ] [`sdk/plugins/qairt/src/vlm.cpp`](../../../OSS/GenieX/sdk/plugins/qairt/src/vlm.cpp)
- [ ] [`sdk/src/CMakeLists.txt`](../../../OSS/GenieX/sdk/src/CMakeLists.txt)
- [ ] [`sdk/src/device.cpp`](../../../OSS/GenieX/sdk/src/device.cpp)
- [ ] [`sdk/src/error.cpp`](../../../OSS/GenieX/sdk/src/error.cpp)
- [ ] [`sdk/src/llm.cpp`](../../../OSS/GenieX/sdk/src/llm.cpp)
- [ ] [`sdk/src/logging_bridge.cpp`](../../../OSS/GenieX/sdk/src/logging_bridge.cpp)
- [ ] [`sdk/src/ml.cpp`](../../../OSS/GenieX/sdk/src/ml.cpp)
- [ ] [`sdk/src/registry.cpp`](../../../OSS/GenieX/sdk/src/registry.cpp)
- [ ] [`sdk/src/utils.cpp`](../../../OSS/GenieX/sdk/src/utils.cpp)
- [ ] [`sdk/src/version.cpp`](../../../OSS/GenieX/sdk/src/version.cpp)
- [ ] [`sdk/src/vlm.cpp`](../../../OSS/GenieX/sdk/src/vlm.cpp)
- [ ] [`tests/README.md`](../../../OSS/GenieX/tests/README.md)
- [ ] [`tests/_models.py`](../../../OSS/GenieX/tests/_models.py)
- [ ] [`tests/_quality_data.py`](../../../OSS/GenieX/tests/_quality_data.py)
- [ ] [`tests/assets/NOTICE.md`](../../../OSS/GenieX/tests/assets/NOTICE.md)
- [ ] [`tests/assets/quality_dog.jpg`](../../../OSS/GenieX/tests/assets/quality_dog.jpg)
- [ ] [`tests/conftest.py`](../../../OSS/GenieX/tests/conftest.py)
- [ ] [`tests/decision/CMakeLists.txt`](../../../OSS/GenieX/tests/decision/CMakeLists.txt)
- [ ] [`tests/decision/README.md`](../../../OSS/GenieX/tests/decision/README.md)
- [ ] [`tests/decision/compare_systemone.py`](../../../OSS/GenieX/tests/decision/compare_systemone.py)
- [ ] [`tests/decision/test_decision.cpp`](../../../OSS/GenieX/tests/decision/test_decision.cpp)
- [ ] [`tests/models.json`](../../../OSS/GenieX/tests/models.json)
- [ ] [`tests/pytest.ini`](../../../OSS/GenieX/tests/pytest.ini)
- [ ] [`tests/qdc/android/android_deploy.py`](../../../OSS/GenieX/tests/qdc/android/android_deploy.py)
- [ ] [`tests/qdc/android/conftest.py`](../../../OSS/GenieX/tests/qdc/android/conftest.py)
- [ ] [`tests/qdc/android/requirements.txt`](../../../OSS/GenieX/tests/qdc/android/requirements.txt)
- [ ] [`tests/qdc/android/test_run_device.py`](../../../OSS/GenieX/tests/qdc/android/test_run_device.py)
- [ ] [`tests/qdc/linux/run_pytest.sh`](../../../OSS/GenieX/tests/qdc/linux/run_pytest.sh)
- [ ] [`tests/qdc/run_qdc_pytest.py`](../../../OSS/GenieX/tests/qdc/run_qdc_pytest.py)
- [ ] [`tests/qdc/windows/run_pytest.ps1`](../../../OSS/GenieX/tests/qdc/windows/run_pytest.ps1)
- [ ] [`tests/ruff.toml`](../../../OSS/GenieX/tests/ruff.toml)
- [ ] [`tests/test_api.py`](../../../OSS/GenieX/tests/test_api.py)
- [ ] [`tests/test_llama_cpp.py`](../../../OSS/GenieX/tests/test_llama_cpp.py)
- [ ] [`tests/test_qairt.py`](../../../OSS/GenieX/tests/test_qairt.py)
- [ ] [`third-party/geniex-qairt`](../../../OSS/GenieX/third-party/geniex-qairt)
- [ ] [`third-party/llama.cpp`](../../../OSS/GenieX/third-party/llama.cpp)

</details>
