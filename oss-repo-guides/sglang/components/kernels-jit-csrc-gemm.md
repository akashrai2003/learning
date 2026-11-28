# JIT kernels: csrc/gemm

**Scope:** python/sglang/kernels/jit/csrc/gemm · **Tracked files:** 36 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 36 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/gemm/awq_dequantize.cuh :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/awq_dequantize.cuh#L14-L38) | .cuh | Native symbols: lop3, dequantize_s4_to_fp16x2, dequantize_s4_to_bf16x2, __launch_bounds__, awq_dequantize |
| [python/sglang/kernels/jit/csrc/gemm/convrot_int8/convrot_int8_entry.cuh :L95-L119](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/convrot_int8/convrot_int8_entry.cuh#L95-L119) | .cuh | Native symbols: ATenGeluTanh, RotLayout, RotateOperands, GemmOperands, ConvRotDequantEpilogue, ConvRotGemmSm100, Select, ConvRotGemmSm90 |
| [python/sglang/kernels/jit/csrc/gemm/convrot_int8/cutlass_extensions/epilogue/epilogue_per_row_per_col_scale.h :L62-L86](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/convrot_int8/cutlass_extensions/epilogue/epilogue_per_row_per_col_scale.h#L62-L86) | .h | Native symbols: EpilogueVisitorPerRowPerCol, Arguments, Params, SharedStorage, set_k_partition, set_batch_index, begin_epilogue, begin_step |
| [python/sglang/kernels/jit/csrc/gemm/convrot_int8/cutlass_extensions/gemm/gemm_universal_base_compat.h :L74-L98](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/convrot_int8/cutlass_extensions/gemm/gemm_universal_base_compat.h#L74-L98) | .h | Native symbols: GemmUniversalBaseCompat |
| [python/sglang/kernels/jit/csrc/gemm/convrot_int8/cutlass_extensions/gemm/gemm_with_epilogue_visitor.h :L72-L96](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/convrot_int8/cutlass_extensions/gemm/gemm_with_epilogue_visitor.h#L72-L96) | .h | Native symbols: GemmWithEpilogueVisitor, Arguments, Params, run_kernel_, operator |
| [python/sglang/kernels/jit/csrc/gemm/dsv3_fused_a_gemm.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/dsv3_fused_a_gemm.cuh#L36-L60) | .cuh | Native symbols: GmemLoaderA, GmemLoaderB, MmaComputer, DSV3FusedAGemmKernel, hmma_16_8_16_f32acc_bf16ab, __nvvm_get_smem_pointer, ldgsts_128, ldsm_x4 |
| [python/sglang/kernels/jit/csrc/gemm/fp8_blockwise/fp8_blockwise_scaled_mm_entry.cuh :L19-L29](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/fp8_blockwise/fp8_blockwise_scaled_mm_entry.cuh#L19-L29) | .cuh | Native symbols: fp8_blockwise_scaled_mm |
| [python/sglang/kernels/jit/csrc/gemm/fp8_blockwise/fp8_blockwise_scaled_mm_sm120.cuh :L60-L84](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/fp8_blockwise/fp8_blockwise_scaled_mm_sm120.cuh#L60-L84) | .cuh | Native symbols: ClusterShape, launch_sm120_fp8_blockwise_scaled_mm, launch_sm120_fp8_blockwise_scaled_mm_swapab, sm120_fp8_blockwise_dispatch_shape |
| [python/sglang/kernels/jit/csrc/gemm/hopper_bf16_gemv.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/hopper_bf16_gemv.cuh#L25-L49) | .cuh | Native symbols: HopperBf16GemvKernel, dot8_f32, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/gemm/hopper_bf16_tiny_gemv.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/hopper_bf16_tiny_gemv.cuh#L22-L46) | .cuh | Native symbols: HopperBf16TinyGemvKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/gemm/hopper_fp8_block_gemv.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/hopper_fp8_block_gemv.cuh#L21-L45) | .cuh | Native symbols: HopperFp8BlockGemvKernel, mma_m16n8k32_e4m3, side_column, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/gemm/marlin/awq_marlin_repack.cuh :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/awq_marlin_repack.cuh#L15-L39) | .cuh | Native symbols: awq_marlin_repack_kernel, awq_marlin_repack |
| [python/sglang/kernels/jit/csrc/gemm/marlin/dequant.h :L77-L101](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/dequant.h#L77-L101) | .h | Native symbols: lop3, prmt, dequant, id, dequant_fp8_scales |
| [python/sglang/kernels/jit/csrc/gemm/marlin/gptq_marlin.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/gptq_marlin.cuh#L34-L58) | .cuh | Native symbols: MarlinDefault, permute_cols_kernel, get_scales_cache_size, get_kernel_cache_size, is_valid_config, marlin_mm, gptq_marlin_gemm |
| [python/sglang/kernels/jit/csrc/gemm/marlin/gptq_marlin_repack.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/gptq_marlin_repack.cuh#L36-L60) | .cuh | Native symbols: gptq_marlin_repack_kernel, gptq_marlin_repack |
| [python/sglang/kernels/jit/csrc/gemm/marlin/kernel.h :L11-L35](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/kernel.h#L11-L35) | .h | Native symbols: Marlin |
| [python/sglang/kernels/jit/csrc/gemm/marlin/marlin.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/marlin.cuh#L36-L60) | .cuh | Native symbols: Vec, cp_async4_pred, cp_async4, cp_async_fence, cp_async_wait |
| [python/sglang/kernels/jit/csrc/gemm/marlin/marlin_dtypes.cuh :L12-L36](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/marlin_dtypes.cuh#L12-L36) | .cuh | Native symbols: ScalarType |
| [python/sglang/kernels/jit/csrc/gemm/marlin/marlin_template.h :L56-L80](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin/marlin_template.h#L56-L80) | .h | Native symbols: Marlin, mma, mma_trans, ldsm, scale, scale_and_sub, sub_zp, scale4 |
| [python/sglang/kernels/jit/csrc/gemm/marlin_moe/kernel.h :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin_moe/kernel.h#L13-L37) | .h | Native symbols: Marlin |
| [python/sglang/kernels/jit/csrc/gemm/marlin_moe/marlin_moe_gemv.cuh :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin_moe/marlin_moe_gemv.cuh#L28-L52) | .cuh | Native symbols: Layout, pdl_wait, pdl_launch, bf16x2_mul, mma, e2m1_pair, e4m3_pair, nvfp4_scale |
| [python/sglang/kernels/jit/csrc/gemm/marlin_moe/marlin_template.h :L63-L87](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin_moe/marlin_template.h#L63-L87) | .h | Native symbols: Marlin, zero_inactive_output_rows, mma, mma_trans, ldsm, scale, scale_and_sub, sub_zp |
| [python/sglang/kernels/jit/csrc/gemm/marlin_moe/moe_wna16_marlin.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/marlin_moe/moe_wna16_marlin.cuh#L34-L58) | .cuh | Native symbols: MarlinDefault, permute_cols_kernel, get_scales_cache_size, get_kernel_cache_size, is_valid_config, marlin_mm, moe_wna16_marlin_gemm |
| [python/sglang/kernels/jit/csrc/gemm/mxfp4_dequant.cuh :L42-L66](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/mxfp4_dequant.cuh#L42-L66) | .cuh | Native symbols: mxfp4_dequant_kernel, mxfp4_dequant |
| [python/sglang/kernels/jit/csrc/gemm/mxfp8_group_quant.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/mxfp8_group_quant.cuh#L21-L45) | .cuh | Native symbols: mxfp8_group_quant_kernel, mxfp8_group_quant |
| [python/sglang/kernels/jit/csrc/gemm/per_tensor_quant_fp8.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/per_tensor_quant_fp8.cuh#L21-L45) | .cuh | Native symbols: per_tensor_absmax_kernel, per_tensor_quant_fp8_kernel, per_tensor_quant_fp8_impl, per_tensor_quant_fp8, per_tensor_absmax_fp8 |
| [python/sglang/kernels/jit/csrc/gemm/per_token_group_quant.cuh :L37-L61](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/per_token_group_quant.cuh#L37-L61) | .cuh | Native symbols: WeightTrait, ScaleStoreArgs, Vec32B, TensorArgs, QuantKernelParams, MaskedQuantKernelParams, SortedQuantKernelParams, QuantTrait |
| [python/sglang/kernels/jit/csrc/gemm/per_token_group_quant_8bit_v2.cuh :L44-L68](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/per_token_group_quant_8bit_v2.cuh#L44-L68) | .cuh | Native symbols: DtypeInfo, NaiveScheduler, MaskedLayoutScheduler, TypeTag, PerTokenGroupQuant8bitV2Kernel, per_token_group_quant_8bit_v2_kernel |
| [python/sglang/kernels/jit/csrc/gemm/per_token_quant_fp8.cuh :L20-L44](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/per_token_quant_fp8.cuh#L20-L44) | .cuh | Native symbols: per_token_quant_fp8_warp_kernel, per_token_quant_fp8_cta_kernel, launch_per_token_quant_fp8, per_token_quant_fp8 |
| [python/sglang/kernels/jit/csrc/gemm/router_gate_matvec.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/router_gate_matvec.cuh#L21-L45) | .cuh | Native symbols: GateVec, RouterGateMatvecKernel, load, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/gemm/sm120_fp8_gemv.cuh :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/sm120_fp8_gemv.cuh#L27-L51) | .cuh | Native symbols: Sm120Fp8GemvKernel, dot16_fp8_f32, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/gemm/sm120_nvfp4_moe_mtp_mma.cuh :L48-L72](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/sm120_nvfp4_moe_mtp_mma.cuh#L48-L72) | .cuh | Native symbols: Sm120Nvfp4MoeMtpMma, rcp, fp4x2, quantize16, sf_index, mma, prefetch, load_a |
| [python/sglang/kernels/jit/csrc/gemm/sm120_nvfp4_weight_transpose.cuh :L9-L33](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/sm120_nvfp4_weight_transpose.cuh#L9-L33) | .cuh | Native symbols: Nvfp4WeightTranspose, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/gemm/tiny_gemm/common.cuh :L17-L41](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/tiny_gemm/common.cuh#L17-L41) | .cuh | Native symbols: TinyGEMMParams |
| [python/sglang/kernels/jit/csrc/gemm/tiny_gemm/mma.cuh :L81-L105](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/tiny_gemm/mma.cuh#L81-L105) | .cuh | Native symbols: MMATrait, TinyMMAKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/gemm/tiny_gemm/simt.cuh :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/gemm/tiny_gemm/simt.cuh#L28-L52) | .cuh | Native symbols: SIMTTrait, TinySIMTKernel, __launch_bounds__ |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
