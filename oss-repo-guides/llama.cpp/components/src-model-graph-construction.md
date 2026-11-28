# Src Model Graph Construction

These architecture implementations build GGML graphs from GGUF metadata and model tensor names. Shared registry/loading supplies hyperparameters and weights; architecture code builds layers and output nodes; GGML executes the graph. Compare family members for tensor naming, attention/position logic, state, and output behavior.

**Scope:** 8 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Model Loading GGUF And Vocabulary](src-model-loading-gguf-and-vocabulary.md), [GGML Core Graph And Tensor](ggml-core-graph-and-tensor.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Concrete graph path

Trace [llama_model::build_graph](../../../../OSS/llama.cpp/src/llama-model.cpp#L3596) into the architecture-specific builder under src/models. The common path owns graph sizing and output/logit/pooling setup; the model builder contributes layer operations and returns a graph context. Keep GGML dimension conventions visible: dimension 0 is the contiguous/column dimension, while operators encode strides and broadcasting explicitly.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [src/llama-arch.cpp:L1426](../../../../OSS/llama.cpp/src/llama-arch.cpp#L1426) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-arch.cpp#L1426) — Defines or implements arch at L1426, llm_arch_all at L1442.
- [ ] [src/llama-arch.h:L13](../../../../OSS/llama.cpp/src/llama-arch.h#L13) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-arch.h#L13) — Defines or implements llm_arch at L13, llm_kv at L199.
- [ ] [src/llama-graph.cpp:L189](../../../../OSS/llama.cpp/src/llama-graph.cpp#L189) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-graph.cpp#L189) — Defines or implements llm_graph_n_tok_rows at L189, print_mask at L600.
- [ ] [src/llama-graph.h:L16](../../../../OSS/llama.cpp/src/llama-graph.h#L16) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-graph.h#L16) — Defines or implements ggml_cgraph at L16, ggml_context at L17.
- [ ] [src/llama-model-saver.cpp:L21](../../../../OSS/llama.cpp/src/llama-model-saver.cpp#L21) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-model-saver.cpp#L21) — Defines or implements gguf_ctx at L21.
- [ ] [src/llama-model-saver.h:L9](../../../../OSS/llama.cpp/src/llama-model-saver.h#L9) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-model-saver.h#L9) — Defines or implements llama_model_saver at L9, gguf_context at L10.
- [ ] [src/llama-model.cpp:L44](../../../../OSS/llama.cpp/src/llama-model.cpp#L44) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-model.cpp#L44) — Defines or implements llama_model_mapping at L44, llama_model_create at L414.
- [ ] [src/llama-model.h:L17](../../../../OSS/llama.cpp/src/llama-model.h#L17) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/llama-model.h#L17) — Defines or implements llama_cparams at L17, llama_ubatch at L18.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 09: C++ transformer kernels and checkpoint integration](../../../originals/edge-inference-roadmap/weeks/week-09.md)

### Combined weekly plans
- [Week 09: Checkpoint parity and a small C++ forward path](../../../weeks/week-09.md)
