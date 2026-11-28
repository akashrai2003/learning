# Src Models Dense Architectures N S

These architecture implementations build GGML graphs from GGUF metadata and model tensor names. Shared registry/loading supplies hyperparameters and weights; architecture code builds layers and output nodes; GGML executes the graph. Compare family members for tensor naming, attention/position logic, state, and output behavior.

**Scope:** 25 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [Src Model Graph Construction](src-model-graph-construction.md), [GGML Core Graph And Tensor](ggml-core-graph-and-tensor.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [src/models/nanbeige.cpp:L81](../../../../OSS/llama.cpp/src/models/nanbeige.cpp#L81) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/nanbeige.cpp#L81) — Defines or implements llm_graph_context at L81.
- [ ] [src/models/nemotron.cpp:L1](../../../../OSS/llama.cpp/src/models/nemotron.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/nemotron.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/olmo.cpp:L1](../../../../OSS/llama.cpp/src/models/olmo.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/olmo.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/olmo2.cpp:L95](../../../../OSS/llama.cpp/src/models/olmo2.cpp#L95) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/olmo2.cpp#L95) — Defines or implements constexpr at L95.
- [ ] [src/models/openelm.cpp:L1](../../../../OSS/llama.cpp/src/models/openelm.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/openelm.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/orion.cpp:L1](../../../../OSS/llama.cpp/src/models/orion.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/orion.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/phi2.cpp:L1](../../../../OSS/llama.cpp/src/models/phi2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/phi2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/phi3.cpp:L84](../../../../OSS/llama.cpp/src/models/phi3.cpp#L84) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/phi3.cpp#L84) — Defines or implements constexpr at L84.
- [ ] [src/models/plamo.cpp:L1](../../../../OSS/llama.cpp/src/models/plamo.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/plamo.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/plamo2.cpp:L111](../../../../OSS/llama.cpp/src/models/plamo2.cpp#L111) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/plamo2.cpp#L111) — Defines or implements llm_build_mamba_base at L111.
- [ ] [src/models/plamo3.cpp:L70](../../../../OSS/llama.cpp/src/models/plamo3.cpp#L70) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/plamo3.cpp#L70) — Defines or implements llm_graph_context at L70, constexpr at L81.
- [ ] [src/models/plm.cpp:L1](../../../../OSS/llama.cpp/src/models/plm.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/plm.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/raon1-mini.cpp:L1](../../../../OSS/llama.cpp/src/models/raon1-mini.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/raon1-mini.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/refact.cpp:L1](../../../../OSS/llama.cpp/src/models/refact.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/refact.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/ricursive.cpp:L1](../../../../OSS/llama.cpp/src/models/ricursive.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/ricursive.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/rnd1.cpp:L1](../../../../OSS/llama.cpp/src/models/rnd1.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/rnd1.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/seed-oss.cpp:L1](../../../../OSS/llama.cpp/src/models/seed-oss.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/seed-oss.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/sensenova-u1.cpp:L4](../../../../OSS/llama.cpp/src/models/sensenova-u1.cpp#L4) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/sensenova-u1.cpp#L4) — Defines or implements llm_graph_input_pos_sensenova_u1 at L4.
- [ ] [src/models/smallthinker.cpp:L96](../../../../OSS/llama.cpp/src/models/smallthinker.cpp#L96) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/smallthinker.cpp#L96) — Defines or implements constexpr at L96.
- [ ] [src/models/smollm3.cpp:L1](../../../../OSS/llama.cpp/src/models/smollm3.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/smollm3.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/spark2-5.cpp:L1](../../../../OSS/llama.cpp/src/models/spark2-5.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/spark2-5.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/stablelm.cpp:L1](../../../../OSS/llama.cpp/src/models/stablelm.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/stablelm.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/starcoder.cpp:L1](../../../../OSS/llama.cpp/src/models/starcoder.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/starcoder.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/starcoder2.cpp:L1](../../../../OSS/llama.cpp/src/models/starcoder2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/starcoder2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/step35.cpp:L354](../../../../OSS/llama.cpp/src/models/step35.cpp#L354) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/step35.cpp#L354) — Defines or implements llm_graph_context at L354.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
