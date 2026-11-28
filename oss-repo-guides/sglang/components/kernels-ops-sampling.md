# Kernel operation wrappers: sampling

**Scope:** python/sglang/kernels/ops/sampling · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/sampling/__init__.py :L36-L60](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/__init__.py#L36-L60) | .py | doc: Sampling kernels. defines: cake_softmax, _use_jit_softmax, softmax, can_softmax_sample, softmax_sample, argmax |
| [python/sglang/kernels/ops/sampling/argmax_jit.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/argmax_jit.py#L20-L44) | .py | defines: _jit_argmax_module, can_argmax, argmax |
| [python/sglang/kernels/ops/sampling/beam_selection.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/beam_selection.py#L22-L46) | .py | doc: Request-owned snapshots of graph-replayed beam selections. defines: _snapshot_selection_kernel, snapshot_selection |
| [python/sglang/kernels/ops/sampling/denoiser_statistics.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/denoiser_statistics.py#L15-L39) | .py | doc: Chunked FP32 statistics for large-vocabulary block denoising. defines: _denoiser_partial_statistics, _denoiser_merge_statistics, _denoiser_write_probabilities, denoiser_statistics |
| [python/sglang/kernels/ops/sampling/murmur_hash.py :L7-L31](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/murmur_hash.py#L7-L31) | .py | defines: rotl32, fmix32, murmur3_mix, murmur_hash32_kernel, murmur_hash32 |
| [python/sglang/kernels/ops/sampling/penalty_counts.py :L14-L37](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/penalty_counts.py#L14-L37) | .py | defines: _jit_penalty_counts_module, accumulate_penalty_counts |
| [python/sglang/kernels/ops/sampling/renorm.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/renorm.py#L1-L25) | .py | doc: Top-k / top-p probability renormalization, resolved once per platform. |
| [python/sglang/kernels/ops/sampling/renorm_triton.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/renorm_triton.py#L15-L39) | .py | doc: ROCm-compatible top-k / top-p probability renormalization fallbacks. defines: _mask_and_partial_sum_kernel, _normalize_kernel, _prepare_probs, _renorm_from_pivots, top_p_renorm_probs_t… |
| [python/sglang/kernels/ops/sampling/softcap_row_argmax.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/softcap_row_argmax.py#L12-L36) | .py | doc: Greedy token selection over (optionally softcapped) logits of a vocab shard. defines: _softcap_row_argmax_kernel, _softcap_row_argmax_partial_kernel, _softcap_row_argmax_final_kernel, … |
| [python/sglang/kernels/ops/sampling/softmax_jit.py :L47-L71](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/softmax_jit.py#L47-L71) | .py | defines: _Config, _jit_softmax_module, _jit_softmax_sample_module, _vec_size, can_softmax, _cluster_capacity, can_softmax_sample, _candidates … |
| [python/sglang/kernels/ops/sampling/softmax_triton.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/softmax_triton.py#L14-L38) | .py | doc: Split-row temperature softmax for low-row-count sampling workloads. defines: _partial_max_sumexp_kernel, _combine_kernel, _normalize_kernel, _split_geometry, temperature_softmax |
| [python/sglang/kernels/ops/sampling/synthid.py :L1-L21](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/synthid.py#L1-L21) | .py | doc: SynthID hash constants and kernel limits, importable without Triton. |
| [python/sglang/kernels/ops/sampling/synthid_triton.py :L34-L58](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/synthid_triton.py#L34-L58) | .py | defines: _accumulate_hash, _g_value, _eligible, _in_history, _projected_context_hash, _synthid_tournament_kernel, _synthid_wide_tournament_kernel, _synthid_sample_kernel … |
| [python/sglang/kernels/ops/sampling/textseal_selector.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/textseal_selector.py#L20-L44) | .py | defines: watermark_selector_num_splits, can_use_finite_topk_watermark, _log_uniform_from_hash, _canonicalize_topk_kernel, _select_topk_watermark_token, _force_selected_token, _watermark_for… |
| [python/sglang/kernels/ops/sampling/topk.py :L17-L36](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/topk.py#L17-L36) | .py | doc: Row-wise top-k of a score matrix, resolved once per platform. defines: radix_topk |
| [python/sglang/kernels/ops/sampling/verify_penalties.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/sampling/verify_penalties.py#L16-L40) | .py | defines: _jit_verify_penalties_module, apply_verify_penalties |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
