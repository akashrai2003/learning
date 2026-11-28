# AOT kernels: tests

**Scope:** python/sglang/kernels/aot/tests · **Tracked files:** 27 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 27 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/tests/conftest.py :L14-L19](../../../../OSS/sglang/python/sglang/kernels/aot/tests/conftest.py#L14-L19) | .py | defines: reset_torch_defaults |
| [python/sglang/kernels/aot/tests/test_activation.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_activation.py#L13-L37) | .py | defines: test_fused_silu_mul, test_fused_gelu_tanh_mul, test_fused_gelu_mul |
| [python/sglang/kernels/aot/tests/test_apply_token_bitmask_inplace.py :L8-L25](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_apply_token_bitmask_inplace.py#L8-L25) | .py | defines: test_apply_token_bitmask_inplace_kernel |
| [python/sglang/kernels/aot/tests/test_copy.py :L10-L18](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_copy.py#L10-L18) | .py | defines: test_copy_to_gpu_no_ce |
| [python/sglang/kernels/aot/tests/test_custom_allreduce.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_custom_allreduce.py#L16-L40) | .py | defines: _run_correctness_worker, get_open_port, multi_process_parallel, TestCustomAllReduce |
| [python/sglang/kernels/aot/tests/test_cutlass_w4a8_moe_mm.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_cutlass_w4a8_moe_mm.py#L13-L37) | .py | defines: pack_int4_values_to_int8, pack_interleave, test_int4_fp8_grouped_gemm_single_expert, _per_tensor_quant_fp8, test_int4_fp8_grouped_gemm_multi_experts, ref_grouped_gemm |
| [python/sglang/kernels/aot/tests/test_dsv4_norm_rope.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_dsv4_norm_rope.py#L9-L33) | .py | doc: Tests for the DeepSeek-V4 fused indexer Q RoPE + Hadamard + FP8 quant kernel. defines: test_fused_q_indexer_rope_hadamard_quant_runs |
| [python/sglang/kernels/aot/tests/test_es_fp8_blockwise_moe.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_es_fp8_blockwise_moe.py#L10-L34) | .py | defines: cdiv, scale_shape, to_fp8, calc_diff, ceil_div, per_token_cast_to_fp8, per_block_cast_to_fp8, baseline_scaled_mm … |
| [python/sglang/kernels/aot/tests/test_es_mxfp8_blockscaled_moe.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_es_mxfp8_blockscaled_moe.py#L17-L41) | .py | defines: align, calc_diff, is_sm100_supported, test_es_sm100_mxfp8_blockscaled_grouped_mm |
| [python/sglang/kernels/aot/tests/test_fp8_blockwise_moe.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_fp8_blockwise_moe.py#L10-L34) | .py | defines: cdiv, scale_shape, to_fp8, calc_diff, ceil_div, per_token_cast_to_fp8, per_block_cast_to_fp8, baseline_scaled_mm … |
| [python/sglang/kernels/aot/tests/test_fp8_gemm.py :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_fp8_gemm.py#L8-L32) | .py | defines: _cuda_version_at_least, _native_scalar_a_supported, torch_scaled_mm, _test_accuracy_once, _test_scalar_a_accuracy_once, test_accuracy, test_accuracy_sm90_swap_ab, test_scalar_a_cha… |
| [python/sglang/kernels/aot/tests/test_fused_qk_norm_rope.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_fused_qk_norm_rope.py#L19-L43) | .py | defines: torch_ref_rms_norm_rope, test_fused_qk_norm_rope |
| [python/sglang/kernels/aot/tests/test_gguf.py :L25-L49](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_gguf.py#L25-L49) | .py | defines: get_gguf_sample_tensors, get_gguf_MoE_tensors, test_dequantize, test_mmvq, test_mmq |
| [python/sglang/kernels/aot/tests/test_infllm_v2_attention.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_infllm_v2_attention.py#L20-L44) | .py | doc: Equivalence tests for the migrated InfLLM-V2 FlashAttention API. defines: _assert_close, test_stage1_matches_reference |
| [python/sglang/kernels/aot/tests/test_infllm_v2_max_pooling.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_infllm_v2_max_pooling.py#L6-L30) | .py | defines: _ref_varlen, test_max_pooling_varlen_matches_reference |
| [python/sglang/kernels/aot/tests/test_int8_gemm.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_int8_gemm.py#L9-L33) | .py | defines: to_int8, torch_scaled_mm, _test_accuracy_once, test_accuracy |
| [python/sglang/kernels/aot/tests/test_kvcacheio.py :L27-L51](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_kvcacheio.py#L27-L51) | .py | defines: ref_copy_with_indices, ref_copy_with_indices_pf_direct, ref_copy_with_indices_page_head, ref_copy_embedding_ranges, test_transfer_embedding_ranges_direct, test_transfer_kv, test_tr… |
| [python/sglang/kernels/aot/tests/test_merge_state_v2.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_merge_state_v2.py#L12-L36) | .py | defines: merge_state_torch, generate_markdown_table, test_merge_attn_states |
| [python/sglang/kernels/aot/tests/test_moe_align.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_moe_align.py#L11-L35) | .py | defines: is_hip, test_moe_align_block_size_compare_implementations, test_moe_sum |
| [python/sglang/kernels/aot/tests/test_moe_topk_sigmoid.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_moe_topk_sigmoid.py#L10-L34) | .py | defines: _deterministic_seed, test_topk_sigmoid, test_topk_sigmoid_dtype_regression, test_topk_sigmoid_renormalize, test_topk_sigmoid_renormalize_correction_bias |
| [python/sglang/kernels/aot/tests/test_moe_topk_softmax.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_moe_topk_softmax.py#L9-L33) | .py | defines: compare_topk_values, test_topkfast_softmax, test_topk_softmax, test_topk_softmax_dtype_regression, test_topk_softmax_renormalize |
| [python/sglang/kernels/aot/tests/test_norm.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_norm.py#L13-L37) | .py | defines: llama_rms_norm, gemma_rms_norm, gemma_fused_add_rms_norm, fused_add_rms_norm, assert_close_norm, test_norm, test_fused_add_rmsnorm, test_norm_production_like_shapes … |
| [python/sglang/kernels/aot/tests/test_per_token_group_quant_8bit.py :L52-L76](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_per_token_group_quant_8bit.py#L52-L76) | .py | defines: _supported, test_per_token_group_quant_with_column_major, test_int8_oracle_rejects_magnitude_error |
| [python/sglang/kernels/aot/tests/test_sampling.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_sampling.py#L15-L39) | .py | defines: test_top_k_top_p_sampling_from_probs_logits_top_k_first_alignment, test_top_k_top_p_sampling_from_probs_logits_joint_alignment, test_top_k_top_p_joint_sampling_from_probs, test_top… |
| [python/sglang/kernels/aot/tests/test_topk.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_topk.py#L13-L37) | .py | defines: _ref_torch_impl, _ref_torch_transform_decode_impl, _ref_torch_transform_ragged_impl, _tight_cluster, assert_equal, test_topk_kernel, test_topk_transform_kernel, test_topk_transform… |
| [python/sglang/kernels/aot/tests/test_torch_defaults_reset.py :L7-L18](../../../../OSS/sglang/python/sglang/kernels/aot/tests/test_torch_defaults_reset.py#L7-L18) | .py | defines: test_change_torch_defaults, test_check_torch_defaults |
| [python/sglang/kernels/aot/tests/utils.py :L4-L9](../../../../OSS/sglang/python/sglang/kernels/aot/tests/utils.py#L4-L9) | .py | defines: is_sm10x, is_hopper |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
