# GGML CUDA Vendor Adapters

This CUDA module participates in GGML graph execution. The backend checks operation support and tensor placement, selects a device implementation, then launches operation-specific kernels. Paired source/header files define wrappers and helpers; template instances materialize supported type/layout combinations. Keep graph dimensions, strides, quantized blocks, launch geometry, and capability checks visible.

**Scope:** 3 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [GGML Backend Scheduler And Allocation](ggml-backend-scheduler-and-allocation.md), [GGML Public Headers](ggml-public-headers.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-cuda/vendors/cuda.h:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/vendors/cuda.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/vendors/cuda.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/src/ggml-cuda/vendors/hip.h:L239](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/vendors/hip.h#L239) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/vendors/hip.h#L239) — Defines or implements defined at L239, __vsubss4 at L262.
- [ ] [ggml/src/ggml-cuda/vendors/musa.h:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cuda/vendors/musa.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cuda/vendors/musa.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
