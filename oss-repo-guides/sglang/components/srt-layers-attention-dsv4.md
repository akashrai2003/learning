# SRT layers: attention / dsv4

**Scope:** python/sglang/srt/layers/attention/dsv4 · **Tracked files:** 17 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk model call → RadixAttention → backend registry/selector → metadata preparation → selected backend → kernel wrapper. Compare prefill/decode and eager/CUDA-graph paths; metadata ownership must match KV page layout and the kernel’s shape/dtype contract. Backend-specific tests establish device qualifications.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 17 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/attention/dsv4/__init__.py](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/attention/dsv4/compressor.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/compressor.py#L38-L62) | .py | defines: Compressor |
| [python/sglang/srt/layers/attention/dsv4/compressor_trtllm.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/compressor_trtllm.py#L21-L45) | .py | doc: Unfused compressor store for the trtllm backend's uniform-FP8 KV pool. defines: _mask_invalid_prefill_compress_rows, forward_compress_uniform_fp8 |
| [python/sglang/srt/layers/attention/dsv4/compressor_v2.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/compressor_v2.py#L32-L56) | .py | defines: _use_online_compress, _extract_positions_from_plan, CompressorBackendMixin, is_overlap_compress, create_paged_compressor_data, _create_online_paged_compressor_data |
| [python/sglang/srt/layers/attention/dsv4/dsv41_sparse.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/dsv41_sparse.py#L30-L54) | .py | doc: DeepSeek V4.1 ratio-1/2 compressors and indexers. defines: _fused_dsv41_kernels, _rope_fq4, RMSNorm, token_req_indices, rope_tail, fused_low_ratio_compress_supported, DeepseekV41Compre… |
| [python/sglang/srt/layers/attention/dsv4/indexer.py :L83-L107](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/indexer.py#L83-L107) | .py | defines: fp8_paged_mqa_logits_torch, _aiter_fp8_paged_mqa_logits, fp8_paged_mqa_logits_torch_sm120, _topk_transform_vectorized, topk_transform_pytorch_vectorized, topk_transform_flashinfer_… |
| [python/sglang/srt/layers/attention/dsv4/low_ratio_backend_hip.py :L78-L102](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/low_ratio_backend_hip.py#L78-L102) | .py | doc: DeepSeek V4.1 low-ratio (1 / 2) indexer on ROCm: FlyDSL fp4 paged MQA logits over the split defines: _fp4_rowgroup_enabled, _score_requests_page8, _gemv_head_weight_rows, _indexer_head… |
| [python/sglang/srt/layers/attention/dsv4/metadata.py :L73-L97](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/metadata.py#L73-L97) | .py | defines: plan_indexer_row_chunks, iter_row_chunks, copy_metadata, NonPagedIndexerPlan, PagedIndexerMetadata, maybe_copy_inplace, expand_index_page_table |
| [python/sglang/srt/layers/attention/dsv4/online_c128_mtp.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/online_c128_mtp.py#L17-L41) | .py | defines: _OnlineC128LayerRuntime, _OnlineC128VerifyContext, OnlineC128MTPController |
| [python/sglang/srt/layers/attention/dsv4/sparse_prefill_utils.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/sparse_prefill_utils.py#L57-L81) | .py | doc: Per-query sparse-index combiner for the FlashMLA sparse prefill path. defines: use_dsv4_q8kv8_sparse_prefill, SparsePrefillKVBuffer, CompressedGather, SparsePrefillChunkCache |
| [python/sglang/srt/layers/attention/dsv4/unified_kv_gate.py :L13-L35](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/unified_kv_gate.py#L13-L35) | .py | defines: is_unified_kv_triton, is_unified_kv_fp8 |
| [python/sglang/srt/layers/attention/dsv4/v41_indexer/__init__.py :L53-L77](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/v41_indexer/__init__.py#L53-L77) | .py | doc: The top-k selection of the DeepSeek V4.1 ratio-1/2 index layers: the full top-k defines: is_sm100, is_sm100_or_newer, has_dense_fp4_indexer, _use_deep_gemm_prefill, _use_sm90_prefill_s… |
| [python/sglang/srt/layers/attention/dsv4/v41_indexer/dense_blocks.py :L54-L78](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/v41_indexer/dense_blocks.py#L54-L78) | .py | doc: The candidate scheme carried by dense block ids: a source publishes the ids of defines: BlockIds, DenseBlocksBackend, _publish_prefill_blocks, _pack_candidate_positions, _select_candid… |
| [python/sglang/srt/layers/attention/dsv4/v41_indexer/full_topk.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/v41_indexer/full_topk.py#L41-L65) | .py | doc: The full top-k of the ratio-1/2 index layers outside the candidate scheme: defines: _lite_topk_wins, FullTopKIndexer |
| [python/sglang/srt/layers/attention/dsv4/v41_indexer/scoring.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/v41_indexer/scoring.py#L47-L71) | .py | doc: Index scores shared by the full top-k and both candidate schemes: the DeepGEMM defines: DeepGEMMDecodeData, DeepGEMMPrefillData, quantize_index_q, get_index_k_cache, _index_q_and_weigh… |
| [python/sglang/srt/layers/attention/dsv4/v41_indexer/sparse_table.py :L60-L84](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/v41_indexer/sparse_table.py#L60-L84) | .py | doc: The candidate scheme carried by a DeepGEMM sparse table (SM100): a source defines: _SparseTable, _SparsePrefillTable, SparseTableBackend, _build_prefill_table, _row_pair_ids, select_pr… |
| [python/sglang/srt/layers/attention/dsv4/v41_indexer/types.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/layers/attention/dsv4/v41_indexer/types.py#L19-L43) | .py | doc: The inputs of the V4.1 indexer backends, including the selection buffers they fill. defines: get_tail_row_indices, CandidateMetadata, RowShard, PrefillInputs, DecodeInputs, CapturedPre… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
