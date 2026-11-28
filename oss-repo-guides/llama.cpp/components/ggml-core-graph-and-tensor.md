# GGML Core Graph And Tensor

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 8 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md), [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [GGML Quantization Reference And Types](ggml-quantization-reference-and-types.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete graph path

Begin with public tensor/operator declarations in [ggml_mul_mat API](../../../../OSS/llama.cpp/ggml/include/ggml.h#L1321), then operation construction in [ggml_mul_mat construction](../../../../OSS/llama.cpp/ggml/src/ggml.c#L3397). Tensor shape, type, strides, view aliases, and graph edges are the interface the backend sees. The matrix multiply API uses a project-specific argument convention; follow implementation and tests rather than importing intuition from another framework.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/CMakeLists.txt:L4](../../../../OSS/llama.cpp/ggml/src/CMakeLists.txt#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/CMakeLists.txt#L4) — Defines or implements add_compile_definitions at L4, endif at L9.
- [ ] [ggml/src/ggml-common.h:L509](../../../../OSS/llama.cpp/ggml/src/ggml-common.h#L509) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-common.h#L509) — Defines or implements GGML_TABLE_BEGIN at L509, GGML_TABLE_END at L511.
- [ ] [ggml/src/ggml-feats.h:L104](../../../../OSS/llama.cpp/ggml/src/ggml-feats.h#L104) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-feats.h#L104) — Defines or implements ggml_feats_get_arch64_runtime at L104.
- [ ] [ggml/src/ggml-opt.cpp:L16](../../../../OSS/llama.cpp/ggml/src/ggml-opt.cpp#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-opt.cpp#L16) — Defines or implements ggml_opt_dataset at L16, ggml_context at L17.
- [ ] [ggml/src/ggml-version.h.in:L1](../../../../OSS/llama.cpp/ggml/src/ggml-version.h.in#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-version.h.in#L1) — Tracked resource or fixture; use neighboring source/configuration to identify the consumer and intended invariant.
- [ ] [ggml/src/ggml.c:L59](../../../../OSS/llama.cpp/ggml/src/ggml.c#L59) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml.c#L59) — Defines or implements ggml_graph_next_uid at L59, backtrace_state at L101.
- [ ] [ggml/src/ggml.cpp:L8](../../../../OSS/llama.cpp/ggml/src/ggml.cpp#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml.cpp#L8) — Defines or implements ggml_uncaught_exception at L8.
- [ ] [ggml/src/gguf.cpp:L32](../../../../OSS/llama.cpp/ggml/src/gguf.cpp#L32) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/gguf.cpp#L32) — Defines or implements type_to_gguf_type at L32.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 03: References, pointers, containers and debugging](../../../originals/edge-inference-roadmap/weeks/week-03.md)
- [Module 03 — Tensor Math, Shapes, and Einstein Notation](../../../originals/inference-engineering-curriculum/modules/03-tensor-math-shapes-and-einsum.md)

### Combined weekly plans
- [Week 02: Tensor shapes, layouts and C++ control flow](../../../weeks/week-02.md)
- [Week 03: Numerical reasoning, pointers and ownership](../../../weeks/week-03.md)
