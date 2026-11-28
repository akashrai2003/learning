# SRT batch overlap

**Scope:** python/sglang/srt/batch_overlap · **Tracked files:** 4 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/batch_overlap/operations.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/batch_overlap/operations.py#L29-L53) | .py | defines: execute_operations, execute_overlapped_operations, _resolve_tbo_child_contexts, YieldOperation, ExecutionOperation, _StageExecutor, _StateDict, _convert_operations_to_stages … |
| [python/sglang/srt/batch_overlap/operations_strategy.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/batch_overlap/operations_strategy.py#L16-L40) | .py | defines: OperationsStrategy, _assert_all_same, _compute_moe_deepseek_layer_operations_strategy_tbo, _compute_moe_deepseek_blog_prefill, _compute_moe_deepseek_blog_decode, _compute_moe_deeps… |
| [python/sglang/srt/batch_overlap/single_batch_overlap.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/batch_overlap/single_batch_overlap.py#L28-L52) | .py | defines: SboFlags, CombineOverlapArgs, DownGemmOverlapArgs, compute_overlap_args |
| [python/sglang/srt/batch_overlap/two_batch_overlap.py :L65-L89](../../../../OSS/sglang/python/sglang/srt/batch_overlap/two_batch_overlap.py#L65-L89) | .py | defines: get_token_num_per_seq, compute_split_seq_index, _is_two_chunk_split_enabled, _split_extend_seqs, _split_array_by_cum_less_than_half, _split_array_by_balanced_sum, _update_device_an… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
