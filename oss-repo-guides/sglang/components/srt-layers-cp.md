# SRT layers: cp

**Scope:** python/sglang/srt/layers/cp · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/cp/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/layers/cp/__init__.py#L1-L25) | .py | doc: Context parallel strategy abstractions. |
| [python/sglang/srt/layers/cp/base.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/layers/cp/base.py#L40-L64) | .py | doc: Base types and process-wide helpers for context parallel strategies. defines: ContextParallelStrategyKind, CPAttentionBackendKind, BaseContextParallelMetadata, ContextParallelStrategy,… |
| [python/sglang/srt/layers/cp/bcg/__init__.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/cp/bcg/__init__.py#L30-L54) | .py | doc: Strategy dispatch for prefill context parallel CUDA graphs. defines: get_cp_bcg_input_type, supports_prefill_cp_bcg |
| [python/sglang/srt/layers/cp/bcg/bcg.py :L56-L80](../../../../OSS/sglang/python/sglang/srt/layers/cp/bcg/bcg.py#L56-L80) | .py | doc: Breakable CUDA graph helpers for context-parallel prefill. defines: filter_prefill_cp_bcg_capture_num_tokens, _slice_output_rows, PrefillCPBCGInput, execute_prefill_cp_bcg |
| [python/sglang/srt/layers/cp/bcg/dsv4_bcg.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/layers/cp/bcg/dsv4_bcg.py#L35-L59) | .py | doc: DeepSeek-V4.1 interleave CP inputs for breakable prefill graphs. defines: DSV4CPBCGInput |
| [python/sglang/srt/layers/cp/bcg/interleave_bcg.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/cp/bcg/interleave_bcg.py#L26-L50) | .py | doc: Interleave BCG adapter for hybrid DSA/KDA text prefills. defines: _indexer_with_kv, InterleaveCPBCGInput, cp_interleave_indexer_rows |
| [python/sglang/srt/layers/cp/bcg/zigzag_bcg.py :L7-L23](../../../../OSS/sglang/python/sglang/srt/layers/cp/bcg/zigzag_bcg.py#L7-L23) | .py | doc: Zigzag-specific capture geometry for prefill context parallel CUDA graphs. defines: ZigzagCPBCGInput |
| [python/sglang/srt/layers/cp/cp_decode_attn_tp.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/layers/cp/cp_decode_attn_tp.py#L42-L66) | .py | doc: CP Decode Attention TP context. defines: can_defer_cp_decode_attn_tp, get_cp_decode_attn_tp_ctx, configure_cp_decode_attn_tp, CpDecodeAttnTpContext |
| [python/sglang/srt/layers/cp/interleave.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/layers/cp/interleave.py#L57-L81) | .py | doc: Interleave context parallel strategy shell. defines: attn_cp_interleave_gather, InterleaveContextParallelMetadata, is_interleave_extend, cp_interleave_to_sequence_order, _use_interleav… |
| [python/sglang/srt/layers/cp/interleave_kpool.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/layers/cp/interleave_kpool.py#L13-L37) | .py | doc: KPool compression and query metadata for interleave context parallelism. defines: local_query_inputs, materialize_compression_inputs |
| [python/sglang/srt/layers/cp/padding.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/cp/padding.py#L24-L48) | .py | doc: Padding helpers shared by context-parallel strategies. defines: get_cp_padding_align_size, pad_logical_token_to_physical, pad_local_rows, attention_query_tokens, attention_output_tokens |
| [python/sglang/srt/layers/cp/utils.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/layers/cp/utils.py#L47-L71) | .py | doc: Public import facade and runtime helpers for context parallel strategies. defines: get_cp_sharded_padded, from_cp_sharded, get_cp_sharded_padded_cache_indices, from_cp_sharded_expanded… |
| [python/sglang/srt/layers/cp/zigzag.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/layers/cp/zigzag.py#L70-L94) | .py | doc: Zigzag context parallel strategy shell. defines: _lists_to_device, ZigzagContextParallelMetadata, ZigzagCPStrategy |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
