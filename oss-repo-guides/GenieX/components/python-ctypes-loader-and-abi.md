# Python Ctypes Loader And Abi

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 4

## Responsibility and boundaries

The Python FFI layer selects the native library, declares ctypes signatures, translates error codes, and keeps callbacks and pointers ABI-safe.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`bindings/python/geniex/_ffi/__init__.py:L1-L19`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/__init__.py#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`bindings/python/geniex/_ffi/__init__.py:L1-L19`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/__init__.py#L1-L19) | .py file, 96 lines; inspect its callers and package contract. |
| [`bindings/python/geniex/_ffi/_api.py:L81-L101`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_api.py#L81-L101) | Declarations: def _sdk_log_bridge (L83); def set_log_level (L98) — Set the ``geniex`` Python logger level.; def _set_sdk_log_level (L111) — Forward ``level`` to the SDK (also sets the QNN log level).; def install_log_callback (L117) — Register the SDK → logging bridge and seed the logger from ``GENIEX_LO; class GenieXError (L137) — Raised when a geniex C call returns a negative error code.; def _unknown_runtime_message (L154); … 16 more |
| [`bindings/python/geniex/_ffi/_lib.py:L14-L34`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_lib.py#L14-L34) | Declarations: def _lib_name (L16); def _preload_shared_libs (L24); def _setup_env (L70); def _find_release (L101); def _find_dev (L111); def load_library (L135) — Load libgeniex and configure plugin / preload environment. |
| [`bindings/python/geniex/_ffi/_types.py:L30-L50`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_types.py#L30-L50) | Declarations: class geniex_ProfileData (L32); class geniex_ToolCall (L54); class geniex_GrammarTrigger (L67); class geniex_ChatTemplateGrammar (L75); class geniex_SamplerConfig (L93); class geniex_GenerationConfig (L129); … 42 more |

## Native loading, signatures, and status flow

Think of this component as three contracts that must agree: where the shared libraries live, what each C function accepts, and who owns every returned pointer.

[`load_library`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_lib.py#L130-L197) is lazy and caches the loaded `CDLL`. Its search order is explicit `GENIEX_LIB_PATH`, an installed wheel's `geniex/lib`, an in-tree `sdk/pkg-geniex/lib` build, then the operating system linker. For a wheel or development layout, `_setup_env` prepares plugin paths and preloads sibling dependencies before loading the SDK. The Linux path uses local symbol visibility deliberately; broad global visibility can let one backend's exported runtime symbols shadow another backend's symbols. When two package layouts exist, the loader compares modification times and warns which one it selected. Start debugging a load error here, before inspecting the C++ plugin registry.

[`_bind_all`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_api.py#L166-L229) sets `argtypes` and `restype` for each native symbol. ctypes otherwise guesses calling conventions and may truncate pointers or mis-handle structures without an immediate Python error. The Python layouts in [`_types.py`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_types.py#L195-L255) must preserve the C field order, integer width, alignment, callback signature, and pointer-versus-value distinction in [`geniex.h`](../../../../OSS/GenieX/sdk/include/geniex.h#L595-L618). Treat changes on either side as a paired ABI edit.

Initialization is separate from library loading. [`init`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_api.py#L354-L397) first binds symbols and installs the log callback, calls `geniex_init`, then registers one `deinit` at process exit. `ensure_init` makes the public factory idempotently establish this runtime precondition. The matching native lifecycle and thread-safety rules live in [`geniex.h`](../../../../OSS/GenieX/sdk/include/geniex.h#L160-L250); follow those before changing when Python initializes or tears down the SDK.

Native status codes become [`GenieXError`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_api.py#L137-L164) through `_check`. This boundary resolves the native error string and preserves the numeric code. Higher layers may translate a narrow expected status into a more useful Python exception, but should not erase the original code for unknown failures. The SDK owns returned native strings and arrays only until the caller invokes `geniex_free`; Python must copy bytes into Python-owned values before freeing them. Compare [`modeling.py`'s template cleanup](../../../../OSS/GenieX/bindings/python/geniex/modeling.py#L284-L327) with the C header's explicit ownership comments.

Callbacks need a second lifetime audit. Python callback objects and any backing ctypes arrays must remain strongly referenced until the synchronous native call ends. [`modeling.py` keeps the generation input, sampler structures, and callback alive through its blocking call](../../../../OSS/GenieX/bindings/python/geniex/modeling.py#L400-L435); the streaming path moves the native call to a worker thread, so trace the streamer and callback references through completion at [`modeling.py`](../../../../OSS/GenieX/bindings/python/geniex/modeling.py#L437-L457). Do not let a `ctypes` callback be garbage-collected while C can still call it.

### ABI review checklist

- Compare the C declaration and ctypes structure field-by-field, including nullable fields and fixed-width integer types.
- Confirm every status-returning function has `restype = c_int32` and every pointer parameter uses `c_void_p` or the exact `POINTER(...)` type.
- For each output, state whether Python copies it, frees it with `geniex_free`, or transfers it to another owner.
- For callbacks, record thread, encoding, stop/cancel semantics, and the lifetime of both callback and `user_data`.
- Trace initialization and teardown order when two Python model handles coexist; distinguish process-level SDK lifetime from each model handle's lifetime.

The nearest focused review points are the Python unit tests for FFI error conversion, callback streaming, and decoder cleanup under `bindings/python/tests/unit/`, plus the SDK API coverage in [`tests/test_api.py`](../../../../OSS/GenieX/tests/test_api.py). They define useful contracts without replacing a full read of the native declarations.

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
