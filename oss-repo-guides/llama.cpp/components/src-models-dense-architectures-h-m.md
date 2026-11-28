# Src Models Dense Architectures H M

These architecture implementations build GGML graphs from GGUF metadata and model tensor names. Shared registry/loading supplies hyperparameters and weights; architecture code builds layers and output nodes; GGML executes the graph. Compare family members for tensor naming, attention/position logic, state, and output behavior.

**Scope:** 36 tracked paths. **Pinned snapshot:** 786da85942d2.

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

- [ ] [src/models/hrm-text.cpp:L176](../../../../OSS/llama.cpp/src/models/hrm-text.cpp#L176) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/hrm-text.cpp#L176) — Defines or implements llm_graph_context at L176.
- [ ] [src/models/hunyuan-dense.cpp:L1](../../../../OSS/llama.cpp/src/models/hunyuan-dense.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/hunyuan-dense.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/hy-v3.cpp:L221](../../../../OSS/llama.cpp/src/models/hy-v3.cpp#L221) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/hy-v3.cpp#L221) — Defines or implements llm_graph_context at L221.
- [ ] [src/models/hy-v4-flash.cpp:L20](../../../../OSS/llama.cpp/src/models/hy-v4-flash.cpp#L20) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/hy-v4-flash.cpp#L20) — Defines or implements hy_v4_flash_rope_to_neox at L20, hy_v4_flash_pos at L28.
- [ ] [src/models/hy-v4.cpp:L12](../../../../OSS/llama.cpp/src/models/hy-v4.cpp#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/hy-v4.cpp#L12) — Defines or implements hy_v4_elem_offset at L12, hy_v4_view_1d at L16.
- [ ] [src/models/internlm2.cpp:L1](../../../../OSS/llama.cpp/src/models/internlm2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/internlm2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/jais.cpp:L1](../../../../OSS/llama.cpp/src/models/jais.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/jais.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/jais2.cpp:L1](../../../../OSS/llama.cpp/src/models/jais2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/jais2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/k2-horizon.cpp:L122](../../../../OSS/llama.cpp/src/models/k2-horizon.cpp#L122) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/k2-horizon.cpp#L122) — Defines or implements k2_horizon_group_rms_norm at L122.
- [ ] [src/models/kimi-k3.cpp:L236](../../../../OSS/llama.cpp/src/models/kimi-k3.cpp#L236) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/kimi-k3.cpp#L236) — Defines or implements llm_build_delta_net_base at L236.
- [ ] [src/models/kimi-k31.cpp:L263](../../../../OSS/llama.cpp/src/models/kimi-k31.cpp#L263) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/kimi-k31.cpp#L263) — Defines or implements llm_build_delta_net_base at L263.
- [ ] [src/models/kolibri1.cpp:L69](../../../../OSS/llama.cpp/src/models/kolibri1.cpp#L69) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/kolibri1.cpp#L69) — Defines or implements llm_graph_context at L69.
- [ ] [src/models/laguna.cpp:L1](../../../../OSS/llama.cpp/src/models/laguna.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/laguna.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/lfm-base.cpp:L1](../../../../OSS/llama.cpp/src/models/lfm-base.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/lfm-base.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/lfm2.cpp:L160](../../../../OSS/llama.cpp/src/models/lfm2.cpp#L160) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/lfm2.cpp#L160) — Defines or implements llm_build_lfm_base at L160, constexpr at L201.
- [ ] [src/models/lfm3.cpp:L100](../../../../OSS/llama.cpp/src/models/lfm3.cpp#L100) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/lfm3.cpp#L100) — Defines or implements llm_build_lfm_base at L100, constexpr at L160.
- [ ] [src/models/lilicorr.cpp:L132](../../../../OSS/llama.cpp/src/models/lilicorr.cpp#L132) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/lilicorr.cpp#L132) — Defines or implements ggml_scale at L132.
- [ ] [src/models/limite.cpp:L1](../../../../OSS/llama.cpp/src/models/limite.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/limite.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/llada.cpp:L1](../../../../OSS/llama.cpp/src/models/llada.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/llada.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/maincoder.cpp:L1](../../../../OSS/llama.cpp/src/models/maincoder.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/maincoder.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/maion-coder.cpp:L1](../../../../OSS/llama.cpp/src/models/maion-coder.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/maion-coder.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/maple.cpp:L67](../../../../OSS/llama.cpp/src/models/maple.cpp#L67) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/maple.cpp#L67) — Defines or implements llm_graph_context at L67.
- [ ] [src/models/mellum.cpp:L138](../../../../OSS/llama.cpp/src/models/mellum.cpp#L138) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mellum.cpp#L138) — Defines or implements constexpr at L138.
- [ ] [src/models/metis16.cpp:L262](../../../../OSS/llama.cpp/src/models/metis16.cpp#L262) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/metis16.cpp#L262) — Defines or implements llm_build_mamba_base at L262.
- [ ] [src/models/mimo2.cpp:L251](../../../../OSS/llama.cpp/src/models/mimo2.cpp#L251) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mimo2.cpp#L251) — Defines or implements llm_graph_context at L251.
- [ ] [src/models/minicpm.cpp:L1](../../../../OSS/llama.cpp/src/models/minicpm.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/minicpm.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/minicpm3.cpp:L1](../../../../OSS/llama.cpp/src/models/minicpm3.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/minicpm3.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/minimax-01.cpp:L67](../../../../OSS/llama.cpp/src/models/minimax-01.cpp#L67) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/minimax-01.cpp#L67) — Defines or implements llm_graph_input_la at L67.
- [ ] [src/models/minimax-m2.cpp:L1](../../../../OSS/llama.cpp/src/models/minimax-m2.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/minimax-m2.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/minimax-m3.cpp:L103](../../../../OSS/llama.cpp/src/models/minimax-m3.cpp#L103) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/minimax-m3.cpp#L103) — Defines or implements llm_graph_input_msa at L103, mctx at L106.
- [ ] [src/models/mistral-large4.cpp:L165](../../../../OSS/llama.cpp/src/models/mistral-large4.cpp#L165) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mistral-large4.cpp#L165) — Defines or implements llm_graph_context at L165.
- [ ] [src/models/mistral3.cpp:L97](../../../../OSS/llama.cpp/src/models/mistral3.cpp#L97) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mistral3.cpp#L97) — Defines or implements llama_model_mistral3 at L97, input_t_cond at L99.
- [ ] [src/models/mistral4.cpp:L1](../../../../OSS/llama.cpp/src/models/mistral4.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mistral4.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/mpt.cpp:L1](../../../../OSS/llama.cpp/src/models/mpt.cpp#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/mpt.cpp#L1) — Implementation translation unit for the subsystem named by its path; trace its callers and tests.
- [ ] [src/models/muse-glimmer.cpp:L59](../../../../OSS/llama.cpp/src/models/muse-glimmer.cpp#L59) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/muse-glimmer.cpp#L59) — Defines or implements llm_graph_context at L59.
- [ ] [src/models/muse-spark.cpp:L80](../../../../OSS/llama.cpp/src/models/muse-spark.cpp#L80) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/src/models/muse-spark.cpp#L80) — Defines or implements llm_graph_context at L80.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)
