# GGML Backend Scheduler And Allocation

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 7 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md), [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete backend path

Backend implementations populate a C-style function table in [ggml_backend_i interface](../../../../OSS/llama.cpp/ggml/src/ggml-backend-impl.h#L140), including async transfer, synchronization, and graph-compute callbacks. The generic graph path reaches [ggml_backend_graph_compute](../../../../OSS/llama.cpp/ggml/src/ggml-backend.cpp#L810); scheduler support assigns nodes and splits work according to buffers/capabilities. Follow one tensor across backend assignment, required copy, compute callback, and synchronization before treating device execution as complete.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-alloc.c:L22](../../../../OSS/llama.cpp/ggml/src/ggml-alloc.c#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-alloc.c#L22) — Defines or implements ggml_op_can_inplace at L22, aligned_offset at L51.
- [ ] [ggml/src/ggml-backend-dl.cpp:L5](../../../../OSS/llama.cpp/ggml/src/ggml-backend-dl.cpp#L5) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-backend-dl.cpp#L5) — Defines or implements dl_load_library at L5, dl_get_sym at L17.
- [ ] [ggml/src/ggml-backend-dl.h:L22](../../../../OSS/llama.cpp/ggml/src/ggml-backend-dl.h#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-backend-dl.h#L22) — Defines or implements dl_handle_deleter at L22, operator at L23.
- [ ] [ggml/src/ggml-backend-impl.h:L17](../../../../OSS/llama.cpp/ggml/src/ggml-backend-impl.h#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-backend-impl.h#L17) — Defines or implements ggml_backend_buffer_type_i at L17, ggml_backend_buffer_type at L35.
- [ ] [ggml/src/ggml-backend-meta.cpp:L22](../../../../OSS/llama.cpp/ggml/src/ggml-backend-meta.cpp#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-backend-meta.cpp#L22) — Defines or implements ggml_backend_meta_device at L22, ggml_backend_meta_buffer_type at L23.
- [ ] [ggml/src/ggml-backend-reg.cpp:L95](../../../../OSS/llama.cpp/ggml/src/ggml-backend-reg.cpp#L95) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-backend-reg.cpp#L95) — Defines or implements path_str at L95, ggml_backend_reg_entry at L110.
- [ ] [ggml/src/ggml-backend.cpp:L35](../../../../OSS/llama.cpp/ggml/src/ggml-backend.cpp#L35) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-backend.cpp#L35) — Defines or implements ggml_backend_buft_name at L35, ggml_backend_buft_alloc_buffer at L40.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
