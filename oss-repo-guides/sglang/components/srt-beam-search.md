# SRT beam search

**Scope:** python/sglang/srt/beam_search · **Tracked files:** 18 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/beam_search/__init__.py :L1-L20](../../../../OSS/sglang/python/sglang/srt/beam_search/__init__.py#L1-L20) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/beam_search/batch_tail.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/beam_search/batch_tail.py#L34-L58) | .py | doc: Beam helpers over ScheduleBatch: member-row tail layout, append/strip, retract, defines: BeamTailEntry, BeamTail, append_beam_tail, strip_beam_tail, beam_launch_complete, num_beam_memb… |
| [python/sglang/srt/beam_search/beam_decode_cuda_graph_runner.py :L60-L84](../../../../OSS/sglang/python/sglang/srt/beam_search/beam_decode_cuda_graph_runner.py#L60-L84) | .py | doc: CUDA graphs for decode batches made only of beam requests. defines: TrieLevelsInput, FixedWidthGraphConfig, FixedWidthSharedContextInput, BeamGraphInputs, BeamDecodeCudaGraphRunner |
| [python/sglang/srt/beam_search/beam_group.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/beam_search/beam_group.py#L41-L65) | .py | doc: Per-request beam search state: frontier, completed pool, lifecycle. defines: BeamGroupState, CompletedBeam, BeamResult, BeamGroup |
| [python/sglang/srt/beam_search/coordinator.py :L89-L113](../../../../OSS/sglang/python/sglang/srt/beam_search/coordinator.py#L89-L113) | .py | doc: Scheduler wiring for beam search (columnar member-row architecture). defines: _rows_topk_logprobs, BeamCoordinator |
| [python/sglang/srt/beam_search/fork.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/beam_search/fork.py#L38-L62) | .py | doc: Fork primitives for beam member rows (share-on-fork KV). defines: StagedOrphans, neutral_member_sampling_params, alias_members_prompt_kv, free_member_rows, remap_kv_mapping, collect_or… |
| [python/sglang/srt/beam_search/forward_inputs.py :L33-L47](../../../../OSS/sglang/python/sglang/srt/beam_search/forward_inputs.py#L33-L47) | .py | doc: Beam-only inputs a ForwardBatch carries. defines: BeamForwardInputs, build_beam_forward_inputs |
| [python/sglang/srt/beam_search/history.py :L29-L44](../../../../OSS/sglang/python/sglang/srt/beam_search/history.py#L29-L44) | .py | doc: Backpointer DAG for beam search history. defines: BeamNode, materialize_tokens |
| [python/sglang/srt/beam_search/joint_select.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/beam_search/joint_select.py#L32-L56) | .py | doc: Joint token selection for beam search: pure tensor functions. defines: SelectResult, FinalSelect, _scatter_fixed, _ranked_candidates, joint_select, select_final_topk |
| [python/sglang/srt/beam_search/logits_capture.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/beam_search/logits_capture.py#L41-L65) | .py | doc: Pre-sample capture of beam logits in the TP worker's forward path. defines: BeamLogitsCapture, _copy_leader_rows, capture_pre_sample_logits |
| [python/sglang/srt/beam_search/output.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/beam_search/output.py#L39-L63) | .py | doc: Beam search output carrier, along scheduler -> detokenizer -> tokenizer defines: pack_beam_search_output, beam_completion_tokens, is_beam_search_batch, decode_beam_search_output, build… |
| [python/sglang/srt/beam_search/selection_cuda_graph.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/beam_search/selection_cuda_graph.py#L30-L54) | .py | doc: Replay trie selection math while retaining request-owned active state. defines: _CapturedSelection, TrieSelectionGraphCache |
| [python/sglang/srt/beam_search/shared_context_attention.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/beam_search/shared_context_attention.py#L38-L62) | .py | doc: Shared-context decode attention for wide beam batches. defines: BeamAttentionBucket, BeamAttentionMetadata, enabled, resolve_attention_kernel, has_shared_context, _unsupported_reason, … |
| [python/sglang/srt/beam_search/shared_context_backend.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/beam_search/shared_context_backend.py#L36-L60) | .py | doc: FlashInfer backend that routes all-beam decode batches to shared-context defines: flashinfer_backend_cls, BeamSharedContextFlashInferAttnBackend |
| [python/sglang/srt/beam_search/trie_config.py :L51-L75](../../../../OSS/sglang/python/sglang/srt/beam_search/trie_config.py#L51-L75) | .py | doc: Discovery and validation for a model-native trie output head. defines: TrieOutputHeadConfig, _metadata_int, load_trie_output_head_config, discover_trie_output_head_config, get_beam_tri… |
| [python/sglang/srt/beam_search/trie_constraint.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/beam_search/trie_constraint.py#L31-L55) | .py | doc: Trie-conditioned candidate scoring for beam search. defines: _integer_array, _validate_offsets, _validate_grouped_order, _compact_signed_array, _SparseLevel2, BeamTrieConstraint |
| [python/sglang/srt/beam_search/trie_output_head.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/beam_search/trie_output_head.py#L43-L67) | .py | doc: Compact SID projection with streamed full-vocabulary normalization. defines: BeamTrieHeadOutput, configure_model_trie_output_heads, beam_trie_logits, compute_beam_trie_logits, _project… |
| [python/sglang/srt/beam_search/types.py :L26-L35](../../../../OSS/sglang/python/sglang/srt/beam_search/types.py#L26-L35) | .py | doc: Beam search carrier types shared across process boundaries. defines: BeamSearchSequence |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
