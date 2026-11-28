# Kernel operation wrappers: grammar

**Scope:** python/sglang/kernels/ops/grammar · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/grammar/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/grammar/__init__.py#L1-L25) | .py | doc: Constrained-decoding / grammar kernels (Triton). |
| [python/sglang/kernels/ops/grammar/bitmask_ops.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/grammar/bitmask_ops.py#L14-L38) | .py | defines: apply_token_bitmask_inplace_kernel, apply_token_bitmask_inplace_triton |
| [python/sglang/kernels/ops/grammar/token_filter_ops.py :L27-L51](../../../../OSS/sglang/python/sglang/kernels/ops/grammar/token_filter_ops.py#L27-L51) | .py | doc: Triton kernels for token filter operations. defines: reset_vocab_mask_kernel, set_token_filter_batch_kernel, _compute_grid, _get_cached_token_ids_tensor, set_token_filter_triton |
| [python/sglang/kernels/ops/grammar/trie_mask.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/grammar/trie_mask.py#L24-L48) | .py | doc: Sparse trie child masks over a codebook, for trie-conditioned decoding. defines: _materialize_mask_kernel, _mask_sparse_prefix_logits_kernel, mask_sparse_prefix_logits, materialize_spa… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
