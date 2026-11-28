# GGML Quantization Reference And Types

This guide covers one coherent GGML tensor/runtime/backend module. Public declarations, operation construction, buffer planning, backend dispatch, kernels, and tests describe one contract: which graph nodes can run for which tensor types, shapes, and devices. Read paired headers and implementations together, then follow one operation to its numerical test.

**Scope:** 2 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Graph Construction](src-model-graph-construction.md), [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete quantization path

Use the Q4_0 reference quantizer at [Q4_0 reference quantizer](../../../../OSS/llama.cpp/ggml/src/ggml-quants.c#L110) to understand a block before following CPU SIMD or CUDA dot products. Record block layout, scale/minimum encoding, packed values, and dequantization order. Type traits and quantization tests state which block sizes and edge dimensions are valid.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [ggml/src/ggml-quants.c:L30](../../../../OSS/llama.cpp/ggml/src/ggml-quants.c#L30) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-quants.c#L30) — Defines or implements best_index_iq4nl at L30, quantize_row_q1_0_ref at L37.
- [ ] [ggml/src/ggml-quants.h:L1](../../../../OSS/llama.cpp/ggml/src/ggml-quants.h#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/ggml/src/ggml-quants.h#L1) — Declarations, types, templates, or shared helpers used by the corresponding implementation.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 12: INT8 quantization and quality evaluation](../../../originals/edge-inference-roadmap/weeks/week-12.md)
- [Week 13: INT4 packing, group quantization and fused dequantization](../../../originals/edge-inference-roadmap/weeks/week-13.md)
- [Module 04 — Numerical Formats and Error](../../../originals/inference-engineering-curriculum/modules/04-numerical-formats-and-error.md)
- [Module 18 — Quantization Fundamentals](../../../originals/inference-engineering-curriculum/modules/18-quantization-fundamentals.md)
- [Capstone 02 — Quantization Workbench](../../../originals/inference-engineering-curriculum/projects/02-quantization-workbench.md)

### Combined weekly plans
- [Week 03: Numerical reasoning, pointers and ownership](../../../weeks/week-03.md)
- [Week 11: INT8 quantization and calibration](../../../weeks/week-11.md)
- [Week 12: Buffer 1 — repair fundamentals and assess the first quarter](../../../weeks/week-12.md)
- [Week 13: INT4 packing and real storage cost](../../../weeks/week-13.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
