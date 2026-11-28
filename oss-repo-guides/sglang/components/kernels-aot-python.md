# AOT kernels: python

**Scope:** python/sglang/kernels/aot/python · **Tracked files:** 31 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 31 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/python/sgl_kernel/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/aot/python/sgl_kernel/allreduce.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/allreduce.py#L1-L25) | .py | Python definitions: init_custom_ar, all_reduce_reg, all_reduce_unreg, deterministic_all_reduce_reg, deterministic_all_reduce_unreg, dispose, meta_size, register_buffer |
| [python/sglang/kernels/aot/python/sgl_kernel/attention.py :L6-L26](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/attention.py#L6-L26) | .py | defines: merge_state_v2 |
| [python/sglang/kernels/aot/python/sgl_kernel/cutlass_moe.py :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/cutlass_moe.py#L4-L28) | .py | defines: get_cutlass_w4a8_moe_mm_data, cutlass_w4a8_moe_mm |
| [python/sglang/kernels/aot/python/sgl_kernel/debug_utils.py :L7-L31](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/debug_utils.py#L7-L31) | .py | defines: _wrap_debug_kernel, maybe_wrap_debug_kernel, maybe_wrap_debug_kernel, maybe_wrap_debug_kernel, maybe_wrap_debug_kernel |
| [python/sglang/kernels/aot/python/sgl_kernel/elementwise.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/elementwise.py#L16-L40) | .py | defines: _rmsnorm_internal, _fused_add_rmsnorm_internal, _gemma_rmsnorm_internal, _gemma_fused_add_rmsnorm_internal, rmsnorm, fused_add_rmsnorm, gemma_rmsnorm, gemma_fused_add_rmsnorm … |
| [python/sglang/kernels/aot/python/sgl_kernel/expert_specialization.py :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/expert_specialization.py#L4-L28) | .py | defines: es_fp8_blockwise_scaled_grouped_mm, es_sm100_mxfp8_blockscaled_grouped_mm, es_sm100_mxfp8_blockscaled_grouped_quant |
| [python/sglang/kernels/aot/python/sgl_kernel/gemm.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/gemm.py#L6-L30) | .py | defines: int8_scaled_mm, fp8_scaled_mm, sgl_per_token_group_quant_8bit, sgl_per_token_quant_fp8, shuffle_rows |
| [python/sglang/kernels/aot/python/sgl_kernel/grammar.py :L6-L15](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/grammar.py#L6-L15) | .py | defines: apply_token_bitmask_inplace_cuda |
| [python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/__init__.py :L1-L7](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/__init__.py#L1-L7) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/_loader.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/_loader.py#L21-L45) | .py | doc: Robust loader for the standalone ``infllm_ops`` pybind extension. defines: _candidate_dirs, _find_so, load_infllm_ops |
| [python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/attention.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/attention.py#L11-L35) | .py | doc: InfLLM-V2 sparse FlashAttention public API. defines: maybe_contiguous, infllmv2_attn_stage1 |
| [python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/max_pooling.py :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/infllm_v2/max_pooling.py#L4-L28) | .py | defines: max_pooling_1d_varlen |
| [python/sglang/kernels/aot/python/sgl_kernel/kvcacheio.py :L7-L31](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/kvcacheio.py#L7-L31) | .py | defines: is_hip, get_device_accessible_ptr, _default_mla_block_quota, transfer_kv_per_layer, transfer_kv_per_layer_pf_lf, transfer_kv_per_layer_ph_lf, transfer_kv_all_layer, transfer_kv_all… |
| [python/sglang/kernels/aot/python/sgl_kernel/load_utils.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/load_utils.py#L15-L39) | .py | defines: _get_compute_capability, _filter_compiled_extensions, _load_architecture_specific_ops, _find_cuda_home, _preload_cuda_library |
| [python/sglang/kernels/aot/python/sgl_kernel/mamba.py :L7-L31](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/mamba.py#L7-L31) | .py | defines: causal_conv1d_fwd, causal_conv1d_update, causal_conv1d_fn_cpu, causal_conv1d_update_cpu, chunk_gated_delta_rule_cpu |
| [python/sglang/kernels/aot/python/sgl_kernel/memory.py :L4-L9](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/memory.py#L4-L9) | .py | defines: weak_ref_tensor |
| [python/sglang/kernels/aot/python/sgl_kernel/metal.py :L34-L58](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/metal.py#L34-L58) | .py | doc: Python entry points for the sgl_kernel Metal extension. defines: rope_pool_fused |
| [python/sglang/kernels/aot/python/sgl_kernel/moe.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/moe.py#L6-L30) | .py | defines: moe_align_block_size, topk_softmax, topk_sigmoid, moe_sum_reduce, apply_gguf_moe_weights, moe_sum, fp8_blockwise_scaled_grouped_mm, prepare_moe_input … |
| [python/sglang/kernels/aot/python/sgl_kernel/musa.py :L7-L31](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/musa.py#L7-L31) | .py | defines: musa_batched_rotary_embedding_contiguous, musa_rotary_embedding_contiguous, musa_fused_moe_gemv, musa_fused_gemv, musa_fused_mul_add, _top_k_renorm_probs_internal, top_k_renorm_pro… |
| [python/sglang/kernels/aot/python/sgl_kernel/quantization/__init__.py :L1-L8](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/quantization/__init__.py#L1-L8) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/aot/python/sgl_kernel/quantization/gguf.py :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/quantization/gguf.py#L4-L28) | .py | defines: ggml_dequantize, ggml_mul_mat_vec_a8, ggml_mul_mat_a8, ggml_moe_a8, ggml_moe_a8_vec, ggml_moe_get_block_size |
| [python/sglang/kernels/aot/python/sgl_kernel/sampling.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/sampling.py#L14-L38) | .py | defines: _top_k_renorm_probs_internal, top_k_renorm_probs, _top_p_renorm_probs_internal, top_p_renorm_probs |
| [python/sglang/kernels/aot/python/sgl_kernel/scalar_type.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/scalar_type.py#L14-L38) | .py | defines: NanRepr, ScalarType, scalar_types |
| [python/sglang/kernels/aot/python/sgl_kernel/speculative.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/speculative.py#L6-L30) | .py | defines: tree_speculative_sampling_target_only, verify_tree_greedy, build_tree_kernel_efficient, reconstruct_indices_from_tree_mask, segment_packbits, verify_tree_greedy_cpu, build_tree_ker… |
| [python/sglang/kernels/aot/python/sgl_kernel/test_utils.py :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/test_utils.py#L4-L28) | .py | defines: create_per_token_group_quant_test_data, _compute_balanced_split, _compute_imbalanced_split, assert_all_close_or_tiny_diff |
| [python/sglang/kernels/aot/python/sgl_kernel/testing/__init__.py](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/testing/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/aot/python/sgl_kernel/testing/rotary_embedding.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/testing/rotary_embedding.py#L15-L39) | .py | defines: FusedSetKVBufferArg, _apply_rotary_emb, RotaryEmbedding, FlashInferRotaryEmbedding, SglKernelRotaryEmbedding, MHATokenToKVPool, create_inputs |
| [python/sglang/kernels/aot/python/sgl_kernel/top_k.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/top_k.py#L6-L30) | .py | defines: fast_topk, fast_topk_v2, fast_topk_transform_fused, deepseek_v4_topk_transform_512, fast_topk_transform_ragged_fused |
| [python/sglang/kernels/aot/python/sgl_kernel/utils.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/utils.py#L21-L45) | .py | defines: _to_tensor_scalar_tuple, cache_once, is_arch_support_pdl |
| [python/sglang/kernels/aot/python/sgl_kernel/version.py :L1-L1](../../../../OSS/sglang/python/sglang/kernels/aot/python/sgl_kernel/version.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
