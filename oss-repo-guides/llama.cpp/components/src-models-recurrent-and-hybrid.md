# Src Models Recurrent And Hybrid

These architecture implementations build GGML graphs from GGUF metadata and model tensor names. Shared registry/loading supplies hyperparameters and weights; architecture code builds layers and output nodes; GGML executes the graph. Compare family members for tensor naming, attention/position logic, state, and output behavior.

**Scope:** 17 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [src/models/arwkv7.cpp:L1](../../../../OSS/llama.cpp/src/models/arwkv7.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/arwkv7.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/delta-net-base.cpp:L133](../../../../OSS/llama.cpp/src/models/delta-net-base.cpp#L133) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/delta-net-base.cpp#L133) — Defines or implements rs_replay_keep at L133.
- [ ] [src/models/falcon-h1.cpp:L121](../../../../OSS/llama.cpp/src/models/falcon-h1.cpp#L121) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/falcon-h1.cpp#L121) — Defines or implements llm_build_mamba_base at L121.
- [ ] [src/models/granite-hybrid.cpp:L136](../../../../OSS/llama.cpp/src/models/granite-hybrid.cpp#L136) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/granite-hybrid.cpp#L136) — Defines or implements llm_build_mamba_base at L136, ggml_tensor at L158.
- [ ] [src/models/granite-swa.cpp:L1](../../../../OSS/llama.cpp/src/models/granite-swa.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/granite-swa.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/inkling2-loop.cpp:L1](../../../../OSS/llama.cpp/src/models/inkling2-loop.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/inkling2-loop.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/inkling2.cpp:L1](../../../../OSS/llama.cpp/src/models/inkling2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/inkling2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/jamba.cpp:L145](../../../../OSS/llama.cpp/src/models/jamba.cpp#L145) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/jamba.cpp#L145) — Defines or implements ggml_tensor at L145.
- [ ] [src/models/kimi-linear.cpp:L175](../../../../OSS/llama.cpp/src/models/kimi-linear.cpp#L175) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/kimi-linear.cpp#L175) — Defines or implements causal_conv1d at L175, ggml_element_size at L211.
- [ ] [src/models/mamba-base.cpp:L1](../../../../OSS/llama.cpp/src/models/mamba-base.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mamba-base.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/mamba.cpp:L1](../../../../OSS/llama.cpp/src/models/mamba.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mamba.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/mamba2.cpp:L1](../../../../OSS/llama.cpp/src/models/mamba2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mamba2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/rwkv6-base.cpp:L6](../../../../OSS/llama.cpp/src/models/rwkv6-base.cpp#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/rwkv6-base.cpp#L6) — Defines or implements llm_graph_context at L6.
- [ ] [src/models/rwkv6.cpp:L95](../../../../OSS/llama.cpp/src/models/rwkv6.cpp#L95) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/rwkv6.cpp#L95) — Defines or implements llm_build_rwkv6_base at L95.
- [ ] [src/models/rwkv6qwen2.cpp:L1](../../../../OSS/llama.cpp/src/models/rwkv6qwen2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/rwkv6qwen2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/rwkv7-base.cpp:L6](../../../../OSS/llama.cpp/src/models/rwkv7-base.cpp#L6) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/rwkv7-base.cpp#L6) — Defines or implements llm_graph_context at L6.
- [ ] [src/models/rwkv7.cpp:L125](../../../../OSS/llama.cpp/src/models/rwkv7.cpp#L125) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/rwkv7.cpp#L125) — Defines or implements llm_build_rwkv7_base at L125.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
