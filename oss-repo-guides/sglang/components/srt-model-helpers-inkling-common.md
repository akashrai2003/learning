# Model helpers: inkling common

**Scope:** python/sglang/srt/models/inkling_common · **Tracked files:** 21 · **Revision:** 0d311f2508d8

Shared model-family helpers; read each helper with its importers, checkpoint conventions, and architecture tests.

## How the files collaborate

Model adapters are selected from model configuration/registry, load checkpoint-specific names and tensor layouts, then compose shared layers and return logits/features through ModelRunner. Pick one architecture and follow config → weight mapping → forward → attention/cache → output head; compare neighboring model tests for the contract that is shared.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 21 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/models/inkling_common/__init__.py :L1-L14](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/__init__.py#L1-L14) | .py | doc: Inkling model-specific building blocks (registry-skipped support package). |
| [python/sglang/srt/models/inkling_common/attn.py :L62-L86](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/attn.py#L62-L86) | .py | defines: get_inkling_relative_attention_score_mod, compute_log_scaling_tau, serving_attention_backend, _rel_proj_kernel_eligible, _fused_kv_store_eligible, RelLogitsProj, InklingQKVRLinear,… |
| [python/sglang/srt/models/inkling_common/dense_mlp.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/dense_mlp.py#L28-L52) | .py | defines: _InklingUnquantizedFusedMoEMethod, SharedExpertFp4Strategy, swiglu, swiglu_contiguous, InklingSwiglu, InklingDenseMLP, _sum_dim0, InklingBatchDenseMLP |
| [python/sglang/srt/models/inkling_common/hmlp.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/hmlp.py#L14-L38) | .py | defines: _prime_factors, plan_out_scales, fold_timespace_to_depth, HMLPPatchEncoder |
| [python/sglang/srt/models/inkling_common/inkling2_attn.py :L45-L69](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/inkling2_attn.py#L45-L69) | .py | defines: wave_fill_splits, AttentionSources, _stacked, QKL2Clip, Inkling2Attention |
| [python/sglang/srt/models/inkling_common/inkling2_attn_res.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/inkling2_attn_res.py#L6-L30) | .py | defines: block_attn_res, Inkling2AttnRes, Inkling2AttnResState |
| [python/sglang/srt/models/inkling_common/inkling2_loop.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/inkling2_loop.py#L12-L36) | .py | defines: Inkling2MessageController, stack_controller_weights, scaled_loop_queries, LoopMessageBank |
| [python/sglang/srt/models/inkling_common/inkling2_moe.py :L87-L111](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/inkling2_moe.py#L87-L111) | .py | defines: _capped_swiglu, _has_forward_hooks, RoutedOutput, Inkling2Gate, Inkling2Experts, _mega_moe_buffer, _DomainPages, domain_paged_empty … |
| [python/sglang/srt/models/inkling_common/inkling2_norm.py :L5-L29](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/inkling2_norm.py#L5-L29) | .py | defines: RMSNorm |
| [python/sglang/srt/models/inkling_common/inkling2_sconv.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/inkling2_sconv.py#L22-L46) | .py | defines: ShortConvolution |
| [python/sglang/srt/models/inkling_common/kernels/__init__.py](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/kernels/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/models/inkling_common/kernels/comm.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/kernels/comm.py#L70-L94) | .py | defines: _InklingArResources, _ar_jit, _ar_fused_jit, _get_inkling_ar_resources, ensure_inkling_ar_resources, _v4_enabled, stash_ar_shared, take_ar_shared … |
| [python/sglang/srt/models/inkling_common/kernels/sconv.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/kernels/sconv.py#L15-L39) | .py | defines: SconvDecodeMetadata, SconvExtendMetadata, SconvMetadataOut, _metadata_out, _conv_prefix_autotune_configs, _causal_conv1d_fwd_with_prefix_kernel, _seq_idx_from_cu_seqlens, _fused_de… |
| [python/sglang/srt/models/inkling_common/lora.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/lora.py#L12-L36) | .py | defines: InklingBatchDenseMLPWithLoRA, InklingBatchDenseMLPWithLoRAV2 |
| [python/sglang/srt/models/inkling_common/moe.py :L67-L91](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/moe.py#L67-L91) | .py | defines: _mm_fp32, _addmm_fp32, _load_gate_weight_padded, inkling_fused_gate_linear_with_fp32_out, linear_with_fp32_out, linear_with_pad, _logsigmoid_normalize, _renorm_topk_logits … |
| [python/sglang/srt/models/inkling_common/norm.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/norm.py#L13-L37) | .py | defines: RMSNorm |
| [python/sglang/srt/models/inkling_common/quantization/__init__.py :L1-L17](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/quantization/__init__.py#L1-L17) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/models/inkling_common/quantization/config.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/quantization/config.py#L26-L50) | .py | defines: _get_raw_quant_config, _map_exclude_modules, InklingQuantizationConfigBase, InklingModelOptNvfp4Config, get_quantization_config |
| [python/sglang/srt/models/inkling_common/quantization/quant.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/quantization/quant.py#L17-L41) | .py | defines: InklingMoEMethodBase, InklingNvfp4MoEMethod |
| [python/sglang/srt/models/inkling_common/sconv.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/sconv.py#L28-L52) | .py | defines: SconvType, ShortConvolution, _fused_gather_scatter_to_sconv_cache_kernel, fused_gather_scatter_to_sconv_cache, _fused_draft_extend_sconv_cache_kernel, fused_draft_extend_sconv_cache |
| [python/sglang/srt/models/inkling_common/util.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/models/inkling_common/util.py#L15-L39) | .py | defines: lora_compatible_layout_enabled, use_inkling_shared_fused_moe, bf16_routed_uses_stock_fused_moe, shared_sink_uses_trtllm_bf16, trtllm_bf16_weight_prep_enabled, deinterleave_gate_up,… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
