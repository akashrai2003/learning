# Registered tests: kernels/ops/quantization

**Scope:** test/registered/kernels/ops/quantization · **Tracked files:** 28 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 28 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/quantization/test_aiter_fp8_quant_triton.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_aiter_fp8_quant_triton.py#L24-L48) | .py | doc: Fused producers that quantize like aiter's HIP quant kernels for the gfx95 GEMMs. defines: _gate_up, test_swiglu_oai_fp8_per_token_writes_the_separate_kernels_bytes, test_swiglu_oai_fp… |
| [test/registered/kernels/ops/quantization/test_awq_dequant.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_awq_dequant.py#L28-L52) | .py | doc: unittest version of the AWQ Triton kernel tests. defines: reverse_awq_order, awq_dequantize_torch, TestAWQTriton |
| [test/registered/kernels/ops/quantization/test_awq_dequantize.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_awq_dequantize.py#L15-L39) | .py | defines: reverse_awq_order, awq_dequantize_torch, test_awq_dequantize_jit_vs_torch |
| [test/registered/kernels/ops/quantization/test_awq_marlin_moe_repack.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_awq_marlin_moe_repack.py#L21-L45) | .py | defines: test_awq_marlin_moe_repack_shape |
| [test/registered/kernels/ops/quantization/test_awq_marlin_repack.py :L20-L44](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_awq_marlin_repack.py#L20-L44) | .py | defines: test_awq_marlin_repack_correct |
| [test/registered/kernels/ops/quantization/test_compressed_tensors_fp4_numeric.py :L60-L84](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_compressed_tensors_fp4_numeric.py#L60-L84) | .py | doc: Numeric tests for the weight-only FP4 compressed-tensors schemes. defines: _rel_err, _make_weight, _build_linear, test_linear_matches_dequant_reference, test_marlin_linear_bias, test_m… |
| [test/registered/kernels/ops/quantization/test_dsv4_dense_mxscale_gfx95.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_dsv4_dense_mxscale_gfx95.py#L30-L54) | .py | doc: DeepSeek-V4 dense 128x128 block-fp8 linears on aiter's e8m0 mxscale bpreshuffle defines: _ue8m0_ref_quant, _aiter_has_dense_mxscale, TestDsv4DenseMxscale |
| [test/registered/kernels/ops/quantization/test_dsv4_fp8_cast.py :L37-L61](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_dsv4_fp8_cast.py#L37-L61) | .py | doc: The DSv4 fp8 e4m3 conversion on its own, byte for byte against torch. defines: _representable, _domain, _as_bytes, TestDsv4Fp8Cast |
| [test/registered/kernels/ops/quantization/test_fp4_indexer_quant.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_fp4_indexer_quant.py#L25-L49) | .py | defines: test_quantize_fp4_indexer_tensor, test_prefill_quantization_matches_single_row_and_replay, test_prefill_quantization_nonfinite_group_replay |
| [test/registered/kernels/ops/quantization/test_fp8_grid_producers_gfx95.py :L36-L60](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_fp8_grid_producers_gfx95.py#L36-L60) | .py | doc: The gfx950 fused fp8-grid producers (RMSNorm + fake-quant, clamp + silu * mul, wo_a defines: _reference_norm, _reference_fake_quant, _ulp, TestRmsnormFakeQuantFp8, _silu_mul_clamp_refe… |
| [test/registered/kernels/ops/quantization/test_fp8_kernel.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_fp8_kernel.py#L19-L43) | .py | defines: TestPerTokenGroupQuantFP8, TestFlashinferBmmPrequantizedInput |
| [test/registered/kernels/ops/quantization/test_fp8_utils_aiter.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_fp8_utils_aiter.py#L29-L53) | .py | defines: TestAiterFp8Utils |
| [test/registered/kernels/ops/quantization/test_fp8_wo_a.py :L36-L60](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_fp8_wo_a.py#L36-L60) | .py | doc: DeepSeek-V4 wo_a FP8 activation quant for DeepGEMM fp8_einsum. defines: TestDeepSeekV4FP8WoA |
| [test/registered/kernels/ops/quantization/test_fused_norm_act_fp8_group_quant_gfx95.py :L36-L60](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_fused_norm_act_fp8_group_quant_gfx95.py#L36-L60) | .py | doc: Fused 1x128 FP8 input quant (RMSNorm and SiLU-and-mul) vs the unfused path defines: _e4m3_ulp, _ref_quant, TestFusedNormActFp8GroupQuant |
| [test/registered/kernels/ops/quantization/test_gptq_marlin_repack.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_gptq_marlin_repack.py#L39-L63) | .py | defines: test_gptq_marlin_repack |
| [test/registered/kernels/ops/quantization/test_gptq_triton.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_gptq_triton.py#L29-L53) | .py | doc: Tests for the ROCm GPTQ Triton W4A16 path (GPTQTritonLinearKernel). defines: to_int32, pack_along_k, pack_along_n, make_layer, rel_error, TestGPTQTriton |
| [test/registered/kernels/ops/quantization/test_groupwise_int8_dequant.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_groupwise_int8_dequant.py#L18-L42) | .py | defines: test_group_boundaries_and_alignment, test_fp32_multiply_before_bf16_rounding, test_compile_and_cuda_graph |
| [test/registered/kernels/ops/quantization/test_hadamard_jit.py :L142-L166](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_hadamard_jit.py#L142-L166) | .py | defines: _parse_hadamard_str, hadamard_transform_ref, hadamard_transform_mn_ref, test_hadamard_transform, test_hadamard_transform_non_power_of_two, test_hadamard_transform_3d_input, test_ha… |
| [test/registered/kernels/ops/quantization/test_mxfp4_dequant.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_mxfp4_dequant.py#L19-L43) | .py | doc: MXFP4 (packed e2m1 + E8M0 scale) -> bf16 dequantization JIT kernel. defines: _reference, _make_inputs, _assert_same_bits, test_matches_reference, test_every_code_and_edge_scales, test_… |
| [test/registered/kernels/ops/quantization/test_mxfp8_group_quant.py :L24-L48](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_mxfp8_group_quant.py#L24-L48) | .py | doc: MXFP8 group quantization (1x32 block, ROUND_UP E8M0 scale) JIT kernel. defines: _build_all, _make_input, _reference_scale, _dequant_scale, _reference_values, test_matches_reference, te… |
| [test/registered/kernels/ops/quantization/test_mxfp8_swizzled.py :L21-L36](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_mxfp8_swizzled.py#L21-L36) | .py | doc: The swizzled MXFP8 quantizer against ``flashinfer.mxfp8_quantize``: payload and defines: test_quantize_swizzled_is_byte_exact, test_predicates_reject_unsupported_input |
| [test/registered/kernels/ops/quantization/test_nvfp4_native_kv_layout.py :L27-L51](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_nvfp4_native_kv_layout.py#L27-L51) | .py | doc: SM100 parity tests for SGLang's TRT-LLM-native NVFP4 KV layout. defines: test_nvfp4_native_layout_matches_flashinfer_reference, test_nvfp4_native_prefill_attention_matches_bf16_referen… |
| [test/registered/kernels/ops/quantization/test_per_tensor_quant_fp8.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_per_tensor_quant_fp8.py#L28-L52) | .py | defines: sglang_scaled_fp8_quant, torch_scaled_fp8_quant, test_jit_per_tensor_quant_compare_implementations, test_jit_per_tensor_quant_supports_3d |
| [test/registered/kernels/ops/quantization/test_per_token_group_quant.py :L50-L74](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_per_token_group_quant.py#L50-L74) | .py | doc: Correctness tests for the trait-driven per_token_group_quant JIT kernel. defines: _group_amax, _quantize, ref_fp8_fp32_scale, ref_int8, ref_fp8_ue8m0, ref_fp8_fp32_pow2, _check_fp32_po… |
| [test/registered/kernels/ops/quantization/test_per_token_group_quant_8bit_v2.py :L34-L58](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_per_token_group_quant_8bit_v2.py#L34-L58) | .py | defines: _alloc, test_v2_jit_matches_aot, test_v2_jit_masked_matches_aot |
| [test/registered/kernels/ops/quantization/test_per_token_quant_fp8.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_per_token_quant_fp8.py#L15-L39) | .py | defines: _run_impl, _assert_bitwise_equal, _warp_dispatch_num_tokens, test_per_token_quant_fp8_is_bit_exact, test_per_token_quant_fp8_zero_rows_are_bit_exact, test_per_token_quant_fp8_midpo… |
| [test/registered/kernels/ops/quantization/test_per_token_quant_int8_xpu.py :L19-L36](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_per_token_quant_int8_xpu.py#L19-L36) | .py | doc: per_token_quant_int8 on XPU (the dynamic activation quantizer of W8A8 int8). defines: TestPerTokenQuantInt8XPU |
| [test/registered/kernels/ops/quantization/test_w4a16_skinny_triton.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/quantization/test_w4a16_skinny_triton.py#L19-L43) | .py | doc: The AWQ -> skinny int4 repack against a torch reference, and the Triton skinny W4A16 GEMM defines: _to_int32, _awq_pack, _skinny_pack, test_repack_awq_w4_to_skinny_matches_reference, t… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
