# GGML Public Headers

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 22 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [ggml/include/ggml-alloc.h:L14](../../../../OSS/llama.cpp/ggml/include/ggml-alloc.h#L14) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-alloc.h#L14) — Defines or implements ggml_tallocr at L14, ggml_cgraph at L33.
- [ ] [ggml/include/ggml-backend.h:L51](../../../../OSS/llama.cpp/ggml/include/ggml-backend.h#L51) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-backend.h#L51) — Defines or implements ggml_backend_buffer_usage at L51, ggml_backend_dev_type at L139.
- [ ] [ggml/include/ggml-blas.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-blas.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-blas.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-cann.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-cann.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-cann.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-cpp.h:L17](../../../../OSS/llama.cpp/ggml/include/ggml-cpp.h#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-cpp.h#L17) — Defines or implements ggml_context_deleter at L17, gguf_context_deleter at L18.
- [ ] [ggml/include/ggml-cpu.h:L12](../../../../OSS/llama.cpp/ggml/include/ggml-cpu.h#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-cpu.h#L12) — Defines or implements ggml_cplan at L12, ggml_threadpool at L17.
- [ ] [ggml/include/ggml-cuda.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-cuda.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-cuda.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-et.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-et.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-et.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-hexagon.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-hexagon.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-hexagon.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-metal.h:L30](../../../../OSS/llama.cpp/ggml/include/ggml-metal.h#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-metal.h#L30) — Defines or implements ggml_tensor at L30, ggml_cgraph at L31.
- [ ] [ggml/include/ggml-opencl.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-opencl.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-opencl.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-openvino.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-openvino.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-openvino.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-opt.h:L18](../../../../OSS/llama.cpp/ggml/include/ggml-opt.h#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-opt.h#L18) — Defines or implements ggml_opt_dataset at L18, ggml_opt_context at L19.
- [ ] [ggml/include/ggml-rpc.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-rpc.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-rpc.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-sycl.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-sycl.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-sycl.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-virtgpu.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-virtgpu.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-virtgpu.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-vulkan.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-vulkan.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-vulkan.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-webgpu.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-webgpu.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-webgpu.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-zdnn.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-zdnn.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-zdnn.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml-zendnn.h:L1](../../../../OSS/llama.cpp/ggml/include/ggml-zendnn.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml-zendnn.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.
- [ ] [ggml/include/ggml.h:L145](../../../../OSS/llama.cpp/ggml/include/ggml.h#L145) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/ggml.h#L145) — Defines or implements GGML_TENSOR_LOCALS at L145.
- [ ] [ggml/include/gguf.h:L53](../../../../OSS/llama.cpp/ggml/include/gguf.h#L53) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/include/gguf.h#L53) — Defines or implements gguf_type at L53, gguf_context at L70.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 01: First C++ programs and an Android baseline](../../../originals/edge-inference-roadmap/weeks/week-01.md)
- [Week 02: Control flow, numeric types and reproducible experiments](../../../originals/edge-inference-roadmap/weeks/week-02.md)

### Combined weekly plans
- [Week 01: Reproducible lab and a useful serving baseline](../../../weeks/week-01.md)
- [Week 02: Tensor shapes, layouts and C++ control flow](../../../weeks/week-02.md)
- [Week 30: Android NDK, JNI and native execution](../../../weeks/week-30.md)
