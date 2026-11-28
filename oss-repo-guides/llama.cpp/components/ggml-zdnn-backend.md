# GGML Zdnn Backend

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 16 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ggml/src/ggml-zdnn/.gitignore:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/.gitignore#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/.gitignore#L1) — Repository or subproject tooling/configuration file; its consumers are determined by the adjacent build workflow.
- [ ] [ggml/src/ggml-zdnn/CMakeLists.txt:L2](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/CMakeLists.txt#L2) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/CMakeLists.txt#L2) — Defines or implements message at L2, set at L3.
- [ ] [ggml/src/ggml-zdnn/common.hpp:L29](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/common.hpp#L29) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/common.hpp#L29) — Defines or implements ggml_backend_zdnn_device_context at L29, ggml_backend_zdnn_buffer at L43.
- [ ] [ggml/src/ggml-zdnn/fattn.cpp:L8](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/fattn.cpp#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/fattn.cpp#L8) — Defines or implements ggml_zdnn_fattn_mask_value at L8, ggml_zdnn_supports_flash_attn_ext at L12.
- [ ] [ggml/src/ggml-zdnn/fattn.hpp:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/fattn.hpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/fattn.hpp#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/src/ggml-zdnn/ggml-zdnn.cpp:L54](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/ggml-zdnn.cpp#L54) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/ggml-zdnn.cpp#L54) — Defines or implements ggml_zdnn_graph_compute at L54, ggml_zdnn_mul_mat_min_batch at L89.
- [ ] [ggml/src/ggml-zdnn/mmf.cpp:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/mmf.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/mmf.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [ggml/src/ggml-zdnn/mmf.hpp:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/mmf.hpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/mmf.hpp#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/src/ggml-zdnn/mmq.cpp:L257](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/mmq.cpp#L257) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/mmq.cpp#L257) — Defines or implements ggml_zdnn_parallel_for at L257.
- [ ] [ggml/src/ggml-zdnn/mmq.hpp:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/mmq.hpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/mmq.hpp#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/src/ggml-zdnn/quantize.cpp:L20](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/quantize.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/quantize.cpp#L20) — Defines or implements ggml_zdnn_parallel_for at L20.
- [ ] [ggml/src/ggml-zdnn/quantize.hpp:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/quantize.hpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/quantize.hpp#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/src/ggml-zdnn/scratch.cpp:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/scratch.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/scratch.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [ggml/src/ggml-zdnn/scratch.hpp:L10](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/scratch.hpp#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/scratch.hpp#L10) — Defines or implements ggml_zdnn_pool at L10, buffer at L11.
- [ ] [ggml/src/ggml-zdnn/utils.cpp:L9](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/utils.cpp#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/utils.cpp#L9) — Defines or implements ggml_zdnn_type_mapping at L9, ggml_zdnn_load_tensor at L45.
- [ ] [ggml/src/ggml-zdnn/utils.hpp:L1](../../../../OSS/llama.cpp/ggml/src/ggml-zdnn/utils.hpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-zdnn/utils.hpp#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
