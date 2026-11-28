# Src Models Llama Qwen Deepseek Families

These architecture implementations build GGML graphs from GGUF metadata and model tensor names. Shared registry/loading supplies hyperparameters and weights; architecture code builds layers and output nodes; GGML executes the graph. Compare family members for tensor naming, attention/position logic, state, and output behavior.

**Scope:** 13 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [src/models/deepseek.cpp:L75](../../../../OSS/llama.cpp/src/models/deepseek.cpp#L75) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/deepseek.cpp#L75) — Defines or implements llm_graph_context at L75.
- [ ] [src/models/deepseek2.cpp:L165](../../../../OSS/llama.cpp/src/models/deepseek2.cpp#L165) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/deepseek2.cpp#L165) — Defines or implements llm_graph_context at L165.
- [ ] [src/models/deepseek32.cpp:L157](../../../../OSS/llama.cpp/src/models/deepseek32.cpp#L157) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/deepseek32.cpp#L157) — Defines or implements llm_graph_context at L157.
- [ ] [src/models/deepseek4.cpp:L184](../../../../OSS/llama.cpp/src/models/deepseek4.cpp#L184) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/deepseek4.cpp#L184) — Defines or implements dsv4_elem_offset at L184, dsv4_view_1d at L188.
- [ ] [src/models/deepseek41.cpp:L18](../../../../OSS/llama.cpp/src/models/deepseek41.cpp#L18) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/deepseek41.cpp#L18) — Defines or implements dsv41_env_on at L18, llm_graph_input_dsv41 at L283.
- [ ] [src/models/llama.cpp:L116](../../../../OSS/llama.cpp/src/models/llama.cpp#L116) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/llama.cpp#L116) — Defines or implements constexpr at L116.
- [ ] [src/models/llama4.cpp:L130](../../../../OSS/llama.cpp/src/models/llama4.cpp#L130) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/llama4.cpp#L130) — Defines or implements constexpr at L130.
- [ ] [src/models/qwen.cpp:L1](../../../../OSS/llama.cpp/src/models/qwen.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/qwen2.cpp:L1](../../../../OSS/llama.cpp/src/models/qwen2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/qwen3.cpp:L1](../../../../OSS/llama.cpp/src/models/qwen3.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen3.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/qwen35.cpp:L145](../../../../OSS/llama.cpp/src/models/qwen35.cpp#L145) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen35.cpp#L145) — Defines or implements llm_build_delta_net_base at L145, llm_graph_context at L511.
- [ ] [src/models/qwen3next.cpp:L139](../../../../OSS/llama.cpp/src/models/qwen3next.cpp#L139) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen3next.cpp#L139) — Defines or implements llm_build_delta_net_base at L139, llm_graph_context at L610.
- [ ] [src/models/qwen4exp.cpp:L10](../../../../OSS/llama.cpp/src/models/qwen4exp.cpp#L10) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen4exp.cpp#L10) — Defines or implements qwen4exp_require_nonzero at L10, qwen4exp_require_arr_len at L17.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
