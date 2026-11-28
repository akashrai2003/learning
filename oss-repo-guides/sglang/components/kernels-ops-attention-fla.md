# Kernel operation wrappers: attention/fla

**Scope:** python/sglang/kernels/ops/attention/fla · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/fla/chunk.py :L36-L60](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/chunk.py#L36-L60) | .py | defines: chunk_gated_delta_rule_fwd, _has_packed_slots, ChunkGatedDeltaRuleFunction, chunk_gated_delta_rule |
| [python/sglang/kernels/ops/attention/fla/chunk_delta_h.py :L53-L77](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/chunk_delta_h.py#L53-L77) | .py | defines: chunk_gated_delta_rule_fwd_kernel_h_blockdim64, chunk_gated_delta_rule_fwd_h |
| [python/sglang/kernels/ops/attention/fla/chunk_fwd.py :L41-L65](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/chunk_fwd.py#L41-L65) | .py | defines: chunk_gated_delta_rule_fwd_kkt_solve_kernel, chunk_gated_delta_rule_fwd_intra |
| [python/sglang/kernels/ops/attention/fla/chunk_intra.py :L47-L71](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/chunk_intra.py#L47-L71) | .py | defines: chunk_kda_fwd_kernel_inter_solve_fused, chunk_kda_fwd_kernel_intra_sub_chunk, chunk_kda_fwd_intra |
| [python/sglang/kernels/ops/attention/fla/chunk_intra_token_parallel.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/chunk_intra_token_parallel.py#L28-L52) | .py | defines: chunk_kda_fwd_kernel_intra_token_parallel, chunk_kda_fwd_intra_token_parallel |
| [python/sglang/kernels/ops/attention/fla/chunk_o.py :L32-L56](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/chunk_o.py#L32-L56) | .py | defines: chunk_fwd_kernel_o, chunk_fwd_kernel_o_grouped_three_head, _use_grouped_three_head, chunk_fwd_o |
| [python/sglang/kernels/ops/attention/fla/cumsum.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/cumsum.py#L22-L46) | .py | defines: chunk_local_cumsum_scalar_kernel, chunk_local_cumsum_vector_kernel, chunk_local_cumsum_scalar, chunk_local_cumsum_vector, chunk_local_cumsum |
| [python/sglang/kernels/ops/attention/fla/fused_norm_gate.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/fused_norm_gate.py#L28-L52) | .py | defines: layer_norm_gated_fwd_kernel, layer_norm_gated_fwd_kernel1, layer_norm_gated_fwd, LayerNormGatedFunction, rms_norm_gated, FusedRMSNormGated |
| [python/sglang/kernels/ops/attention/fla/fused_recurrent.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/fused_recurrent.py#L17-L41) | .py | defines: fused_recurrent_gated_delta_rule_fwd_kernel, fused_recurrent_gated_delta_rule_fwd, fused_recurrent_gated_delta_rule_packed_decode_kernel, fused_recurrent_gated_delta_rule_packed_de… |
| [python/sglang/kernels/ops/attention/fla/index.py :L12-L35](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/index.py#L12-L35) | .py | defines: prepare_lens, prepare_chunk_indices, prepare_chunk_offsets |
| [python/sglang/kernels/ops/attention/fla/kda.py :L48-L72](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/kda.py#L48-L72) | .py | defines: cdiv, next_power_of_2, fused_recurrent_kda_fwd, fused_recurrent_kda, rms_norm_gated, chunk_kda_scaled_dot_kkt_fwd_kernel_intra_sub_inter, chunk_kda_scaled_dot_kkt_fwd_kernel_intra_… |
| [python/sglang/kernels/ops/attention/fla/l2norm.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/l2norm.py#L24-L48) | .py | defines: l2norm_fwd_kernel1, l2norm_fwd_kernel, l2norm_fwd, gdn_prefill_qkv_prepare_kernel, gdn_prefill_qkv_prepare_fwd, L2NormFunction, l2norm, L2Norm |
| [python/sglang/kernels/ops/attention/fla/layernorm_gated.py :L46-L70](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/layernorm_gated.py#L46-L70) | .py | defines: _apply_gate, _reshape_native_input_for_gate, rms_norm_ref, _layer_norm_fwd_1pass_kernel, _get_sm_count, calc_rows_per_block, _layer_norm_fwd, rms_norm_gated … |
| [python/sglang/kernels/ops/attention/fla/op.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/op.py#L26-L50) | .py | defines: safe_exp |
| [python/sglang/kernels/ops/attention/fla/utils.py :L37-L61](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/utils.py#L37-L61) | .py | defines: check_environments, get_abs_err, get_err_ratio, assert_close, tensor_cache, input_guard, require_version, checkpoint … |
| [python/sglang/kernels/ops/attention/fla/wy_fast.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fla/wy_fast.py#L24-L48) | .py | defines: recompute_w_u_fwd_kernel, recompute_w_u_fwd |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
