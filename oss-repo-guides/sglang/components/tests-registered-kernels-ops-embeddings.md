# Registered tests: kernels/ops/embeddings

**Scope:** test/registered/kernels/ops/embeddings · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/embeddings/test_engram_gather.py :L20-L44](../../../../OSS/sglang/test/registered/kernels/ops/embeddings/test_engram_gather.py#L20-L44) | .py | defines: _packed_table, _reference, _assert_bits_equal, test_engram_gather_decodes_packed_mxfp4_bit_exactly, test_engram_gather_peer_decodes_packed_mxfp4, test_engram_gather_rows_per_progra… |
| [test/registered/kernels/ops/embeddings/test_ngram_embedding.py :L16-L40](../../../../OSS/sglang/test/registered/kernels/ops/embeddings/test_ngram_embedding.py#L16-L40) | .py | defines: _make_ngram_params, _reference_n_gram_ids, test_update_table_and_compute_n_gram_ids_match_reference |
| [test/registered/kernels/ops/embeddings/test_qwen4_ple_offload.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/embeddings/test_qwen4_ple_offload.py#L39-L63) | .py | defines: _make_source_embedding, _load_rows, test_qwen4_ple_pinned_gather_tp1, test_qwen4_ple_pinned_gather_shard_boundaries_and_out_buffer, test_qwen4_ple_pinned_gather_empty_input, test_q… |
| [test/registered/kernels/ops/embeddings/test_vocab_parallel_embedding.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/embeddings/test_vocab_parallel_embedding.py#L26-L50) | .py | defines: _reference_embedding, _run_case, test_vocab_parallel_embedding_no_added_vocab, test_vocab_parallel_embedding_added_vocab_with_padding, test_vocab_parallel_embedding_strided_weight,… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
