# Vllm / Model Executor / Layers

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 21

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/__init__.py`](../../../../OSS/vllm/vllm/model_executor/layers/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/model_executor/layers/activation.py#L22`](../../../../OSS/vllm/vllm/model_executor/layers/activation.py#L22) | Custom activation functions. **Symbols:** `_swiglustep_and_mul_kernel` (L22), `swiglustep_and_mul_triton` (L50), `grid` (L58), `FatreluAndMul` (L74), `__init__` (L88), `forward_native` (L96), `forward_cuda` (L103), `forward_xpu` (L110). |
| [`vllm/model_executor/layers/attention_layer_base.py#L14`](../../../../OSS/vllm/vllm/model_executor/layers/attention_layer_base.py#L14) | Base class for attention-like layers. **Symbols:** `AttentionLayerBase` (L14), `bind_kv_cache` (L29), `get_attn_backend` (L38), `get_kv_cache_config` (L43). |
| [`vllm/model_executor/layers/conv.py#L15`](../../../../OSS/vllm/vllm/model_executor/layers/conv.py#L15) | Conv Layer Class. **Symbols:** `ConvLayerBase` (L15), `__init__` (L20), `extra_repr` (L97), `Conv2dLayer` (L109), `_forward_mulmat` (L116), `_forward_conv` (L131), `forward_native` (L144), `forward_cuda` (L152). |
| [`vllm/model_executor/layers/dash_attention.py#L30`](../../../../OSS/vllm/vllm/model_executor/layers/dash_attention.py#L30) | DASH attention with page-aware RoPE and paged KV execution. **Symbols:** `RouterNorm` (L30), `__init__` (L31), `forward` (L36), `DashRouter` (L43), `__init__` (L44), `forward` (L52), `page_coordinates` (L57), `prompt_page_positions` (L94). |
| [`vllm/model_executor/layers/fused_allreduce_gemma_rms_norm.py#L58`](../../../../OSS/vllm/vllm/model_executor/layers/fused_allreduce_gemma_rms_norm.py#L58) | Manual fusion of tensor-parallel all-reduce with the following GemmaRMSNorm. **Symbols:** `_max_token_num` (L58), `_can_use_flashinfer` (L70), `_can_use_aiter_fused_ar_rms` (L119), `fused_allreduce_gemma_rms_norm` (L143), `allreduce_gemma_rms_norm_mxfp8` (L200). |
| [`vllm/model_executor/layers/fused_embed_norm.py#L31`](../../../../OSS/vllm/vllm/model_executor/layers/fused_embed_norm.py#L31) | Replicated input embedding + its fused gather/norm kernels. **Symbols:** `_rms_norm` (L31), `make_input_embedding` (L39), `has_full_vocab_on_rank` (L74), `_fused_embed_norm_kernel` (L86), `fused_embed_norm` (L111), `_fused_embed_eh_norm_kernel` (L154), `fused_embed_eh_norm` (L193). |
| [`vllm/model_executor/layers/fused_qk_norm_rope.py#L17`](../../../../OSS/vllm/vllm/model_executor/layers/fused_qk_norm_rope.py#L17) | Fused QK-RMSNorm + (partial) RoPE + gate copy Triton kernel. **Symbols:** `_fused_qk_rmsnorm_rope_gate_kernel` (L17), `fused_qk_rmsnorm_rope_gate` (L139). |
| [`vllm/model_executor/layers/indexer_topk.py#L47`](../../../../OSS/vllm/vllm/model_executor/layers/indexer_topk.py#L47) | Top-k kernels for the DSA sparse attention indexer. **Symbols:** `get_deep_select_stride_requirement` (L47), `is_deep_select_supported` (L52), `_get_empty_and_aligned_tensor` (L66), `deep_select_topk` (L80), `get_indexer_topk` (L145), `SparseIndexerTopk` (L149), `__init__` (L156), `resolve_backend` (L197). |
| [`vllm/model_executor/layers/layernorm.py#L21`](../../../../OSS/vllm/vllm/model_executor/layers/layernorm.py#L21) | Custom normalization layers. **Symbols:** `poly_norm` (L21), `RMSNorm` (L39), `__init__` (L48), `forward_native` (L79), `forward_cuda` (L101), `forward_xpu` (L122), `extra_repr` (L137), `GemmaRMSNorm` (L145). |
| [`vllm/model_executor/layers/lightning_attn.py#L13`](../../../../OSS/vllm/vllm/model_executor/layers/lightning_attn.py#L13) | Apply lightning attention algorithm **Symbols:** `_fwd_diag_kernel` (L13), `_fwd_kv_parallel` (L142), `_fwd_kv_reduce` (L251), `_fwd_none_diag_kernel` (L316), `_attention` (L398), `forward` (L400), `lightning_attention` (L536), `_linear_attn_decode_kernel` (L595). |
| [`vllm/model_executor/layers/linear.py#L70`](../../../../OSS/vllm/vllm/model_executor/layers/linear.py#L70) | Decorator to register a LinearMethod as supporting weight_loader_v2. **Symbols:** `register_weight_loader_v2_supported_method` (L70), `adjust_marlin_shard` (L76), `adjust_block_scale_shard` (L88), `adjust_scalar_to_fused_array` (L100), `LinearMethodBase` (L127), `create_weights` (L131), `apply` (L158), `UnquantizedLinearMethod` (L169). |
| [`vllm/model_executor/layers/logits_processor.py#L30`](../../../../OSS/vllm/vllm/model_executor/layers/logits_processor.py#L30) | A layer that compute logits from hidden_stats. **Symbols:** `_flashinfer_topk` (L30), `_topk` (L49), `LogitsProcessor` (L58), `__init__` (L69), `forward` (L98), `_gather_logits` (L126), `_apply_head` (L140), `_get_logits` (L184). |
| [`vllm/model_executor/layers/mhc.py#L17`](../../../../OSS/vllm/vllm/model_executor/layers/mhc.py#L17) | MHC pre block. **Symbols:** `_has_tilelang_mhc` (L17), `_has_aiter_mhc_fused` (L36), `_aiter_mhc_op_accepts_norm` (L47), `_has_aiter_mhc_fused_post_pre_delayed_rms_norm` (L65), `_aiter_mhc_supported` (L79), `_apply_mhc_norm` (L95), `MHCPreOp` (L109), `enabled` (L119). |
| [`vllm/model_executor/layers/mla.py#L22`](../../../../OSS/vllm/vllm/model_executor/layers/mla.py#L22) | Modules used in MLA. **Symbols:** `MLAModules` (L22), `MultiHeadLatentAttentionWrapper` (L44), `__init__` (L63), `forward` (L165). |
| [`vllm/model_executor/layers/resampler.py#L50`](../../../../OSS/vllm/vllm/model_executor/layers/resampler.py#L50) | Shared resampler perceiver network used in multimodal models and **Symbols:** `get_abs_pos` (L50), `get_1d_sincos_pos_embed_from_grid` (L75), `get_2d_sincos_pos_embed_from_grid` (L101), `get_2d_sincos_pos_embed` (L121), `BaseResampler` (L153), `__init__` (L160), `_repeat` (L202), `Resampler2` (L206). |
| [`vllm/model_executor/layers/rocm_paged_mxfp4_indexer.py#L22`](../../../../OSS/vllm/vllm/model_executor/layers/rocm_paged_mxfp4_indexer.py#L22) | Sparse attention indexer layers on aiter's paged MXFP4 kernels, for ROCm. **Symbols:** `RocmSparseAttnIndexer` (L22), `forward_hip` (L27), `RocmSparseMQAIndexer` (L57), `__init__` (L69), `forward` (L92). |
| [`vllm/model_executor/layers/sparse_attn_indexer.py#L103`](../../../../OSS/vllm/vllm/model_executor/layers/sparse_attn_indexer.py#L103) | Custom Sparse Attention Indexer layers. **Symbols:** `_assert_cutedsl_dcp_merge_supported` (L103), `_get_direct_dcp_topk_workspace` (L129), `_merge_dcp_topk_global` (L146), `dcp_gather_kv_rows` (L243), `_fused_indexer_q_rope_quant_kernel` (L260), `fused_indexer_q_rope_quant` (L342), `_upcast_logits_kernel` (L387), `as_fp32_logits` (L399). |
| [`vllm/model_executor/layers/sparse_mqa_indexer.py#L42`](../../../../OSS/vllm/vllm/model_executor/layers/sparse_mqa_indexer.py#L42) | Sparse Attention Indexer that scores only the candidate blocks. **Symbols:** `_prefill_k_workspaces` (L42), `_gather_prefill_chunk_k` (L56), `SparseMQAIndexer` (L77), `__init__` (L91), `_reserve_workspaces` (L124), `forward` (L131). |
| [`vllm/model_executor/layers/utils.py#L28`](../../../../OSS/vllm/vllm/model_executor/layers/utils.py#L28) | Utility methods for model layers. **Symbols:** `get_token_bin_counts_and_mask` (L28), `apply_penalties` (L45), `default_unquantized_gemm` (L88), `_FlashInferBf16Backend` (L103), `_bf16_mm_shape_supported` (L109), `_can_use_flashinfer_cutedsl_bf16` (L154), `_can_use_flashinfer_cudnn_bf16` (L174), `_get_flashinfer_bf16_backend` (L205). |
| [`vllm/model_executor/layers/vocab_parallel_embedding.py#L43`](../../../../OSS/vllm/vllm/model_executor/layers/vocab_parallel_embedding.py#L43) | Unquantized method for embeddings. **Symbols:** `UnquantizedEmbeddingMethod` (L43), `create_weights` (L48), `process_weights_after_loading` (L71), `apply` (L78), `embedding` (L92), `tie_weights` (L95), `pad_vocab_size` (L102), `vocab_range_from_per_partition_vocab_size` (L107). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 21 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 08 — Normalization, Residuals, and Stability](../../../originals/inference-engineering-curriculum/modules/08-normalization-residuals-and-stability.md)

### Combined weekly plans
- [Week 07: One reference Transformer](../../../weeks/week-07.md)
