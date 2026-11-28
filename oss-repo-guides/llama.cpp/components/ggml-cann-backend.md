# GGML Cann Backend

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 7 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md), [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-cann/CMakeLists.txt:L2](../../../../OSS/llama.cpp/ggml/src/ggml-cann/CMakeLists.txt#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cann/CMakeLists.txt#L2) — Defines or implements set at L2, message at L3.
- [ ] [ggml/src/ggml-cann/acl_tensor.cpp:L28](../../../../OSS/llama.cpp/ggml/src/ggml-cann/acl_tensor.cpp#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cann/acl_tensor.cpp#L28) — Defines or implements ggml_cann_type_mapping at L28, ggml_cann_create_int_array at L95.
- [ ] [ggml/src/ggml-cann/acl_tensor.h:L1](../../../../OSS/llama.cpp/ggml/src/ggml-cann/acl_tensor.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cann/acl_tensor.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/src/ggml-cann/aclnn_ops.cpp:L108](../../../../OSS/llama.cpp/ggml/src/ggml-cann/aclnn_ops.cpp#L108) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cann/aclnn_ops.cpp#L108) — Defines or implements BCAST_SHAPE at L108, ggml_cann_swiglu at L173.
- [ ] [ggml/src/ggml-cann/aclnn_ops.h:L974](../../../../OSS/llama.cpp/ggml/src/ggml-cann/aclnn_ops.h#L974) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cann/aclnn_ops.h#L974) — Defines or implements is_matmul_weight at L974, ggml_cann_binary_op at L1005.
- [ ] [ggml/src/ggml-cann/common.h:L81](../../../../OSS/llama.cpp/ggml/src/ggml-cann/common.h#L81) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cann/common.h#L81) — Defines or implements ggml_cann_device_info at L81, cann_device_info at L90.
- [ ] [ggml/src/ggml-cann/ggml-cann.cpp:L81](../../../../OSS/llama.cpp/ggml/src/ggml-cann/ggml-cann.cpp#L81) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-cann/ggml-cann.cpp#L81) — Defines or implements ggml_cann_set_device at L81, get_env_as_lowercase at L103.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
