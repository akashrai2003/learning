# SDK public C ABI

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files:** 2

This component is the boundary every binding must agree with. A C ABI uses plain C data layouts and exported functions so callers in C++, Go, Python, Rust, and JNI can use the SDK without sharing C++ object layout or exception machinery.

## Files in this component

| File | Why it exists |
|---|---|
| [`sdk/include/geniex.h`](../../../../OSS/GenieX/sdk/include/geniex.h#L1-L40) | Declares symbol visibility, C linkage, and the common error-code/type vocabulary. This is the source of truth for all public function signatures. |
| [`sdk/include/build_config.h`](../../../../OSS/GenieX/sdk/include/build_config.h#L1-L12) | Defines build-selected plugin identifiers and bridge version declarations consumed by the core and plugin targets. It is generated/configured by the build; trace its CMake/Bazel inputs before editing it. |

## Contract map

Read the header in this order:

1. **Visibility and errors:** [`geniex.h:L1-L105`](../../../../OSS/GenieX/sdk/include/geniex.h#L1-L105) declares platform export macros and negative error values. Errors are grouped by common, LLM, and VLM concerns. Bindings should preserve the code and attach context; do not flatten unsupported, invalid input, missing runtime, and failed generation into one generic exception.
2. **Shared enums and callbacks:** [`geniex.h:L107-L168`](../../../../OSS/GenieX/sdk/include/geniex.h#L107-L168) defines plugin IDs, log levels, power modes, callback signatures, and cache request structs. `geniex_token_callback` includes a `user_data` pointer so a binding can route a callback to its own state without a process-global variable.
3. **Process lifecycle:** [`geniex.h:L169-L292`](../../../../OSS/GenieX/sdk/include/geniex.h#L169-L292) exposes init/deinit, logging, QAIRT runtime configuration, `geniex_free`, and version queries. The documented threading rules are part of the contract. Runtime path selection must happen before `geniex_init` because loaded QAIRT libraries remain resident.
4. **Capabilities and device mapping:** [`geniex.h:L300-L483`](../../../../OSS/GenieX/sdk/include/geniex.h#L300-L483) enumerates plugins/devices and resolves user aliases to a concrete runtime device plus GPU-layer policy. Output pointers returned by these APIs have explicit ownership requirements.
5. **Common model configuration and profiling:** [`geniex.h:L484-L615`](../../../../OSS/GenieX/sdk/include/geniex.h#L484-L615) defines sampler/model/generation configuration and profiling types. A zero value, null pointer, and “unset” sentinel may have different meanings; compare comments with each wrapper's default conversion.
6. **LLM handle and request protocol:** [`geniex.h:L616-L900`](../../../../OSS/GenieX/sdk/include/geniex.h#L616-L900) defines opaque handles, create/destroy/reset, KV cache, chat messages, streaming generation, model metadata, forward logits, and decision APIs.
7. **VLM protocol:** [`geniex.h:L901-L1054`](../../../../OSS/GenieX/sdk/include/geniex.h#L901-L1054) mirrors lifecycle/generation while adding modality payload and capability contracts. Do not infer that every LLM field or operation is supported identically by every VLM plugin.

## Ownership and ABI rules

| Value crossing the boundary | Rule to learn |
|---|---|
| Opaque `geniex_LLM*` / `geniex_VLM*` | Created and destroyed only through the matching `geniex_*_create` / `geniex_*_destroy` pair. Never cast the handle to a backend class in a binding. |
| Input strings and arrays | The caller owns inputs unless a specific operation says otherwise. Their storage must remain alive for the complete native call, including any synchronous callback. For asynchronous work, the API must copy or define a longer lifetime. |
| Returned buffers | The header marks caller-owned outputs that must be released with `geniex_free`; do not use Python `free`, Go `C.free`, or a different allocator for SDK-owned memory. Copy data before releasing it. |
| Counts plus pointers | A pointer alone is not a collection contract. Respect the matching count, nullability rules, empty-array behavior, and input priority documented beside the struct. |
| Callback + `user_data` | Keep callback state alive until native generation returns. Define whether a false callback result stops generation, how exceptions are captured in a language binding, and which thread invokes it. |
| Struct layout | Field order, width, alignment, enum representation, and nested struct layout are ABI. Update every binding's ctypes/cgo/JNI representation when a public struct changes. |
| Status code | The public C call returns a stable numeric result. The C++ implementation catches exceptions at the boundary and converts them; exceptions must not escape through a C frame. |
| Optional capability | `GENIEX_ERROR_COMMON_PARAM_NOT_SUPPORTED` is a capability result, not an unknown failure. Callers can branch on it and preserve backend differences. |

The key interoperability pattern is visible in [`geniex_llm_create`](../../../../OSS/GenieX/sdk/src/llm.cpp#L19-L43): a public C function resolves a plugin, calls a C++ interface, and returns either an opaque handle or an error code. For generation, compare the public input with the bridge's callback/UTF-8 wrapper in [`geniex_llm_generate`](../../../../OSS/GenieX/sdk/src/llm.cpp#L123-L165) and the Python representation in [`_ffi/_types.py`](../../../../OSS/GenieX/bindings/python/geniex/_ffi/_types.py).

## How to change this contract safely

1. State the new behavior and its null/empty/default/error semantics before editing the header.
2. Update the core implementation and both plugin implementations (or clearly mark the capability unsupported).
3. Update Python ctypes declarations and conversion/cleanup, Go cgo conversions, Android JNI/Kotlin models, and Rust FFI if the touched struct is represented there. GenieX's [contribution rules](../../../../OSS/GenieX/CONTRIBUTING.md) require binding surfaces to move with a public header change.
4. Add a narrow API test for the contract, plus backend/device tests for runtime-specific behavior.
5. Check ABI compatibility deliberately: exported function names, struct layout, allocator pairing, symbol visibility, and callback lifetime.

## Exercises

- Build a table of every output pointer in `geniex.h`, who allocates it, and who frees it. Verify each producer in `sdk/src/` and each consumer in `bindings/`.
- Compare Python ctypes field definitions with the C header for `geniex_LlmGenerateInput`; explain the precedence between prompt text, token IDs, and embedding input.
- Trace a `PARAM_NOT_SUPPORTED` result from a plugin through the core bridge to Python and Go. Show how the caller can keep the limitation actionable.
- For one API addition, list every ABI mirror and test that would change before writing code.
