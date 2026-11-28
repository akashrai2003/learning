# Model helpers: deepseek common

**Scope:** python/sglang/srt/models/deepseek_common · **Tracked files:** 26 · **Revision:** 0d311f2508d8

Shared model-family helpers; read each helper with its importers, checkpoint conventions, and architecture tests.

## How the files collaborate

Model adapters are selected from model configuration/registry, load checkpoint-specific names and tensor layouts, then compose shared layers and return logits/features through ModelRunner. Pick one architecture and follow config → weight mapping → forward → attention/cache → output head; compare neighboring model tests for the contract that is shared.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 26 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/models/deepseek_common/__init__.py](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/models/deepseek_common/amd/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/models/deepseek_common/amd/aiter_intree_configs/triton/gfx950/gemm_a8w8_blockscale_preshuffled/GEMM-A8W8_BLOCKSCALE_PRESHUFFLED-N=2048-K=7168.json :L1-L25](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/aiter_intree_configs/triton/gfx950/gemm_a8w8_blockscale_preshuffled/GEMM-A8W8_BLOCKSCALE_PRESHUFFLED-N%3D2048-K%3D7168.json#L1-L25) | .json | JSON keys: M_LEQ_1, M_LEQ_4, M_LEQ_8, M_LEQ_16, M_LEQ_32, M_LEQ_64, M_LEQ_128, M_LEQ_256, M_LEQ_512, any |
| [python/sglang/srt/models/deepseek_common/amd/aiter_intree_configs/triton/gfx950/gemm_a8w8_blockscale_preshuffled/GEMM-A8W8_BLOCKSCALE_PRESHUFFLED-N=7168-K=2048.json :L1-L25](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/aiter_intree_configs/triton/gfx950/gemm_a8w8_blockscale_preshuffled/GEMM-A8W8_BLOCKSCALE_PRESHUFFLED-N%3D7168-K%3D2048.json#L1-L25) | .json | JSON keys: M_LEQ_1, M_LEQ_4, M_LEQ_8, M_LEQ_16, M_LEQ_32, M_LEQ_64, M_LEQ_128, M_LEQ_256, M_LEQ_512, any |
| [python/sglang/srt/models/deepseek_common/amd/aiter_intree_configs/triton/gfx950/gemm_a8w8_blockscale_preshuffled/GEMM-A8W8_BLOCKSCALE_PRESHUFFLED-N=8192-K=1536.json :L1-L25](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/aiter_intree_configs/triton/gfx950/gemm_a8w8_blockscale_preshuffled/GEMM-A8W8_BLOCKSCALE_PRESHUFFLED-N%3D8192-K%3D1536.json#L1-L25) | .json | JSON keys: M_LEQ_1, M_LEQ_4, M_LEQ_8, M_LEQ_16, M_LEQ_32, M_LEQ_64, M_LEQ_128, M_LEQ_256, M_LEQ_512, any |
| [python/sglang/srt/models/deepseek_common/amd/aiter_intree_tune.py :L87-L111](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/aiter_intree_tune.py#L87-L111) | .py | doc: In-tree copies of DeepSeek-V4 tuning changes that are not yet in the aiter pin. defines: IntreeReport, _env_on, _json_digest, select_triton_overrides, install_triton_json, make_mhc_til… |
| [python/sglang/srt/models/deepseek_common/amd/deepseek_v2_hip_act.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/deepseek_v2_hip_act.py#L16-L40) | .py | doc: ROCm activation route of DeepseekV2MLP: aiter's fused clamp + silu-and-mul for 128-wide half defines: resolve_fused_clamp_route, silu_and_mul_clamp |
| [python/sglang/srt/models/deepseek_common/amd/deepseek_v2_hip_moe.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/deepseek_v2_hip_moe.py#L17-L41) | .py | doc: ROCm glue of DeepseekV2MoE: V4.1's split-K decode router and the fused all-reduce + mHC defines: router_max_tokens, batch_has_images, forward_gate, smallm_router_topk_output |
| [python/sglang/srt/models/deepseek_common/amd/deepseek_v4_fused_mhc.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/deepseek_v4_fused_mhc.py#L43-L67) | .py | defines: MhcPostOperands, _is_fused_mhc_post_pre_enabled, _is_aiter_gfx95_mhc_available, _is_production_mhc_enabled, is_cross_layer_mhc_fusion_enabled, _get_triton_mhc_post_pre_ops, _get_fu… |
| [python/sglang/srt/models/deepseek_common/amd/deepseek_v4_gfx95_dense.py :L45-L69](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/deepseek_v4_gfx95_dense.py#L45-L69) | .py | doc: gfx950 dense route of the DeepSeek-V4 attention for 32-wide-block (V4.1) fp8 checkpoints: the defines: fused_rmsnorm_fp8_quant_eligible, fused_rmsnorm_fake_quant_eligible, _mxfp8_consu… |
| [python/sglang/srt/models/deepseek_common/amd/deepseek_v4_hip.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/deepseek_v4_hip.py#L44-L68) | .py | doc: ROCm glue of deepseek_v4: the branches the model takes under _is_hip, bound there as defines: init_mqa_layer, wo_a_emits_fp8_grid, wo_a_split_k_allowed, wo_a_fp8_block32_enabled, use_f… |
| [python/sglang/srt/models/deepseek_common/amd/deepseek_v4_wo_a_fp8.py :L122-L146](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/amd/deepseek_v4_wo_a_fp8.py#L122-L146) | .py | doc: DeepSeek-V4 ``wo_a`` (MLA output-absorb) fp8 GEMM for AMD gfx950 and gfx1250. defines: is_wo_a_fp8_mxscale_supported, is_wo_a_fp8_block32_supported, is_wo_a_fp8_fused_invrope_supported… |
| [python/sglang/srt/models/deepseek_common/attention_backend_handler.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_backend_handler.py#L39-L63) | .py | defines: resolve_rocm_forward_method, AttentionBackendRegistry, _dispatch_mla_subtype, handle_attention_ascend, _get_sum_extend_prefix_lens, _support_mha_one_shot, _handle_attention_backend… |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/__init__.py :L1-L17](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/__init__.py#L1-L17) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_methods.py :L4-L28](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_methods.py#L4-L28) | .py | defines: AttnForwardMethod |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mha.py :L49-L73](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mha.py#L49-L73) | .py | defines: resolve_attn_backend, use_dense_prefix_kv, use_packed_prefix_chunks, use_fused_prefix_extend, forward_dsa_indexer_for_mha, DeepseekMHAForwardMixin |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mha_rocm.py :L59-L83](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mha_rocm.py#L59-L83) | .py | doc: AMD/ROCm multi-head attention forward path for DeepSeek models. defines: DeepseekMHARocmForwardMixin |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla.py :L84-L108](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla.py#L84-L108) | .py | defines: is_kv_b_lora_active, MlaBmmFusionPlan, _select_local_dcp_heads_for_autotune, bcg_dcp_extend_kv_gather, _apply_attention_output_gate, _finish_absorb_output, DeepseekMLAForwardMixin |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla_fused_rope_cpu.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla_fused_rope_cpu.py#L19-L43) | .py | defines: DeepseekMLACpuForwardMixin |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla_fused_rope_rocm.py :L33-L57](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla_fused_rope_rocm.py#L33-L57) | .py | defines: DeepseekMLAFusedRopeRocmForwardMixin |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla_rocm.py :L175-L199](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/forward_mla_rocm.py#L175-L199) | .py | doc: AMD/ROCm absorbed multi-latent attention forward path for DeepSeek models. defines: _absorb_bmm_config, _gfx1250_absorb_bmm_ok, _absorb_weight_bf16, rocm_absorb_q_bmm, rocm_absorb_v_bm… |
| [python/sglang/srt/models/deepseek_common/attention_forward_methods/triton_qk_rmsnorm.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/attention_forward_methods/triton_qk_rmsnorm.py#L25-L49) | .py | doc: Triton fused q/k RMSNorm for MLA attention. defines: _qk_rmsnorm_kernel, _rows, fused_qk_rmsnorm_triton, _rmsnorm_torch, fused_qk_rmsnorm_torch |
| [python/sglang/srt/models/deepseek_common/decoder_swa_bounded_replay.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/decoder_swa_bounded_replay.py#L16-L40) | .py | defines: late_layer_dp_counts, enter_late_layer_dp, exit_late_layer_dp |
| [python/sglang/srt/models/deepseek_common/deepseek_weight_loader.py :L86-L110](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/deepseek_weight_loader.py#L86-L110) | .py | defines: has_expert_input_scale_checkpoint, expert_input_scale_has_destination, _clone_if_runai_streamed_tensor, _get_indexer_weight_block_size, _resolve_quark_fp8_block_scale_name, _resolv… |
| [python/sglang/srt/models/deepseek_common/moe_transport.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/moe_transport.py#L44-L68) | .py | doc: MoE operand transport and completion, preserving source residual rows. defines: shared_expert_runs_locally, _every_row_routed, _mask_dp_pad_rows, _attn_tp_all_gather_chunks, MoeRowTran… |
| [python/sglang/srt/models/deepseek_common/utils.py :L82-L106](../../../../OSS/sglang/python/sglang/srt/models/deepseek_common/utils.py#L82-L106) | .py | defines: _is_block_scale_fp8, awq_dequantize_func, enable_nextn_moe_bf16_cast_to_fp8, is_wint4afp8_or_wint4a16_config, fuse_qkv_a_proj_tensors, quant_blocks_shared_experts_fusion, _get_llam… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
