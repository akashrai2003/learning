# Registered tests: kernels/ops/gemm

**Scope:** test/registered/kernels/ops/gemm · **Tracked files:** 33 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 33 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/gemm/test_block_matmul_large_m.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_block_matmul_large_m.py#L26-L50) | .py | doc: Block-scaled FP8 and INT8 Triton matmuls must address rows past 2^31 elements of A defines: _fp8_full, _unit_scales, TestBlockMatmulLargeM |
| [test/registered/kernels/ops/gemm/test_channelwise_tuned_configs.py :L61-L85](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_channelwise_tuned_configs.py#L61-L85) | .py | doc: Tests for the tuned per-token x per-channel (channelwise) FP8 GEMM tables. defines: _table_paths, _load, rtx_pro_5000, test_table_is_well_formed, test_rtx_pro_5000_tables_are_present_a… |
| [test/registered/kernels/ops/gemm/test_convrot_int8.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_convrot_int8.py#L24-L48) | .py | defines: _device_supported, _channel_shift, _make_inputs, _regular_hadamard, _reference_rotate_quantize, test_rotate_quantize_matches_hadamard_reference, _fused_rel_l2, test_error_is_indepe… |
| [test/registered/kernels/ops/gemm/test_cutedsl_bf16_gemm.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_cutedsl_bf16_gemm.py#L33-L57) | .py | doc: Tests for the CuTe DSL BF16 GEMM kernels. defines: test_cutedsl_bf16_gemm, test_empty_batch_not_tgv_eligible, test_cutedsl_bf16_gemm_empty_batch, test_k3_front_fp32_router_sm107 |
| [test/registered/kernels/ops/gemm/test_cutedsl_dsv3_fused_a_gemm.py :L32-L50](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_cutedsl_dsv3_fused_a_gemm.py#L32-L50) | .py | doc: Tests for the CuTe DSL DeepSeek-V3 fused-A GEMM kernel. defines: test_dsv3_fused_a_gemm |
| [test/registered/kernels/ops/gemm/test_cutedsl_dual_gemm.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_cutedsl_dual_gemm.py#L23-L47) | .py | doc: Correctness tests for the Blackwell CuTe DSL dual GEMM. defines: _make_inputs, _reference, _make_float_inputs, _float_reference, TestCuteDSLDualGemm |
| [test/registered/kernels/ops/gemm/test_dsv3_fused_a_gemm.py :L29-L47](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_dsv3_fused_a_gemm.py#L29-L47) | .py | doc: Tests for JIT dsv3_fused_a_gemm kernel. defines: test_dsv3_fused_a_gemm |
| [test/registered/kernels/ops/gemm/test_dsv4_wo_a.py :L34-L58](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_dsv4_wo_a.py#L34-L58) | .py | doc: MXFP8 epilogues stay bitwise identical to FlashInfer's standalone quantizer. defines: test_wo_a_partial_quant_matches_quantize |
| [test/registered/kernels/ops/gemm/test_fp8_blockwise_gemm.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_fp8_blockwise_gemm.py#L18-L42) | .py | defines: cdiv, scale_shape, baseline_scaled_mm, _test_accuracy_once, test_accuracy |
| [test/registered/kernels/ops/gemm/test_fused_a_gemm.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_fused_a_gemm.py#L21-L45) | .py | doc: Tests for the fused-A GEMM dispatcher's eligibility check. defines: _Linear, test_fused_a_gemm_eligibility |
| [test/registered/kernels/ops/gemm/test_gptq_marlin.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_gptq_marlin.py#L33-L57) | .py | defines: test_gptq_marlin_gemm |
| [test/registered/kernels/ops/gemm/test_hc_mix.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_hc_mix.py#L21-L45) | .py | defines: _reference_mix, _make_inputs, test_fused_hc_mix_matches_reference, test_fused_hc_mix_no_less_accurate_than_eager, test_fused_hc_mix_gate_rejects_prefill_rows |
| [test/registered/kernels/ops/gemm/test_hc_mix_flydsl.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_hc_mix_flydsl.py#L21-L45) | .py | defines: test_gated_residual_dispatch, test_gated_residual_dispatch_many_rows, test_inference_tensor_weight_cache |
| [test/registered/kernels/ops/gemm/test_hc_npu.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_hc_npu.py#L26-L50) | .py | doc: NPU HC normalization, mixing and residual injection. defines: test_hc_outputs |
| [test/registered/kernels/ops/gemm/test_hopper_bf16_gemv.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_hopper_bf16_gemv.py#L15-L39) | .py | doc: Tests the Hopper single-token bf16 GEMV JIT kernel against torch (cuBLAS + defines: _is_sm90, TestHopperBf16Gemv |
| [test/registered/kernels/ops/gemm/test_inkling_rel_proj.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_inkling_rel_proj.py#L19-L43) | .py | doc: rel_proj_small_t: the single-launch small-t rel projection (optional tau defines: _make_r, _ref, test_rel_proj_small_t, test_rel_proj_tau_isolation |
| [test/registered/kernels/ops/gemm/test_int8_scaled_mm_via_int_mm.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_int8_scaled_mm_via_int_mm.py#L22-L46) | .py | doc: int8_scaled_mm_via_int_mm: torch._int_mm + one fused Triton epilogue (the XPU int8 GEMM). defines: _reference, TestInt8ScaledMmViaIntMm |
| [test/registered/kernels/ops/gemm/test_kimi_k3_latent_tail_hip.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_kimi_k3_latent_tail_hip.py#L22-L46) | .py | doc: The gfx950 latent-MoE tail must match the projection with RMS scaling factored out. defines: _beyond_ulp, TestKimiK3LatentTailHip |
| [test/registered/kernels/ops/gemm/test_linear_bf16_fp32_hpc.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_linear_bf16_fp32_hpc.py#L39-L63) | .py | doc: Numerical tests for the HPC-Ops bf16xfp32 router GEMM path. defines: TestLinearBf16Fp32Hpc |
| [test/registered/kernels/ops/gemm/test_marlin_moe_gemv.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_marlin_moe_gemv.py#L15-L39) | .py | doc: Marlin MoE GEMV against the Marlin MoE GEMM on the same repacked NVFP4 / MXFP8 defines: _is_sm90, _metadata, _nvfp4_marlin, _mxfp8_marlin, TestMarlinMoeGemv |
| [test/registered/kernels/ops/gemm/test_minimax_fused_qkv_index_gemm.py :L11-L35](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_minimax_fused_qkv_index_gemm.py#L11-L35) | .py | defines: _pack_weight_scale, test_fused_equals_separate |
| [test/registered/kernels/ops/gemm/test_muse_spark_router_gemv_cutedsl.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_muse_spark_router_gemv_cutedsl.py#L31-L55) | .py | doc: Muse Spark FP32 router logits (MuseSpark1xRouter): FP64 semantics, dispatch and graph state. defines: _router, _inputs, _check, test_router_logits_semantics, test_router_logits_other_s… |
| [test/registered/kernels/ops/gemm/test_mxfp8_amd_gfx95.py :L42-L66](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_mxfp8_amd_gfx95.py#L42-L66) | .py | doc: The gfx950 native MXFP8 GEMV and the native / aiter dense routes against fp64 and the bf16-dequant route: within one bf16 ulp, repeatable, batch-invariant. defines: _quant_weight_block… |
| [test/registered/kernels/ops/gemm/test_nvfp4_marlin.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_nvfp4_marlin.py#L31-L55) | .py | defines: test_nvfp4_marlin_support_and_scale_transforms_sm80_sm90_sm120, test_nvfp4_marlin_dense_matches_dequant_reference |
| [test/registered/kernels/ops/gemm/test_pi05_modelopt_fp8_cuda.py :L41-L65](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_pi05_modelopt_fp8_cuda.py#L41-L65) | .py | doc: Real ModelOpt calibration -> native fused PiGemma FP8 -> graph replay. defines: tiny_core, TestPi05ModelOptFp8CUDA |
| [test/registered/kernels/ops/gemm/test_quack_swiglu_gemm.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_quack_swiglu_gemm.py#L19-L43) | .py | doc: Tests for the SM120 quack gate_up GEMM with SwiGLU fused into its epilogue. defines: _swiglu_ref, TestQuackSwigluGemm |
| [test/registered/kernels/ops/gemm/test_router_gemv.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_router_gemv.py#L28-L52) | .py | doc: Tests for the router-logits GEMV and the BF16x3 router GEMM with FP32 gates. defines: _inputs, _max_error, test_bf16x3_split_reconstructs_fp32_exactly, test_fp32_gate_gemv_matches_fp64… |
| [test/registered/kernels/ops/gemm/test_router_gemv_gfx950.py :L17-L41](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_router_gemv_gfx950.py#L17-L41) | .py | doc: The gfx950 router GEMV keeps fp32 accuracy and is deterministic on both split-K reductions. defines: TestRouterGemv |
| [test/registered/kernels/ops/gemm/test_router_gemv_hip.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_router_gemv_hip.py#L23-L47) | .py | doc: The ROCm bf16 x bf16 -> fp32 GEMMs of DeepSeek-V4 keep fp32 accuracy. defines: TestRouterGemvHip |
| [test/registered/kernels/ops/gemm/test_sm120_bf16_linear.py :L27-L51](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_sm120_bf16_linear.py#L27-L51) | .py | doc: BF16 NT backend parity and independent CUDA graph scratch lifetimes. defines: inputs, test_precision_and_updated_operands, test_nan_inf_and_zero_propagation, test_graphs_captured_on_on… |
| [test/registered/kernels/ops/gemm/test_sm120_fp8_linear.py :L57-L81](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_sm120_fp8_linear.py#L57-L81) | .py | doc: Correctness and dispatch tests for SM12x small-M FP8 linear. defines: _make_inputs, _reference, _assert_matches_flashinfer, _run_sm120, test_deterministic_modelopt_fp8_preserves_cached… |
| [test/registered/kernels/ops/gemm/test_tiny_gemm.py :L53-L77](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_tiny_gemm.py#L53-L77) | .py | doc: Tests for the JIT tiny GEMM kernels (SIMT and MMA templates). defines: _skip_unsupported, _supported, _run, _build_all_modules, _check, test_tiny_gemm, test_tiny_gemm_fp32_weights, tes… |
| [test/registered/kernels/ops/gemm/test_triton_scaled_mm.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/gemm/test_triton_scaled_mm.py#L16-L40) | .py | defines: torch_scaled_mm, TestScaledMM |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
