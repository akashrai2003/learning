# Kernel operation wrappers: attention/minimax sparse

**Scope:** python/sglang/kernels/ops/attention/minimax_sparse · **Tracked files:** 19 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/minimax_sparse/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/__init__.py#L1-L1) | .py | doc: MiniMax sparse-attention kernels (RFC #29630, Phase 2.5). |
| [python/sglang/kernels/ops/attention/minimax_sparse/common/index.py :L4-L28](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/common/index.py#L4-L28) | .py | defines: topk_index_reduce |
| [python/sglang/kernels/ops/attention/minimax_sparse/common/nvfp4.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/common/nvfp4.py#L14-L38) | .py | doc: NVFP4 KV rows for the Triton sparse-attention kernels (MSA-v1 cache layout). defines: Nvfp4Cache, _page_head_row_strides, nvfp4_f32_to_e2m1, nvfp4_slot_offsets, _fp4x2_to_f16, nvfp4_lo… |
| [python/sglang/kernels/ops/attention/minimax_sparse/common/nvfp4_gfx950.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/common/nvfp4_gfx950.py#L15-L39) | .py | doc: Gluon NVFP4 dequantization for the gfx950 index-K kernels (MSA-v1 cache layout). defines: fits_buffer_offsets, nvfp4_buffer_loadable, _fp4x4_to_f16, _interleave_pairs, _interleave_pair… |
| [python/sglang/kernels/ops/attention/minimax_sparse/common/out_quant_gfx950.py :L13-L35](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/common/out_quant_gfx950.py#L13-L35) | .py | doc: Gluon epilogue of the gfx950 sparse attention kernels: O as the fp8 o_proj GEMM input. defines: _rcp_f32, store_fp8_out |
| [python/sglang/kernels/ops/attention/minimax_sparse/common/tile_ptr.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/common/tile_ptr.py#L26-L50) | .py | doc: Masked tile addressing for the MiniMax sparse attention kernels. defines: tile_ptrs_1d, tile_ptrs_2d, tile_ptrs_3d |
| [python/sglang/kernels/ops/attention/minimax_sparse/common/utils.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/common/utils.py#L28-L52) | .py | defines: check_sparse_kv_fp8, sparse_out_dtype, unit_scale, robust_allocator, tensor_cache, get_cu_seqblocks, _compare_and_swap, _bitonic_merge … |
| [python/sglang/kernels/ops/attention/minimax_sparse/decode/flash_with_topk_idx.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/decode/flash_with_topk_idx.py#L28-L52) | .py | defines: _prune_decode_configs, _decode_score_block_n, _decode_score_kernel, _decode_score_paged_kernel, _decode_score_attn_kernel, _merge_attn_out_kernel, _topk_index_partial_kernel, _topk… |
| [python/sglang/kernels/ops/attention/minimax_sparse/decode/indexer_cp.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/decode/indexer_cp.py#L17-L41) | .py | doc: Context-sharded MiniMax block scoring and exact ROCm top-k selection. defines: _score_shard, _score_shard_packed, _pack, _local_candidates, _merge_candidates, score_local_blocks, selec… |
| [python/sglang/kernels/ops/attention/minimax_sparse/decode/nvfp4_decode_gfx950.py :L40-L64](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/decode/nvfp4_decode_gfx950.py#L40-L64) | .py | doc: Sparse decode over the packed NVFP4 (MSA-v1) K/V cache for gfx950, in Gluon. defines: _dim_layout, _idx, _k_dword_to_f16, _v_dwords_to_f16, _field, _block_table, _load_tiles, _k_operan… |
| [python/sglang/kernels/ops/attention/minimax_sparse/decode/topk_sparse.py :L34-L58](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/decode/topk_sparse.py#L34-L58) | .py | defines: _gqa_share_sparse_decode_kernel_impl, _merge_topk_attn_out_kernel, _use_nvfp4_decode_gfx950, flash_decode_with_gqa_share_sparse |
| [python/sglang/kernels/ops/attention/minimax_sparse/decode/verify_topk_gfx950.py :L40-L64](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/decode/verify_topk_gfx950.py#L40-L64) | .py | doc: Fused target-verify indexer for gfx950: per-block max index score with a streaming top-k. defines: _ordered, _key, _add, _local_range, _split_plan, _row_offset, _load_k_tile, _scale_by… |
| [python/sglang/kernels/ops/attention/minimax_sparse/decode/verify_topk_idx.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/decode/verify_topk_idx.py#L26-L50) | .py | doc: Linear-chain target-verify indexer for MiniMax sparse attention. defines: _verify_score_kernel, _verify_score_nvfp4_kernel, _verify_topk_idx_nvfp4, _use_fused_verify_topk, verify_topk_… |
| [python/sglang/kernels/ops/attention/minimax_sparse/prefill/flash_with_topk_idx.py :L77-L101](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/prefill/flash_with_topk_idx.py#L77-L101) | .py | defines: _flash_attn_fwd_with_block_score_kernel, _topk_index_kernel, _index_block_score_only_kernel, _use_fused_index_topk, flash_prefill_with_topk_index |
| [python/sglang/kernels/ops/attention/minimax_sparse/prefill/gluon_prefill.py :L60-L84](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/prefill/gluon_prefill.py#L60-L84) | .py | doc: MiniMax-M3 sparse prefill using AITER's Gluon paged attention. defines: GluonPrefillUnavailableError, _gather_nhd_to_shuffle_kernel, _get_scratch, _gather_context_to_shuffle, _build_gl… |
| [python/sglang/kernels/ops/attention/minimax_sparse/prefill/gluon_prefill_pair_gfx950.py :L34-L58](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/prefill/gluon_prefill_pair_gfx950.py#L34-L58) | .py | doc: MiniMax-M3 sparse prefill attention on gfx950, two queries per program. defines: _pair_keys, _pair_union, _query_step, _store_query_out, _sparse_prefill_pair_kernel, can_use_pair_prefi… |
| [python/sglang/kernels/ops/attention/minimax_sparse/prefill/index_topk_gfx950.py :L47-L71](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/prefill/index_topk_gfx950.py#L47-L71) | .py | doc: Fused prefill indexer for gfx950: per-block max index score with a streaming top-k. defines: _min_with_idx, _row_offset, _load_k_block, _stage_k_block, _index_topk_partial_kernel, _pac… |
| [python/sglang/kernels/ops/attention/minimax_sparse/prefill/nvfp4_prefill.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/prefill/nvfp4_prefill.py#L11-L35) | .py | doc: Dequantizing gather of the packed NVFP4 (MSA-v1) main K/V cache into Gluon shuffle pages. defines: _gather_nvfp4_to_shuffle_kernel, gather_nvfp4_to_shuffle |
| [python/sglang/kernels/ops/attention/minimax_sparse/prefill/topk_sparse.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/attention/minimax_sparse/prefill/topk_sparse.py#L21-L45) | .py | defines: _sparse_subk, _gqa_share_sparse_fwd_kernel, flash_prefill_with_gqa_share_sparse |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
