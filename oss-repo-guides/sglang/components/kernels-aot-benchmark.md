# AOT kernels: benchmark

**Scope:** python/sglang/kernels/aot/benchmark · **Tracked files:** 19 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/benchmark/bench_activation.py :L39-L63](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_activation.py#L39-L63) | .py | defines: str2int_list, calculate_diff, make_configs, benchmark |
| [python/sglang/kernels/aot/benchmark/bench_amd_deterministic_allreduce.py :L50-L74](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_amd_deterministic_allreduce.py#L50-L74) | .py | doc: Benchmark latency comparison between different all-reduce implementations. defines: get_open_port, init_custom_ar_if_available, reduce_scatter_then_all_gather, worker, main |
| [python/sglang/kernels/aot/benchmark/bench_dsv4_topk_transform.py :L39-L63](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_dsv4_topk_transform.py#L39-L63) | .py | doc: Benchmark for the DeepSeek-V4 indexer top-k transform, with and without sorted output. defines: benchmark_topk_transform |
| [python/sglang/kernels/aot/benchmark/bench_es_fp8_blockwise_grouped_gemm.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_es_fp8_blockwise_grouped_gemm.py#L16-L40) | .py | defines: ceil_div, per_token_cast_to_fp8, per_block_cast_to_fp8, create_unbalanced_expert_token_distribution, bench_es, bench_sgl, ShapeArg, benchmark_one_shape … |
| [python/sglang/kernels/aot/benchmark/bench_fp4_gemm.py :L93-L117](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_fp4_gemm.py#L93-L117) | .py | defines: get_weight_shapes, _run_mm_fp4, benchmark |
| [python/sglang/kernels/aot/benchmark/bench_fp8_blockwise_group_gemm.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_fp8_blockwise_group_gemm.py#L14-L38) | .py | defines: get_m_alignment_for_contiguous_layout, ceil_div, per_token_cast_to_fp8, per_block_cast_to_fp8, construct_contiguous_grouped, bench_deepgemm, bench_cutlass, ShapeArg … |
| [python/sglang/kernels/aot/benchmark/bench_fp8_gemm.py :L87-L111](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_fp8_gemm.py#L87-L111) | .py | defines: sglang_scaled_fp8_quant, benchmark, prepare_shapes |
| [python/sglang/kernels/aot/benchmark/bench_fp8_gemm_swap_ab.py :L58-L82](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_fp8_gemm_swap_ab.py#L58-L82) | .py | doc: Targeted benchmark for the SM90 FP8 swap-AB dispatch path. defines: sglang_scaled_fp8_quant, benchmark |
| [python/sglang/kernels/aot/benchmark/bench_int8_gemm.py :L23-L47](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_int8_gemm.py#L23-L47) | .py | defines: to_int8, benchmark, prepare_shapes |
| [python/sglang/kernels/aot/benchmark/bench_moe_align_block_size.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_moe_align_block_size.py#L24-L48) | .py | defines: ceil_div, moe_align_block_size_stage1, moe_align_block_size_stage2, moe_align_block_size_stage3, moe_align_block_size_stage4, moe_align_block_size_triton, calculate_diff, get_topk_… |
| [python/sglang/kernels/aot/benchmark/bench_moe_topk_sigmoid.py :L29-L53](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_moe_topk_sigmoid.py#L29-L53) | .py | defines: torch_topk_sigmoid_native, sglang_topk_sigmoid, musa_topk_sigmoid_fn, get_topk_sigmoid_input, calculate_diff, benchmark |
| [python/sglang/kernels/aot/benchmark/bench_moe_topk_softmax.py :L38-L62](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_moe_topk_softmax.py#L38-L62) | .py | defines: vllm_topk_softmax, sglang_topk_softmax, musa_topk_softmax_fn, calculate_diff, benchmark |
| [python/sglang/kernels/aot/benchmark/bench_mrope.py :L31-L55](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_mrope.py#L31-L55) | .py | defines: get_model_config, generate_test_data, calculate_stats, benchmark_mrope |
| [python/sglang/kernels/aot/benchmark/bench_per_tensor_quant_fp8.py :L31-L55](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_per_tensor_quant_fp8.py#L31-L55) | .py | defines: vllm_scaled_fp8_quant, sglang_scaled_fp8_quant, calculate_diff, benchmark |
| [python/sglang/kernels/aot/benchmark/bench_per_token_group_quant_8bit.py :L201-L225](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_per_token_group_quant_8bit.py#L201-L225) | .py | defines: benchmark |
| [python/sglang/kernels/aot/benchmark/bench_rmsnorm.py :L38-L62](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_rmsnorm.py#L38-L62) | .py | defines: str2int_list, HuggingFaceRMSNorm, rmsnorm_naive, rmsnorm_flashinfer, rmsnorm_vllm, rmsnorm_sglang, calculate_diff, make_configs … |
| [python/sglang/kernels/aot/benchmark/bench_rotary_embedding.py :L50-L74](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_rotary_embedding.py#L50-L74) | .py | defines: benchmark |
| [python/sglang/kernels/aot/benchmark/bench_sum_scale.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_sum_scale.py#L13-L37) | .py | defines: _moe_sum_reduce_kernel, moe_sum_reduce_triton, compute_sum_scaled_baseline, compute_sum_scaled_compiled, get_benchmark, verify_correctness |
| [python/sglang/kernels/aot/benchmark/bench_top_k_top_p_sampling.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/benchmark/bench_top_k_top_p_sampling.py#L13-L37) | .py | defines: torch_top_k_top_p_joint_sampling_from_probs, calculate_diff, benchmark_sampling |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
