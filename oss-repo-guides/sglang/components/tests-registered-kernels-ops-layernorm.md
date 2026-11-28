# Registered tests: kernels/ops/layernorm

**Scope:** test/registered/kernels/ops/layernorm · **Tracked files:** 24 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/layernorm/test_fused_eh_norm.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_fused_eh_norm.py#L17-L41) | .py | defines: _reference, test_fused_eh_norm_matches_reference, test_fused_eh_norm_zero_tokens, test_fused_eh_norm_row_strided_inputs |
| [test/registered/kernels/ops/layernorm/test_fused_qk_gemma_rmsnorm_gate.py :L13-L37](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_fused_qk_gemma_rmsnorm_gate.py#L13-L37) | .py | defines: reference_qk_gemma_rmsnorm_with_gate, test_fused_qk_gemma_rmsnorm_with_gate, test_gate_is_exact_copy, test_contiguous_k_also_works |
| [test/registered/kernels/ops/layernorm/test_fused_rms_fp8_group_quant.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_fused_rms_fp8_group_quant.py#L17-L41) | .py | defines: _fp8_available, _rmsnorm, _per_token_fp8_group_quant, _upcast_fp8_group, TestFusedRMSFP8GroupQuant |
| [test/registered/kernels/ops/layernorm/test_gemma4_qkv_norm.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_gemma4_qkv_norm.py#L16-L40) | .py | doc: Packed QKV normalization parity for DiffusionGemma. defines: TestGemma4QKVNorm |
| [test/registered/kernels/ops/layernorm/test_gemma_rmsnorm_round_sum.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_gemma_rmsnorm_round_sum.py#L21-L45) | .py | doc: Triton Gemma RMSNorm with ``round_sum`` matches the eager ``forward_native`` defines: test_gemma_fused_add_rmsnorm_matches_eager |
| [test/registered/kernels/ops/layernorm/test_grouped_gemma_rmsnorm.py :L11-L35](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_grouped_gemma_rmsnorm.py#L11-L35) | .py | defines: _reference_grouped_gemma_rmsnorm, test_empty_dp_rank, test_grouped_gemma_rmsnorm_correctness, test_grouped_gemma_rmsnorm_out_param |
| [test/registered/kernels/ops/layernorm/test_hc_boundary_hip.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_hc_boundary_hip.py#L22-L46) | .py | doc: The ROCm mHC boundary, its gfx950 prefill regime and the norm hosting its sinkhorn match the unfused forms. defines: _params, _ref_coefficients, _ref_post, _boundary, _all_equal, _boun… |
| [test/registered/kernels/ops/layernorm/test_hy4_decode_kernels.py :L20-L44](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_hy4_decode_kernels.py#L20-L44) | .py | defines: _reference_hy4_ihc_pre_kernel, _reference_hy4_ihc_pre, TestHy4DecodeKernels |
| [test/registered/kernels/ops/layernorm/test_hy4_hpc_ihc.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_hy4_hpc_ihc.py#L23-L47) | .py | defines: test_hpc_ihc_eager_graph_parity |
| [test/registered/kernels/ops/layernorm/test_layernorm_mlu.py :L13-L37](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_layernorm_mlu.py#L13-L37) | .py | doc: Tests for RMSNorm forward_mlu results. defines: TestRMSNormMLU |
| [test/registered/kernels/ops/layernorm/test_mhc_aiter_hip.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mhc_aiter_hip.py#L24-L48) | .py | doc: The AITER mHC route on gfx950: gate, fallback latch, and kernel numerics vs the Torch oracle. defines: TestAiterMHCGLM53Flash, TestMhcPostSplitH |
| [test/registered/kernels/ops/layernorm/test_mhc_bf16x3_sm120.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mhc_bf16x3_sm120.py#L38-L62) | .py | doc: SM120 reaches the compensated mHC projection through the explicit opt-in only. defines: _sm120_platform, _layer, _material, _fp64_triplet, test_opt_in_builds_bf16_parts_and_skips_deepg… |
| [test/registered/kernels/ops/layernorm/test_mhc_combine.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mhc_combine.py#L17-L41) | .py | defines: _reference, test_mhc_combine_matches_reference, test_mhc_combine_strided_pre |
| [test/registered/kernels/ops/layernorm/test_mhc_kernels.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mhc_kernels.py#L16-L40) | .py | defines: stated_tp_group, test_mhc_fused_post_pre_matches_unfused, _check_glm_boundary, _hopper_mhc_layer, _mhc_mix_inputs, _mhc_mix_reference, test_hopper_compensated_mhc, test_deepgemm_pr… |
| [test/registered/kernels/ops/layernorm/test_mhc_post_combine_norm_decode.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mhc_post_combine_norm_decode.py#L24-L48) | .py | doc: Fused decode mHC post + combine + RMSNorm (+ MXFP8) against the unfused kernels. defines: _inputs, _transition_rows, test_matches_unfused_across_thread_transitions, test_moe_input_matc… |
| [test/registered/kernels/ops/layernorm/test_mhc_sm120.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mhc_sm120.py#L21-L45) | .py | doc: SM120 mHC tuning keeps import, device and arithmetic boundaries intact. defines: _require_sm120, _inputs, _fused, _assert_bitwise, test_module_body_does_not_query_device_capability, te… |
| [test/registered/kernels/ops/layernorm/test_mhc_stream_mean.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mhc_stream_mean.py#L17-L41) | .py | defines: _assert_bitwise, test_matches_torch_mean_bitwise, test_extreme_values_bitwise, test_strided_rows_and_out_slot, test_out_with_other_dtype_takes_the_fallback |
| [test/registered/kernels/ops/layernorm/test_minimax_m3_rmsnorm.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_minimax_m3_rmsnorm.py#L38-L62) | .py | doc: Reference tests for MiniMax-M3 ROCm Gemma RMSNorm Triton kernels. defines: _gemma_rmsnorm_ref, test_gemma_rmsnorm_matches_reference, test_gemma_rmsnorm_accepts_strided_2d_input, test_g… |
| [test/registered/kernels/ops/layernorm/test_muse_spark_norm_ops.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_muse_spark_norm_ops.py#L23-L47) | .py | doc: Muse Spark fused norm ops: Triton/JIT backends against their torch reference. defines: _bf16_module, test_rms_norm_gate_matches_native, _boundary, test_norm_residual_matches_native |
| [test/registered/kernels/ops/layernorm/test_muse_spark_rmsnorm_nvfp4_quant.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_muse_spark_rmsnorm_nvfp4_quant.py#L21-L45) | .py | doc: Muse Spark RMSNorm + per-token NVFP4 quant: JIT kernel against the torch reference. defines: _run, test_rmsnorm_nvfp4_quant_matches_native |
| [test/registered/kernels/ops/layernorm/test_mxfp8_epilogue.py :L36-L60](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_mxfp8_epilogue.py#L36-L60) | .py | doc: MXFP8 epilogues stay bitwise identical to FlashInfer's standalone quantizer. defines: test_bitwise_identical_to_norm_then_quantize, test_combine_norm_mxfp8_padding_disjoint_from_live_r… |
| [test/registered/kernels/ops/layernorm/test_qknorm.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_qknorm.py#L19-L43) | .py | defines: sglang_aot_qknorm, sglang_jit_qknorm, flashinfer_qknorm, test_qknorm, test_two_rows_per_warp_match_one_row_per_warp, test_qknorm_packed_qkv, test_apply_qk_norm_empty_batch |
| [test/registered/kernels/ops/layernorm/test_rmsnorm.py :L69-L93](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_rmsnorm.py#L69-L93) | .py | doc: The rmsnorm family JIT kernel: plain, fused residual-add, fp8 per-tensor quant, HF rounding. defines: _prebuild_modules, _reference, _assert_close_16, _inputs, test_rmsnorm, test_fused… |
| [test/registered/kernels/ops/layernorm/test_triton_qk_rmsnorm.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/layernorm/test_triton_qk_rmsnorm.py#L19-L43) | .py | defines: _fused_qkv_a, _split, test_strided_slices_match_torch, test_3d_and_column_strided_inputs |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
