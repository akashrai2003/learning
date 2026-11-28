# Kernel operation wrappers: kvcache

**Scope:** python/sglang/kernels/ops/kvcache · **Tracked files:** 34 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 34 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/kvcache/__init__.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/__init__.py#L28-L52) | .py | doc: KV-cache write/transfer kernels. defines: reshape_and_cache_flash |
| [python/sglang/kernels/ops/kvcache/cache_move.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/cache_move.py#L14-L38) | .py | defines: set_kv_buffer_prefix_valid_tiled, _saturate_to_fp8_range, set_kv_buffer_prefix_valid_tiled_fp8, copy_all_layer_kv_cache_tiled, copy_all_layer_kv_cache_func |
| [python/sglang/kernels/ops/kvcache/cache_ops.py :L6-L30](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/cache_ops.py#L6-L30) | .py | defines: reshape_and_cache_flash, launch_reshape_and_cache_flash |
| [python/sglang/kernels/ops/kvcache/copy_pages.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/copy_pages.py#L14-L38) | .py | doc: Copy disjoint physical page envelopes without a gathered KV temporary. defines: _copy_pages_kernel, copy_pages |
| [python/sglang/kernels/ops/kvcache/dsa_fused_store_index_cache.py :L31-L55](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsa_fused_store_index_cache.py#L31-L55) | .py | doc: This module provides JIT-compiled CUDA kernels for fusing multiple tensor defines: _jit_dsa_fused_store_module, can_use_dsa_fused_store, fused_store_index_k_cache |
| [python/sglang/kernels/ops/kvcache/dsa_index_k_cache.py :L34-L58](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsa_index_k_cache.py#L34-L58) | .py | defines: _page_stride, GetKAndS, SetKAndS, _set_k_and_s_triton, _set_k_and_s_triton_kernel, _get_k_and_s_triton, _get_k_and_s_triton_kernel |
| [python/sglang/kernels/ops/kvcache/dsv41_window_layout.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsv41_window_layout.py#L9-L33) | .py | doc: Build query and history metadata after request-window group scans. defines: _window_layout_queries, _window_layout_history, build_window_layout |
| [python/sglang/kernels/ops/kvcache/dsv4_c128_cleanup.py :L7-L31](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsv4_c128_cleanup.py#L7-L31) | .py | defines: _clear_unaccepted_c128_draft_states_kernel, clear_unaccepted_c128_draft_states |
| [python/sglang/kernels/ops/kvcache/dsv4_fp4_index_k_cache.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsv4_fp4_index_k_cache.py#L18-L42) | .py | defines: _quantize_store_fp4_index_k_cache_kernel, _store_fp4_index_k_cache_kernel, store_fp4_index_k_cache, _gather_fp4_index_k_kernel, gather_fp4_index_k |
| [python/sglang/kernels/ops/kvcache/dsv4_fp4_index_k_cache_hip.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsv4_fp4_index_k_cache_hip.py#L15-L39) | .py | defines: _store_fp4_index_k_split_kernel, store_fp4_index_k_cache_split |
| [python/sglang/kernels/ops/kvcache/dsv4_main_kv_store.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsv4_main_kv_store.py#L15-L39) | .py | defines: NopeFp8RopeBf16Pack, SetKAndS, _set_k_and_s_triton, _set_k_and_s_triton_kernel |
| [python/sglang/kernels/ops/kvcache/dsv4_request_window_copy.py :L8-L32](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsv4_request_window_copy.py#L8-L32) | .py | doc: Copy packed request-window KV rows without materializing byte index grids. defines: _row_offset, _copy_packed_rows, copy_packed_rows, _commit_packed_rows, commit_packed_rows |
| [python/sglang/kernels/ops/kvcache/dsv4_unified_kv_store.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/dsv4_unified_kv_store.py#L21-L45) | .py | doc: Scatter DSV4 SWA K rows into the unified_kv pool (``unified_kv_triton``). defines: _swa_scatter_kernel, store_swa_into_unified, _scatter_loc_kernel, scatter_bf16_into_unified |
| [python/sglang/kernels/ops/kvcache/fused_fp8_qkv_kv_cache.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/fused_fp8_qkv_kv_cache.py#L19-L43) | .py | defines: _jit_fused_fp8_qkv_kv_cache_module, _scale_to_f32, fused_fp8_qkv_kv_cache |
| [python/sglang/kernels/ops/kvcache/hicache.py :L36-L60](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/hicache.py#L36-L60) | .py | defines: _jit_hicache_module, _jit_hicache_staged_module, _jit_hicache_tma_module, hicache_tma_rows_per_chunk, use_hicache_tma_kernel, can_use_hicache_jit_kernel, can_use_write_back_jit_ker… |
| [python/sglang/kernels/ops/kvcache/hisparse.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/hisparse.py#L22-L46) | .py | defines: HiSparseSpecState, _jit_spec_module, load_cache_to_device_buffer_spec_mla, _jit_sparse_module, _jit_copy_planned_module, _jit_dsv4_transfer_module, transfer_cache_dsv4_mla, _load_c… |
| [python/sglang/kernels/ops/kvcache/hisparse_slot_mapping.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/hisparse_slot_mapping.py#L9-L33) | .py | doc: Padding-preserving logical-to-physical HiSparse slot translation. defines: _translate_padded_hisparse_locations, translate_padded_hisparse_locations |
| [python/sglang/kernels/ops/kvcache/kv_read_table.py :L64-L88](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/kv_read_table.py#L64-L88) | .py | doc: Builds the unified memory pool's read indices. defines: _gather_translate_items, build_kv_read_indices_kernel, _launch, _entries, build_kv_read_table, build_kv_read_table_packed |
| [python/sglang/kernels/ops/kvcache/kvcache.py :L26-L50](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/kvcache.py#L26-L50) | .py | defines: _jit_kvcache_module, can_use_store_cache, store_cache |
| [python/sglang/kernels/ops/kvcache/minimax_store_kv_index.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/minimax_store_kv_index.py#L19-L43) | .py | defines: _jit_module, store_kv_index |
| [python/sglang/kernels/ops/kvcache/mla_buffer.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/mla_buffer.py#L15-L39) | .py | defines: set_mla_kv_buffer_kernel, set_mla_kv_buffer_kernel_norope, set_mla_kv_buffer_naive, _set_mla_kv_buffer_impl, set_mla_kv_buffer_triton, set_mla_kv_buffer_dcp_sharded_triton, set_mla… |
| [python/sglang/kernels/ops/kvcache/mla_buffer_mlu.py :L35-L59](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/mla_buffer_mlu.py#L35-L59) | .py | doc: MLU MLA cache gather with a bounded persistent grid. defines: _get_mla_kv_buffer_kernel, get_mla_kv_buffer_mlu |
| [python/sglang/kernels/ops/kvcache/msa_v1_compact_dequant.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/msa_v1_compact_dequant.py#L17-L41) | .py | doc: Native compact NVFP4-to-FP8 gather/dequant for MSA-v1 decode. defines: _jit_dequant_module, gather_dequant_nvfp4_topk_pages_pair, dequant_nvfp4_page_table |
| [python/sglang/kernels/ops/kvcache/mxfp8_dequant_paged.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/mxfp8_dequant_paged.py#L16-L40) | .py | doc: Dequantize the MXFP8 KV cache (e4m3 data, interleaved UE8M0 scales) to BF16. defines: mxfp8_scale_words, _ue8m0_to_f32, mxfp8_dequant_rows, _dequant_pages, mxfp8_dequant_paged |
| [python/sglang/kernels/ops/kvcache/mxfp8_interleave_sf.py :L23-L47](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/mxfp8_interleave_sf.py#L23-L47) | .py | doc: Triton kernel for writing MXFP8 scale factors in interleaved layout. defines: _store_sf_interleaved_kernel, store_sf_interleaved, _store_sf_token_major_kernel, store_sf_token_major |
| [python/sglang/kernels/ops/kvcache/mxfp8_quant_store_kv.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/mxfp8_quant_store_kv.py#L9-L33) | .py | doc: Quantize bf16 K/V rows to MXFP8 and scatter them into the paged KV cache. defines: _mxfp8_quant_store_qkv_kernel, quant_store_kv_mxfp8 |
| [python/sglang/kernels/ops/kvcache/nvfp4_hicache.py :L31-L55](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/nvfp4_hicache.py#L31-L55) | .py | doc: Opaque page-row transfers for paged MiniMax NVFP4 caches. defines: _jit_page_row_module, warmup_page_row_transfer, transfer_page_rows, _validate_pages, prepare_nvfp4_pages |
| [python/sglang/kernels/ops/kvcache/nvfp4_store_kv_index.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/nvfp4_store_kv_index.py#L19-L43) | .py | defines: _jit_module, nvfp4_store_kv_index |
| [python/sglang/kernels/ops/kvcache/paged_rows.py :L16-L36](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/paged_rows.py#L16-L36) | .py | doc: Addressing a per-layer KV buffer's rows by token id when its pages are not defines: paged_layout, paged_row_offset |
| [python/sglang/kernels/ops/kvcache/pd_dcp_gather.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/pd_dcp_gather.py#L9-L33) | .py | defines: _copy_mla_rows_into_pack_kernel, copy_mla_rows_into_pack |
| [python/sglang/kernels/ops/kvcache/set_mla_kv_buffer.py :L31-L55](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/set_mla_kv_buffer.py#L31-L55) | .py | doc: JIT TMA bulk-store path for ``set_mla_kv_buffer``. defines: set_mla_kv_buffer_module, can_use_set_mla_kv_buffer, _pick_num_warps, set_mla_kv_buffer |
| [python/sglang/kernels/ops/kvcache/shuffle_5d_cache.py :L11-L35](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/shuffle_5d_cache.py#L11-L35) | .py | defines: reshape_and_cache_shuffle_5d, _scale_arg, launch_reshape_and_cache_shuffle_5d, gather_shuffle_5d_to_linear, launch_gather_shuffle_5d_to_linear |
| [python/sglang/kernels/ops/kvcache/triton_store_cache.py :L34-L58](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/triton_store_cache.py#L34-L58) | .py | defines: _triton_fused_store_flashmla_kernel, triton_fused_store_flashmla, _triton_fused_store_indexer_kernel, triton_fused_store_indexer, triton_fused_store_cache |
| [python/sglang/kernels/ops/kvcache/zero_pages.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/kvcache/zero_pages.py#L19-L43) | .py | doc: Zero whole page envelopes of the unified pool by physical page id, alone or defines: _zero_pages_kernel, zero_pages, _bind_zero_pages_kernel, bind_zero_pages |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
