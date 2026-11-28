# SRT layers: attention / qsa

**Scope:** python/sglang/srt/layers/attention/qsa · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/qsa/__init__.py :L18-L35](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/__init__.py#L18-L35) | .py | doc: Simple QSA operators for Qwen4-Exp. defines: __getattr__ |
| [python/sglang/srt/layers/attention/qsa/config.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/config.py#L20-L44) | .py | doc: QSA profile parsing for Qwen4-Exp compressed indexing. defines: QSAProfile, _text_config, _require_fields, _parse_compressed, parse_qsa_profile, is_qwen_qsa |
| [python/sglang/srt/layers/attention/qsa/fused_kv.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/fused_kv.py#L8-L32) | .py | defines: _qsa_fused_kv_prepare, fused_kv_prepare |
| [python/sglang/srt/layers/attention/qsa/glue.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/glue.py#L8-L32) | .py | doc: Assembly helpers shared by models that carry a QSA indexer. defines: build_qsa_indexer, resolve_qsa_sparse_backend, get_qsa_indexer_metadata |
| [python/sglang/srt/layers/attention/qsa/graph_metadata.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/graph_metadata.py#L22-L46) | .py | doc: GPU builders for QSA CUDA-graph replay metadata. defines: _qsa_graph_layout_kernel, _qsa_graph_row_metadata_kernel, supports_graph_metadata_kernels, launch_graph_metadata, _qsa_draft_g… |
| [python/sglang/srt/layers/attention/qsa/kernel.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/kernel.py#L17-L41) | .py | doc: CUDA kernels and tensor transforms for simple QSA. defines: average_pool_qsa_keys, qsa_fast_topk, torch_expand_qsa_block_indices, _expand_qsa_block_indices_kernel, triton_expand_qsa_bl… |
| [python/sglang/srt/layers/attention/qsa/metadata.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/metadata.py#L20-L44) | .py | doc: Metadata owned by the simple QSA implementation. defines: build_qsa_row_ranges, QSAIndexerMetadata, build_pending_ring_slots, build_group_ring_slots, build_rope_position_matrix, compre… |
| [python/sglang/srt/layers/attention/qsa/mqa.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/mqa.py#L35-L59) | .py | doc: Weight-free TileLang MQA operators for the simple QSA indexer; defines: _validate_q, _validate_k, torch_qsa_mqa_prefill, _validate_decode_inputs, torch_qsa_mqa_decode, _prefill_num_sta… |
| [python/sglang/srt/layers/attention/qsa/qsa_indexer.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/qsa_indexer.py#L47-L71) | .py | doc: QSA indexer for Qwen4-Exp checkpoints. defines: _qsa_prefill_row_chunk_size, QSAIndexer |
| [python/sglang/srt/layers/attention/qsa/sparse_attn.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/attention/qsa/sparse_attn.py#L26-L50) | .py | doc: Validated sparse GQA operators migrated from the QSA reference branch. defines: _get_best_config, _sparse_gqa_prefill, sparse_gqa_fwd_interface_triton, _sparse_gqa_chunk_prefill, _pack… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
