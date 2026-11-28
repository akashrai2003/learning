# Registered tests: kernels/ops/kvcache

**Scope:** test/registered/kernels/ops/kvcache · **Tracked files:** 29 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 29 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/kvcache/test_disaggregation_staging_buffer.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_disaggregation_staging_buffer.py#L29-L53) | .py | doc: Tests for the aligned staging gather/scatter kernels. defines: _AlignedDispatchCapture, TestDisaggregationStagingBuffer |
| [test/registered/kernels/ops/kvcache/test_dsa_index_cache_move.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_dsa_index_cache_move.py#L25-L49) | .py | doc: DSA relocation must move token keys and scales, preserving neighboring slots. defines: test_dsa_cache_move |
| [test/registered/kernels/ops/kvcache/test_dsa_index_k_page_stride.py :L49-L73](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_dsa_index_k_page_stride.py#L49-L73) | .py | doc: DSA index-K kernels honor the page stride of the cache they are given. defines: _skip_if_unavailable, _pages, _assert_outside_untouched, _loc, test_fused_store_index_k_cache_single_pag… |
| [test/registered/kernels/ops/kvcache/test_dsv41_request_window_copy.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_dsv41_request_window_copy.py#L21-L45) | .py | doc: Request-window copies preserve data, scales, padding and graph addresses. defines: reference, TestRequestWindowCopy |
| [test/registered/kernels/ops/kvcache/test_dsv4_fp4_index_k_cache.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_dsv4_fp4_index_k_cache.py#L26-L50) | .py | defines: test_fp4_index_cache_store_layout, test_fp4_index_cache_store_dcp_owned_slots, test_fp4_index_cache_fused_store_matches_batched_store |
| [test/registered/kernels/ops/kvcache/test_fused_fp8_qkv_kv_cache.py :L13-L37](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_fused_fp8_qkv_kv_cache.py#L13-L37) | .py | defines: _ref_quant, _bytes, test_fused_fp8_qkv_kv_cache, test_fused_fp8_qkv_kv_cache_strided_cache |
| [test/registered/kernels/ops/kvcache/test_fused_store_index_cache.py :L67-L91](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_fused_store_index_cache.py#L67-L91) | .py | doc: Test for fused_store_index_k_cache kernel. defines: _skip_if_unavailable, _num_pages, _make_buffer, _read_token_from_buffer, _write_token_to_buffer, _gather_tokens, _reference_quantize… |
| [test/registered/kernels/ops/kvcache/test_hicache.py :L51-L75](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hicache.py#L51-L75) | .py | defines: test_unified_l2_waits_for_index_producer, _token_indices_for_pages, _pinned_host_pool, _copy_tensor_with_offset, _assert_page_filled, _run_transfer_roundtrip_mha, _run_transfer_rou… |
| [test/registered/kernels/ops/kvcache/test_hicache_page_first_write_back.py :L48-L72](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hicache_page_first_write_back.py#L48-L72) | .py | doc: Unit tests for the page_first + ``kernel`` JIT HiCache write-back / load path. defines: _token_indices_for_pages, _pinned_host_pool, _registered_host_pool, _fill_with_offset, _assert_p… |
| [test/registered/kernels/ops/kvcache/test_hicache_page_unified_tma.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hicache_page_unified_tma.py#L25-L49) | .py | doc: TMA load-back of page_unified host pages, including grouped KV heads. defines: uncached_tma_gate, _source, _indices, _expected, _launch, _tma_proxy, test_page_unified_tma_and_register_… |
| [test/registered/kernels/ops/kvcache/test_hicache_strided_device_rows.py :L30-L54](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hicache_strided_device_rows.py#L30-L54) | .py | doc: HiCache host transfers address strided device KV rows by their stride. defines: _strided_device_pool, TestHiCacheStridedDeviceRows |
| [test/registered/kernels/ops/kvcache/test_hicache_tma.py :L23-L47](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hicache_tma.py#L23-L47) | .py | defines: _token_indices, _fill, _host_view, test_one_layer_roundtrip, _ptr_table, test_all_layer_tables_lf_to_pf, test_mla_single_buffer |
| [test/registered/kernels/ops/kvcache/test_hisparse.py :L63-L87](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hisparse.py#L63-L87) | .py | defines: _host_cache, _dsv4_token_pattern, _write_dsv4_token, _read_dsv4_token, _dsv4_ptrs, _run_kernel, _make_state, test_transfer_cache_dsv4_mla_copies_paged_token … |
| [test/registered/kernels/ops/kvcache/test_hisparse_slot_mapping.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hisparse_slot_mapping.py#L15-L39) | .py | doc: Portable HiSparse logical-to-physical slot translation kernel checks. defines: TestHiSparseSlotMapping |
| [test/registered/kernels/ops/kvcache/test_hisparse_spec.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_hisparse_spec.py#L28-L52) | .py | defines: _SwapState, _make_cache_index, _make_state, _run_swap, _assert_output_matches_tokens, TestHiSparseSpec, test_shared_hicache_union_deduplicates_and_preserves_resident_kv |
| [test/registered/kernels/ops/kvcache/test_masked_set_kv_buffer_strided.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_masked_set_kv_buffer_strided.py#L33-L57) | .py | doc: ``masked_set_kv_buffer_kernel`` must step destination slots by the buffer's defines: TestMaskedSetKvBufferStrided |
| [test/registered/kernels/ops/kvcache/test_minimax_m31_hicache.py :L22-L46](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_minimax_m31_hicache.py#L22-L46) | .py | doc: Exercise M3.1 NVFP4 HiCache through the asynchronous L2 transfer engine. defines: _indices, test_nvfp4_async_hicache_round_trip |
| [test/registered/kernels/ops/kvcache/test_minimax_m31_nvfp4.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_minimax_m31_nvfp4.py#L19-L43) | .py | doc: Packed M3.1 KV writes and relocations preserve payloads and block scales. defines: _sparse_pool, _split_qkv, _randn, _zeros, _tiny, _huge, _e2m1_grid, test_fused_store_matches_separate… |
| [test/registered/kernels/ops/kvcache/test_minimax_store_kv_index.py :L27-L51](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_minimax_store_kv_index.py#L27-L51) | .py | doc: Correctness for the fused MiniMax-M3 KV + index cache store kernel. defines: test_store_kv_index |
| [test/registered/kernels/ops/kvcache/test_mla_buffer_mlu.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_mla_buffer_mlu.py#L15-L39) | .py | doc: MLU MLA gather correctness, row boundaries and strided output guards. defines: TestMLABufferMLU |
| [test/registered/kernels/ops/kvcache/test_mxfp8_host_allocation.py :L14-L38](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_mxfp8_host_allocation.py#L14-L38) | .py | defines: TestMXFP8HostAllocation |
| [test/registered/kernels/ops/kvcache/test_mxfp8_kv_reserved_slot.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_mxfp8_kv_reserved_slot.py#L25-L49) | .py | doc: MXFP8 KV cache must never write the reserved CUDA-graph padding slot. defines: _make_pool, _Layer, _quantize, _assert_slot0_zero, test_direct_path_skips_reserved_slot, test_fused_quant… |
| [test/registered/kernels/ops/kvcache/test_page_unified_host_pool.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_page_unified_host_pool.py#L39-L63) | .py | doc: The page_unified host pool round trip: device -> host -> device. defines: _page_indices, _pinned_host_pool, _check_zero_copy_page_meta, _restore_storage_pages, _prepare_staging, test_m… |
| [test/registered/kernels/ops/kvcache/test_pd_dcp_gather.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_pd_dcp_gather.py#L19-L43) | .py | defines: TestPdDcpGather |
| [test/registered/kernels/ops/kvcache/test_prefix_valid_fp8.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_prefix_valid_fp8.py#L21-L45) | .py | doc: Numerical and masking regressions for fused prefix-valid FP8 commits. defines: TestPrefixValidFp8Kernel |
| [test/registered/kernels/ops/kvcache/test_set_mla_kv_buffer.py :L39-L63](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_set_mla_kv_buffer.py#L39-L63) | .py | defines: _ref, test_set_mla_kv_buffer_correctness, test_set_mla_kv_buffer_loc_dtypes, test_set_mla_kv_buffer_uint8_byte_layout, test_set_mla_kv_buffer_empty_loc, test_set_mla_kv_buffer_rese… |
| [test/registered/kernels/ops/kvcache/test_shuffle_5d_fp8_write.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_shuffle_5d_fp8_write.py#L18-L42) | .py | doc: The SHUFFLE 5D KV writer's fused fp8 quantization: from bf16 K/V and defines: _caches, TestShuffle5dFp8Write |
| [test/registered/kernels/ops/kvcache/test_store_cache.py :L31-L55](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_store_cache.py#L31-L55) | .py | defines: test_store_cache, test_store_cache_dtypes, test_store_cache_int32_indices, test_store_cache_reserved_skip_index, test_store_cache_zero_index_can_be_written_when_skip_disabled, test… |
| [test/registered/kernels/ops/kvcache/test_unified_mxfp8.py :L21-L45](../../../../OSS/sglang/test/registered/kernels/ops/kvcache/test_unified_mxfp8.py#L21-L45) | .py | doc: Unified MXFP8 payload, scales, page moves, and FA4 attention parity. defines: _make_unified_pool, test_fa4_matches_mxfp8_and_bf16_references |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
