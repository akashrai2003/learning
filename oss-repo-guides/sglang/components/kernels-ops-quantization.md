# Kernel operation wrappers: quantization

**Scope:** python/sglang/kernels/ops/quantization · **Tracked files:** 38 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 38 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/quantization/__init__.py :L63-L87](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/__init__.py#L63-L87) | .py | doc: Quantization kernels (per-token / per-token-group FP8 & INT8). defines: sgl_per_token_quant_fp8, sgl_per_token_group_quant_8bit |
| [python/sglang/kernels/ops/quantization/act_quant_tilelang.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/act_quant_tilelang.py#L28-L52) | .py | defines: fast_log2_ceil, fast_pow2, fast_round_scale, act_quant_kernel, act_quant |
| [python/sglang/kernels/ops/quantization/act_quant_triton.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/act_quant_triton.py#L10-L34) | .py | defines: _act_quant_kernel, act_quant |
| [python/sglang/kernels/ops/quantization/aiter_fp8_quant_triton.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/aiter_fp8_quant_triton.py#L20-L44) | .py | doc: Triton epilogues that quantize to FP8 like aiter's HIP quant kernels on gfx95. defines: _rcp, fp8_per_token_quant, fp8_group_quant, swiglu_oai_fp8_rows, _swiglu_oai_fp8_kernel, swiglu_… |
| [python/sglang/kernels/ops/quantization/awq_dequantize.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/awq_dequantize.py#L14-L38) | .py | defines: _jit_awq_dequantize_module, awq_dequantize |
| [python/sglang/kernels/ops/quantization/awq_marlin_repack.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/awq_marlin_repack.py#L15-L39) | .py | defines: _jit_awq_marlin_repack_module, awq_marlin_repack, awq_marlin_moe_repack |
| [python/sglang/kernels/ops/quantization/awq_triton.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/awq_triton.py#L14-L38) | .py | defines: awq_dequantize_kernel, awq_dequantize_triton, awq_dequantize_decomposition |
| [python/sglang/kernels/ops/quantization/bf16x3_split.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/bf16x3_split.py#L14-L38) | .py | doc: Split FP32 weights into three BF16 parts for BF16x3 tensor-core GEMMs. defines: _split_fp32_to_bf16x3_kernel, split_fp32_to_bf16x3 |
| [python/sglang/kernels/ops/quantization/dsa_quant_k_cache.py :L8-L32](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/dsa_quant_k_cache.py#L8-L32) | .py | defines: fp8_ds_mla_row_width, quantize_k_cache, quantize_k_cache_separate, _quantize_k_cache_fast_wrapped, _quantize_k_cache_fast, _quantize_k_cache_fast_separate, _quantize_k_cache_fast_k… |
| [python/sglang/kernels/ops/quantization/fp4_fake_quant.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/fp4_fake_quant.py#L16-L40) | .py | doc: Pure-torch FP4 fake quantization for DeepSeek-V4.1. defines: ceil_pow2, block_scale, round_fp4, fake_quant_fp4, fake_quant_compressed_kv |
| [python/sglang/kernels/ops/quantization/fp4_indexer_quant.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/fp4_indexer_quant.py#L11-L35) | .py | defines: _select_group_value, _ceil_ue8m0_exp, _fp4_e2m1_code, _fp4_e2m1_code_rne, quantize_fp4_indexer_row, _quantize_fp4_indexer_kernel, _quantize_fp4_indexer_rows, quantize_fp4_indexer_t… |
| [python/sglang/kernels/ops/quantization/fp4_to_fp8.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/fp4_to_fp8.py#L17-L41) | .py | doc: fp4 index vectors (four ue8m0 blocks of 32 e2m1 values) as e4m3 with one defines: _fp4_byte_to_fp8_pair, widen_fp4_to_fp8 |
| [python/sglang/kernels/ops/quantization/fp8_group_major_quant_ue8m0.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/fp8_group_major_quant_ue8m0.py#L20-L44) | .py | defines: make_name, _jit_module, _fp8_wo_a_group_major_quant_ue8m0_custom_op, fp8_wo_a_group_major_quant_ue8m0, sglang_per_token_group_quant_fp8_dsv4_wo_a, _fp8_wo_a_group_major_quant_ue8m0… |
| [python/sglang/kernels/ops/quantization/fp8_kernel.py :L98-L122](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/fp8_kernel.py#L98-L122) | .py | defines: is_fp8_fnuz, saturate_to_fp8_range, _block_quant_fp8_kernel, _block_quant_fp8_torch, block_quant_fp8, _per_token_group_quant_8bit, _per_token_group_quant_8bit_colmajor, _per_token_… |
| [python/sglang/kernels/ops/quantization/fp8_quantize.py :L33-L57](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/fp8_quantize.py#L33-L57) | .py | defines: _fp8_quantize_kernel, _flatten_to_2d, fp8_quantize |
| [python/sglang/kernels/ops/quantization/fp8_utils.py :L10-L26](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/fp8_utils.py#L10-L26) | .py | defines: use_fp8_e4b15_for_e4m3fn, fp8_dtype_to_triton |
| [python/sglang/kernels/ops/quantization/gptq_marlin_repack.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/gptq_marlin_repack.py#L18-L42) | .py | defines: _jit_gptq_marlin_repack_module, gptq_marlin_repack |
| [python/sglang/kernels/ops/quantization/gptq_triton.py :L62-L86](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/gptq_triton.py#L62-L86) | .py | doc: Triton W4A16 kernels for GPTQ checkpoints on ROCm. defines: _is_gfx1151, _gfx1151_w4a16_config, _repack_gptq_w4_to_skinny_kernel, repack_gptq_w4_to_skinny, _gptq_w4a16_skinny_gemm_kern… |
| [python/sglang/kernels/ops/quantization/groupwise_int8_dequant.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/groupwise_int8_dequant.py#L11-L35) | .py | defines: _groupwise_int8_dequant_kernel, _launch_dequant, _dequant_into, groupwise_int8_dequant |
| [python/sglang/kernels/ops/quantization/hadamard.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/hadamard.py#L15-L39) | .py | defines: _jit_hadamard_module, _hadamard_transform_impl, _hadamard_transform_fake_impl, hadamard_transform, hadamard_transform_12n, hadamard_transform_20n, hadamard_transform_28n, hadamard_… |
| [python/sglang/kernels/ops/quantization/inkling2_mxfp8_scales_sm120.py :L8-L19](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/inkling2_mxfp8_scales_sm120.py#L8-L19) | .py | doc: MXFP8 weight-scale layout for inkling2's SM120 CuTe grouped GEMM defines: mxfp8_weight_scales |
| [python/sglang/kernels/ops/quantization/int8_kernel.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/int8_kernel.py#L24-L48) | .py | defines: _per_token_quant_int8, per_token_quant_int8, _per_token_group_quant_int8, per_token_group_quant_int8, sglang_per_token_group_quant_int8 |
| [python/sglang/kernels/ops/quantization/mxfp4_dequant.py :L23-L47](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/mxfp4_dequant.py#L23-L47) | .py | doc: MXFP4 (packed e2m1 + 1x32 E8M0 scale) to bf16 dequantization. defines: _jit_mxfp4_dequant_module, mxfp4_dequant |
| [python/sglang/kernels/ops/quantization/mxfp4_quant_rows.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/mxfp4_quant_rows.py#L14-L38) | .py | doc: MXFP4 activation quant (per-32 E8M0, "even" scaling) with the row count as a runtime argument. defines: _mxfp4_quant_rows, mxfp4_quant_rows |
| [python/sglang/kernels/ops/quantization/mxfp8_amd_gfx95.py :L30-L54](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/mxfp8_amd_gfx95.py#L30-L54) | .py | doc: Native MXFP8 (1x32 block, E8M0 scale) quantization for AMD CDNA4 (gfx950). defines: _mxfp8_e4m3_quantize_torch, _mxfp8_e4m3_quantize_triton, mxfp8_e4m3_quantize, mxfp8_operand, dequant… |
| [python/sglang/kernels/ops/quantization/mxfp8_epilogue.py :L25-L49](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/mxfp8_epilogue.py#L25-L49) | .py | doc: MXFP8 quantization written as an epilogue of the kernel that produces the row. defines: ue8m0_scale, mxfp8_epilogue |
| [python/sglang/kernels/ops/quantization/mxfp8_group_quant.py :L23-L47](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/mxfp8_group_quant.py#L23-L47) | .py | doc: MXFP8 (OCP 1x32 block, E8M0 scale) quantization along the last dim. defines: _jit_mxfp8_group_quant_module, mxfp8_group_quant |
| [python/sglang/kernels/ops/quantization/mxfp8_quant.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/mxfp8_quant.py#L14-L38) | .py | doc: MXFP8 quantization helpers for Inkling attention. defines: MXFP8Tensor, _mxfp8_quant_kernel, to_mxfp8 |
| [python/sglang/kernels/ops/quantization/mxfp8_swizzled_triton.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/mxfp8_swizzled_triton.py#L24-L48) | .py | doc: MXFP8 producers: e4m3 payload plus one E8M0 scale per 32 elements along K, defines: _scale_numel, _mx_e8m0_from_amax, _mx_scale_offsets, _mxfp8_quant_kernel, can_use_mxfp8_swizzled, _a… |
| [python/sglang/kernels/ops/quantization/per_tensor_quant_fp8.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/per_tensor_quant_fp8.py#L15-L39) | .py | defines: per_tensor_quant_fp8_module, per_tensor_quant_fp8, _jit_per_tensor_absmax_fp8_module, per_tensor_absmax_fp8 |
| [python/sglang/kernels/ops/quantization/per_token_group_quant.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/per_token_group_quant.py#L26-L50) | .py | defines: _jit_module, _infer_scale_layout, _per_token_group_quant_custom_op, _allocate_outputs, per_token_group_quant |
| [python/sglang/kernels/ops/quantization/per_token_group_quant_8bit_v2.py :L30-L54](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/per_token_group_quant_8bit_v2.py#L30-L54) | .py | doc: JIT port of ``sgl_per_token_group_quant_8bit_v2``. defines: _jit_module, _per_token_group_quant_8bit_v2_custom_op, per_token_group_quant_8bit_v2 |
| [python/sglang/kernels/ops/quantization/per_token_quant_fp8.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/per_token_quant_fp8.py#L16-L40) | .py | defines: _jit_per_token_quant_fp8_module, per_token_quant_fp8 |
| [python/sglang/kernels/ops/quantization/per_token_quant_fp8_gfx1250.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/per_token_quant_fp8_gfx1250.py#L10-L34) | .py | doc: Per-token FP8 activation quant feeding the gfx1250 FP8 GEMM tile (``gemm.fp8_gfx1250``). defines: _per_token_quant_fp8_kernel, per_token_quant_fp8_gfx1250 |
| [python/sglang/kernels/ops/quantization/rocm_upscale.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/rocm_upscale.py#L10-L34) | .py | defines: upscale_kernel, upscale, upscale_fp4x2_block32_kernel, upscale_mxfp4 |
| [python/sglang/kernels/ops/quantization/w4a16_prefill_gfx1151.py :L33-L57](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/w4a16_prefill_gfx1151.py#L33-L57) | .py | doc: W4A16 GEMM for prefill (M in the hundreds or thousands) on the gfx115x (RDNA3.5) matrix cores. defines: _lane_bf16, _w4a16_prefill_kernel, covered, w4a16_prefill_gemm |
| [python/sglang/kernels/ops/quantization/w4a16_skinny_triton.py :L59-L83](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/w4a16_skinny_triton.py#L59-L83) | .py | doc: Triton W4A16 skinny GEMM for AWQ-packed int4 checkpoints (e.g. Quark AWQ exports) on defines: _gfx115_w4a16_config, pad_rows, _repack_awq_w4_to_skinny_kernel, repack_awq_w4_to_skinny, … |
| [python/sglang/kernels/ops/quantization/w4a16_small_m_gfx1151.py :L35-L59](../../../../OSS/sglang/python/sglang/kernels/ops/quantization/w4a16_small_m_gfx1151.py#L35-L59) | .py | doc: W4A16 GEMM for a few activation rows (``M <= 16``: decode and speculative verify) on defines: _pair, _a_tile, _step, _group, _fence, _one, _quad, _stage … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
