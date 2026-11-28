# SRT layers: attention / minimax sparse ops

**Scope:** python/sglang/srt/layers/attention/minimax_sparse_ops · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/minimax_sparse_ops/indexer_cp.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse_ops/indexer_cp.py#L21-L45) | .py | doc: Opt-in, decode-only context partitioning of MiniMax's replicated index K. defines: unsupported_reason, draft_is_chain_layout, make_indexer_cp, MiniMaxIndexerCP |
| [python/sglang/srt/layers/attention/minimax_sparse_ops/minimax_sparse.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse_ops/minimax_sparse.py#L36-L60) | .py | defines: _num_kv_heads, _warn_msa_fallback, _warn_gluon_fallback, minimax_sparse_prefill, minimax_sparse_decode |
| [python/sglang/srt/layers/attention/minimax_sparse_ops/msa.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse_ops/msa.py#L25-L49) | .py | defines: MSAUnavailableError, _check_msa_dtypes, _load_fmha_sm100, _run_fmha_sm100_plan, msa_available, _build_page_table, msa_sparse_prefill_main, build_msa_decode_meta … |
| [python/sglang/srt/layers/attention/minimax_sparse_ops/msa_plan.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/layers/attention/minimax_sparse_ops/msa_plan.py#L35-L59) | .py | doc: Runtime plans adapting the external inference.msa_v1 wrappers. defines: _find_msa_package_conflicts, _describe_import_failure, msa_v1_qmul4_decode_capability, _require_available, build… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
