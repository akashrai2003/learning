# Src Models Mixture Of Experts

These architecture implementations build GGML graphs from GGUF metadata and model tensor names. Shared registry/loading supplies hyperparameters and weights; architecture code builds layers and output nodes; GGML executes the graph. Compare family members for tensor naming, attention/position logic, state, and output behavior.

**Scope:** 28 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [src/models/afmoe.cpp:L1](../../../../OSS/llama.cpp/src/models/afmoe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/afmoe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/arctic.cpp:L1](../../../../OSS/llama.cpp/src/models/arctic.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/arctic.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/bailingmoe.cpp:L1](../../../../OSS/llama.cpp/src/models/bailingmoe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/bailingmoe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/bailingmoe2.cpp:L91](../../../../OSS/llama.cpp/src/models/bailingmoe2.cpp#L91) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/bailingmoe2.cpp#L91) — Defines or implements llm_graph_context at L91.
- [ ] [src/models/bailingmoe3.cpp:L198](../../../../OSS/llama.cpp/src/models/bailingmoe3.cpp#L198) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/bailingmoe3.cpp#L198) — Defines or implements llm_build_delta_net_base at L198, llm_graph_context at L388.
- [ ] [src/models/clover-moe.cpp:L120](../../../../OSS/llama.cpp/src/models/clover-moe.cpp#L120) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/clover-moe.cpp#L120) — Defines or implements llm_build_delta_net_base at L120.
- [ ] [src/models/cohere2moe.cpp:L1](../../../../OSS/llama.cpp/src/models/cohere2moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/cohere2moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/dbrx.cpp:L1](../../../../OSS/llama.cpp/src/models/dbrx.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/dbrx.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/ernie4-5-moe.cpp:L8](../../../../OSS/llama.cpp/src/models/ernie4-5-moe.cpp#L8) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/ernie4-5-moe.cpp#L8) — Defines or implements llm_graph_context at L8.
- [ ] [src/models/exaone-moe.cpp:L120](../../../../OSS/llama.cpp/src/models/exaone-moe.cpp#L120) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/exaone-moe.cpp#L120) — Defines or implements llm_graph_context at L120.
- [ ] [src/models/glm4-moe.cpp:L132](../../../../OSS/llama.cpp/src/models/glm4-moe.cpp#L132) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/glm4-moe.cpp#L132) — Defines or implements llm_graph_context at L132.
- [ ] [src/models/granite-moe.cpp:L1](../../../../OSS/llama.cpp/src/models/granite-moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/granite-moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/granite-switch.cpp:L134](../../../../OSS/llama.cpp/src/models/granite-switch.cpp#L134) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/granite-switch.cpp#L134) — Defines or implements llm_graph_input_switch at L134.
- [ ] [src/models/grok.cpp:L1](../../../../OSS/llama.cpp/src/models/grok.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/grok.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/grovemoe.cpp:L68](../../../../OSS/llama.cpp/src/models/grovemoe.cpp#L68) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/grovemoe.cpp#L68) — Defines or implements llm_graph_context at L68.
- [ ] [src/models/hunyuan-moe.cpp:L1](../../../../OSS/llama.cpp/src/models/hunyuan-moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/hunyuan-moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/lfm2moe.cpp:L1](../../../../OSS/llama.cpp/src/models/lfm2moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/lfm2moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/llada-moe.cpp:L1](../../../../OSS/llama.cpp/src/models/llada-moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/llada-moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/nemotron-h-moe.cpp:L12](../../../../OSS/llama.cpp/src/models/nemotron-h-moe.cpp#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/nemotron-h-moe.cpp#L12) — Defines or implements llm_graph_context at L12.
- [ ] [src/models/nemotron-h.cpp:L194](../../../../OSS/llama.cpp/src/models/nemotron-h.cpp#L194) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/nemotron-h.cpp#L194) — Defines or implements llm_build_mamba_base at L194, ggml_tensor at L212.
- [ ] [src/models/nomic-bert-moe.cpp:L1](../../../../OSS/llama.cpp/src/models/nomic-bert-moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/nomic-bert-moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/olmoe.cpp:L1](../../../../OSS/llama.cpp/src/models/olmoe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/olmoe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/openai-moe.cpp:L1](../../../../OSS/llama.cpp/src/models/openai-moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/openai-moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/phimoe.cpp:L1](../../../../OSS/llama.cpp/src/models/phimoe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/phimoe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/qwen2moe.cpp:L1](../../../../OSS/llama.cpp/src/models/qwen2moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen2moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/qwen35moe.cpp:L157](../../../../OSS/llama.cpp/src/models/qwen35moe.cpp#L157) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen35moe.cpp#L157) — Defines or implements llm_build_delta_net_base at L157, llm_graph_context at L522.
- [ ] [src/models/qwen3moe.cpp:L1](../../../../OSS/llama.cpp/src/models/qwen3moe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen3moe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/qwen3vlmoe.cpp:L1](../../../../OSS/llama.cpp/src/models/qwen3vlmoe.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/qwen3vlmoe.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
