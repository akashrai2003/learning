# AOT kernels: csrc/moe

**Scope:** python/sglang/kernels/aot/csrc/moe · **Tracked files:** 15 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 15 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/scaled_mm_entry.cu :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/scaled_mm_entry.cu#L12-L36) | .cu | Native symbols: cutlass_w4a8_moe_mm_sm90, get_cutlass_w4a8_moe_mm_data_caller, cutlass_w4a8_moe_mm, get_cutlass_w4a8_moe_mm_data |
| [python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_get_group_starts.cuh :L11-L35](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_get_group_starts.cuh#L11-L35) | .cuh | Native symbols: int4_fp8_get_group_gemm_starts, int4_fp8_get_group_gemm_starts_3d, run_int4_fp8_get_group_gemm_starts |
| [python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_grouped_mm_c3x.cu :L15-L39](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_grouped_mm_c3x.cu#L15-L39) | .cu | Native symbols: class, SM90W4A8Config, try_dispatch_w4a8_moe_mm_h200, dispatch_w4a8_moe_mm_sm90, cutlass_w4a8_moe_mm_sm90 |
| [python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_grouped_mm_c3x.cuh :L74-L98](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_grouped_mm_c3x.cuh#L74-L98) | .cuh | Native symbols: cutlass_3x_w4a8_group_gemm, cutlass_w4a8_group_gemm_caller |
| [python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_moe_data.cu :L9-L33](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/cutlass_moe/w4a8/w4a8_moe_data.cu#L9-L33) | .cu | Native symbols: compute_problem_sizes_w4a8, cumsum_block_scan, compute_expert_offsets_w4a8_kernel, compute_expert_offsets_w4a8, get_cutlass_w4a8_moe_mm_data_caller |
| [python/sglang/kernels/aot/csrc/moe/cutlass_moe_helper.cu :L17-L41](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/cutlass_moe_helper.cu#L17-L41) | .cu | Native symbols: get_group_gemm_starts, run_get_group_gemm_starts |
| [python/sglang/kernels/aot/csrc/moe/fp8_blockwise_moe_kernel.cu :L35-L59](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/fp8_blockwise_moe_kernel.cu#L35-L59) | .cu | Native symbols: MmaConfig1, MmaConfig2, MmaConfig3, MmaConfigSmallM, MmaConfigH20LargeK, MmaConfigHx00AndH20SmallK, launch_sm90_fp8_blockwise_scaled_group_mm, launch_sm100_fp8_blockwise_sca… |
| [python/sglang/kernels/aot/csrc/moe/fused_qknorm_rope_kernel.cu :L44-L68](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/fused_qknorm_rope_kernel.cu#L44-L68) | .cu | Native symbols: packed_as, compute_freq_yarn, fusedQKNormRopeKernel, launchFusedQKNormRope, fused_qk_norm_rope |
| [python/sglang/kernels/aot/csrc/moe/gguf_moe_weights.cuh :L6-L30](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/gguf_moe_weights.cuh#L6-L30) | .cuh | Native symbols: apply_gguf_moe_weights_kernel |
| [python/sglang/kernels/aot/csrc/moe/moe_align_kernel.cu :L28-L52](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/moe_align_kernel.cu#L28-L52) | .cu | Native symbols: count_and_sort_expert_tokens_kernel, count_and_sort_expert_tokens_lds_kernel, warp_exclusive_scan, moe_align_block_size_kernel, moe_align_block_size_small_batch_expert_kerne… |
| [python/sglang/kernels/aot/csrc/moe/moe_sum.cu :L21-L45](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/moe_sum.cu#L21-L45) | .cu | Native symbols: moe_sum_kernel, moe_sum, apply_gguf_moe_weights |
| [python/sglang/kernels/aot/csrc/moe/moe_sum_reduce.cu :L19-L43](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/moe_sum_reduce.cu#L19-L43) | .cu | Native symbols: to_acc, from_acc, ldg_cg, moe_sum_reduce_warp_per_token_vec_kernel, moe_sum_reduce_kernel_warp_token_topk, moe_sum_reduce_kernel, moe_sum_reduce_kernel_general, moe_sum_redu… |
| [python/sglang/kernels/aot/csrc/moe/moe_topk_sigmoid_kernels.cu :L51-L75](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/moe_topk_sigmoid_kernels.cu#L51-L75) | .cu | Native symbols: alignas, TopkConstants, convert_to_float, topkGatingSigmoidLauncherHelper, topkGatingSigmoidKernelLauncher, topk_sigmoid |
| [python/sglang/kernels/aot/csrc/moe/moe_topk_softmax_kernels.cu :L55-L79](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/moe_topk_softmax_kernels.cu#L55-L79) | .cu | Native symbols: alignas, TopKPair, TopKPairArgMax, TopkConstants, convert_to_float, operator, threadData, topkGatingSoftmaxLauncherHelper |
| [python/sglang/kernels/aot/csrc/moe/prepare_moe_input.cu :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/moe/prepare_moe_input.cu#L12-L36) | .cu | Native symbols: compute_problem_sizes, compute_expert_offsets, compute_expert_blockscale_offsets, compute_arg_sorts, shuffleRowsKernel, apply_shuffle_mul_sum_kernel, get_moe_prepare_input_c… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
