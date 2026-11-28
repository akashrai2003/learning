# KV memory/cache: core

**Scope:** python/sglang/srt/mem_cache/core · **Tracked files:** 59 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 59 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/README.md :L1-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/README.md#L1-L25) | .md | Headings: `mem_cache/`; Layers; Unified memory (`kv/`); Where does my class go?; Conventions |
| [python/sglang/srt/mem_cache/allocation.py :L70-L94](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocation.py#L70-L94) | .py | defines: write_cache_indices, get_last_loc, get_last_loc_torch, _storage, retire_window, _room_in, alloc_token_slots, alloc_paged_token_slots_extend … |
| [python/sglang/srt/mem_cache/allocation_sizing.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/allocation_sizing.py#L14-L38) | .py | defines: get_mamba_tracking_slots, get_alloc_page_size, get_decode_ahead, decode_alloc_targets, get_max_decode_ahead, get_req_to_token_row_width |
| [python/sglang/srt/mem_cache/base_hisparse_memory_pool.py :L4-L19](../../../../OSS/sglang/python/sglang/srt/mem_cache/base_hisparse_memory_pool.py#L4-L19) | .py | defines: HiSparseDevicePoolMappingMixin |
| [python/sglang/srt/mem_cache/base_prefix_cache.py :L54-L78](../../../../OSS/sglang/python/sglang/srt/mem_cache/base_prefix_cache.py#L54-L78) | .py | defines: CacheRequestHandle, CacheRequestOutcome, PrefixCacheTrait, MatchPrefixParams, InsertParams, InsertResult, retained_target_window, window_sub_pool_of … |
| [python/sglang/srt/mem_cache/base_swa_memory_pool.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/mem_cache/base_swa_memory_pool.py#L15-L39) | .py | defines: BaseSWAKVPool |
| [python/sglang/srt/mem_cache/cache_init_params.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/cache_init_params.py#L21-L45) | .py | defines: CacheInitParams |
| [python/sglang/srt/mem_cache/capacity.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/mem_cache/capacity.py#L37-L61) | .py | doc: Capacity questions the scheduler asks of a prefix cache and its allocator. defines: _DecisionScope, capacity_decision, observe_only_read, windows_reclaimed_first, _shares_prefixes, _ev… |
| [python/sglang/srt/mem_cache/common.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/mem_cache/common.py#L40-L64) | .py | defines: get_cp_sharded_padded_kv_segments, RetractionBackup, kv_to_page_indices, suffix_page_indices, kv_to_page_num, page_align_floor, free_kv_row_segments, _req_radix_key … |
| [python/sglang/srt/mem_cache/deepseek_v4_buffer_info.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/mem_cache/deepseek_v4_buffer_info.py#L11-L35) | .py | doc: Native DSV4 page regions, without host names, budgets or logical indices. defines: DSV4PagedBufferInfo, DSV4CompressedBufferInfo, DSV4IndexerBufferInfo, DSV4StateBufferInfo, DSV4Checkp… |
| [python/sglang/srt/mem_cache/deepseek_v4_compress_state.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/mem_cache/deepseek_v4_compress_state.py#L19-L43) | .py | defines: _lcm, KVAndScore, request_scoped_state_transfer_indices, CompressStatePool |
| [python/sglang/srt/mem_cache/deepseek_v4_memory_pool.py :L65-L89](../../../../OSS/sglang/python/sglang/srt/mem_cache/deepseek_v4_memory_pool.py#L65-L89) | .py | defines: get_dsv4_indexer_bytes_per_token, get_compress_state_ring_size, resolve_compress_state_ring_size, collect_sources_by_ratio, get_compress_state_write_pad, is_dspark_spec, uses_draft… |
| [python/sglang/srt/mem_cache/device_pool_info.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/mem_cache/device_pool_info.py#L22-L46) | .py | doc: Device buffer facts consumed by host assembly. defines: MambaStateBufferInfo, IndexKeyLayout, IndexKeyBufferInfo, KVBufferLayout, KVBuffers, KVScaleLayout, KVScaleBuffers, PageEnvelope… |
| [python/sglang/srt/mem_cache/draft_kv_budget.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/draft_kv_budget.py#L14-L38) | .py | defines: resolve_dflash_draft_cell_size |
| [python/sglang/srt/mem_cache/dsa_cache_layer_split.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/mem_cache/dsa_cache_layer_split.py#L57-L81) | .py | doc: Layer-sharded DSA KV cache pool for context-parallel prefill. defines: LayerSplitIndexKeyCache, LayerSplitDSATokenToKVPool |
| [python/sglang/srt/mem_cache/dsv41_request_window.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/mem_cache/dsv41_request_window.py#L29-L53) | .py | defines: WindowLayout, _first_row_offsets, window_layout, copy_packed_tokens, _capturing, PackedWindowView, RequestWindowSpec, request_window_workspace_rows … |
| [python/sglang/srt/mem_cache/embedding_cache_controller.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/mem_cache/embedding_cache_controller.py#L34-L58) | .py | defines: _dtype_element_size, compute_page_size, EntryState, PageRun, RangePageAllocator, EvictableLRU, EmbeddingPool, EmbeddingCacheEntry … |
| [python/sglang/srt/mem_cache/embedding_store.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/embedding_store.py#L14-L38) | .py | defines: EmbeddingStore, EmbeddingStoreFactory |
| [python/sglang/srt/mem_cache/ernie55_memory_pool.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/mem_cache/ernie55_memory_pool.py#L48-L72) | .py | doc: KV pool for ERNIE 5.5 Flash: the compressed-KV pool plus a latent sub-pool defines: mla_layer_bytes_per_token, _LayerSubsetDSATokenToKVPool, _StageLocalLayerCounter, Ernie5_5TokenToKVP… |
| [python/sglang/srt/mem_cache/events.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/mem_cache/events.py#L52-L76) | .py | doc: KV cache placement event recording. defines: LoRANameTable, KvEventLoraNames, MmRoutingLabels, enable_mm_routing_labels, attach_mm_routing_labels, register_mm_routing_labels, mm_routin… |
| [python/sglang/srt/mem_cache/evict_policy.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/mem_cache/evict_policy.py#L11-L35) | .py | defines: EvictionStrategy, LRUStrategy, LFUStrategy, FIFOStrategy, MRUStrategy, FILOStrategy, PriorityStrategy, TLRUStrategy … |
| [python/sglang/srt/mem_cache/flush_cache.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/flush_cache.py#L1-L25) | .py | doc: Copyright 2023-2024 SGLang Team |
| [python/sglang/srt/mem_cache/hicache_auto_size.py :L46-L70](../../../../OSS/sglang/python/sglang/srt/mem_cache/hicache_auto_size.py#L46-L70) | .py | defines: _sub_pool_views, _pool_bytes, _leaf_bytes, _sidecar_bytes, _draft_bytes, _estimate_hicache_bytes, auto_size_hicache |
| [python/sglang/srt/mem_cache/hicache_key_scheme.py :L58-L82](../../../../OSS/sglang/python/sglang/srt/mem_cache/hicache_key_scheme.py#L58-L82) | .py | doc: Unified L3 key scheme (``--hicache-storage-key-scheme unified``). defines: KVCacheNamespace, namespace_digest, derive_namespace, _validate_grid, resolve_head_group_num, normalize_dtype… |
| [python/sglang/srt/mem_cache/hicache_storage.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/mem_cache/hicache_storage.py#L28-L52) | .py | defines: HiCacheStorageConfig, HiCacheStorageExtraInfo, PoolName, host_pool_name, PoolHitPolicy, PoolTransfer, merge_source_transfers, SidecarPoolSpec … |
| [python/sglang/srt/mem_cache/hisparse_memory_pool.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/mem_cache/hisparse_memory_pool.py#L31-L55) | .py | defines: HiSparseDSATokenToKVPool, HiSparseMHAMainPool, HiSparseHiCacheBuffer |
| [python/sglang/srt/mem_cache/host_memory.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/mem_cache/host_memory.py#L15-L39) | .py | doc: Host-memory headroom bounded by the process's visible cgroup hierarchy. defines: _unescape_mount_path, _memory_stat, _protected_children_bytes, _cgroup_headroom, _cgroup_memory_headroo… |
| [python/sglang/srt/mem_cache/index_key_cache.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/index_key_cache.py#L21-L45) | .py | defines: IndexKeyCache |
| [python/sglang/srt/mem_cache/index_key_cache_hip.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/mem_cache/index_key_cache_hip.py#L17-L41) | .py | doc: MXFP4 DSA index keys (--enable-dsa-fp4-indexer, ROCm gfx950). defines: Fp4IndexKeyCache |
| [python/sglang/srt/mem_cache/kv_cache_builder.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv_cache_builder.py#L15-L39) | .py | defines: KVCacheBuildResult, prepare_hicache_staging, maybe_register_hicache_draft, decode_retraction_max_tokens, uses_ssm_state, agree_on_stage_request_capacity, resolve_decode_retraction_… |
| [python/sglang/srt/mem_cache/kv_cache_configurator.py :L142-L166](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv_cache_configurator.py#L142-L166) | .py | defines: _should_elide_dsa_index_k, _get_dsv4_compress_state_dtypes, replayssm_ring_memory_charge, _pd_prefill_skips_mamba_spec_state, unified_fp8_for_dsv4_pool, _should_enable_lazy_compact… |
| [python/sglang/srt/mem_cache/kv_cache_dtype.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv_cache_dtype.py#L39-L63) | .py | defines: configure_kv_cache_dtype, draft_reads_packed_dsa_kv, resolve_indexer_quant_mode |
| [python/sglang/srt/mem_cache/kv_vmm_backing.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv_vmm_backing.py#L27-L51) | .py | defines: KvVmmArena, _BufferSpec, KvVmmBufferOwner |
| [python/sglang/srt/mem_cache/kv_weight_version_tracker.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv_weight_version_tracker.py#L24-L48) | .py | defines: KvWeightVersionRecord, KvWeightVersionTracker, _StringInterner |
| [python/sglang/srt/mem_cache/l2_transfer.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/mem_cache/l2_transfer.py#L19-L43) | .py | defines: _timing_events_supported, _warn_direct_without_metadata_kernels, make_timing_event_pair, L2Transfer, TransferCompletion, host_dcp_size, controller_virtual_ids, L2TransferEngine |
| [python/sglang/srt/mem_cache/mamba_checkpoint_pool.py :L61-L85](../../../../OSS/sglang/python/sglang/srt/mem_cache/mamba_checkpoint_pool.py#L61-L85) | .py | doc: Copyright 2023-2026 SGLang Team defines: Int8CheckpointStore, MambaCheckpointPool, maybe_init_int8_mamba_checkpoint_pool |
| [python/sglang/srt/mem_cache/mamba_slot_fused.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/mem_cache/mamba_slot_fused.py#L32-L56) | .py | doc: Fused Triton kernels that clear / copy conv-state pool slots across all defines: ConvSlotDescriptor, _fused_slot_clear_kernel, _fused_slot_copy_kernel, build_conv_slot_descriptor, fuse… |
| [python/sglang/srt/mem_cache/memory_pool.py :L141-L165](../../../../OSS/sglang/python/sglang/srt/mem_cache/memory_pool.py#L141-L165) | .py | doc: Copyright 2023-2024 SGLang Team defines: conv_window_dedup_enabled, get_tensor_size_bytes, _set_kv_buffer_impl, _set_kv_buffer_prefix_valid_impl, _set_kv_buffer_prefix_valid_impl_fp8, … |
| [python/sglang/srt/mem_cache/memory_pool_host.py :L93-L117](../../../../OSS/sglang/python/sglang/srt/mem_cache/memory_pool_host.py#L93-L117) | .py | defines: LogicalHostPool, DeepSeekV4PagedHostPool, DeepSeekV4StateHostPool |
| [python/sglang/srt/mem_cache/minimax_m3_nvfp4_pool.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/mem_cache/minimax_m3_nvfp4_pool.py#L38-L62) | .py | defines: main_page_components, _index_page_components, page_row_layout, msa_v1_page_row_bytes, _allocate_page_rows, _page_row_device_pool_info, MiniMaxM3Nvfp4IndexKPool, MiniMaxM3Nvfp4MainK… |
| [python/sglang/srt/mem_cache/mla_host_dedup.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/mem_cache/mla_host_dedup.py#L30-L54) | .py | doc: Deduplicate MLA/DSA host cache across attention-TP ranks. defines: storage_supports_host_dedup, mla_dedup_rank_and_size, mla_host_dedup_eligible, MLAHostDedupBroadcaster, MLAHostDedupC… |
| [python/sglang/srt/mem_cache/multimodal_cache.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/mem_cache/multimodal_cache.py#L11-L35) | .py | defines: MultimodalCache, _get_tensor_size, EmbeddingResult, MultiModalStaticCache |
| [python/sglang/srt/mem_cache/page_interleave.py :L61-L85](../../../../OSS/sglang/python/sglang/srt/mem_cache/page_interleave.py#L61-L85) | .py | doc: Logical-page KV sharding: placement arithmetic and shard-group resolution. defines: PageShardSpec, PageInterleavePlacement, get_kv_shard_group, get_shared_kv_shard_pool, get_kv_shard_g… |
| [python/sglang/srt/mem_cache/page_interleave_pool.py :L115-L139](../../../../OSS/sglang/python/sglang/srt/mem_cache/page_interleave_pool.py#L115-L139) | .py | doc: KV pools striped at logical-page granularity across a shard group. defines: _multicast_gather_supported, _symmetric_scratch_layout, _view_bytes, _ScratchSlot, PageInterleaveKVPoolMixin… |
| [python/sglang/srt/mem_cache/platform_kv_cache_dtype.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/mem_cache/platform_kv_cache_dtype.py#L15-L39) | .py | doc: KV cache dtypes that out-of-tree platform plugins register. defines: register_kv_cache_dtype, registered_kv_cache_storage_dtype |
| [python/sglang/srt/mem_cache/ple_state_pool.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/mem_cache/ple_state_pool.py#L26-L50) | .py | doc: Per-request PLE side states (short-conv window, N-gram context), defines: SlotIndexedState, ShortConvPool, NGramPool |
| [python/sglang/srt/mem_cache/prefill_budget.py :L48-L72](../../../../OSS/sglang/python/sglang/srt/mem_cache/prefill_budget.py#L48-L72) | .py | doc: Memory reservations for one prefill pass. defines: estimate_swa_kv_tokens, _single_window_hit, PrefillBudget, SWAPrefillBudget, ChainPrefillBudget |
| [python/sglang/srt/mem_cache/pure_swa_radix_cache.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/pure_swa_radix_cache.py#L14-L38) | .py | doc: Radix cache for all-SWA models (every layer is sliding-window attention). defines: PureSWARadixCache |
| [python/sglang/srt/mem_cache/qsa_kv_pool.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/mem_cache/qsa_kv_pool.py#L34-L58) | .py | doc: KV pool carrying the QSA sparse-attention indexer caches. defines: _index_k_bytes, resolve_qsa_indexer_dtype, QSATokenToKVPool |
| [python/sglang/srt/mem_cache/radix_cache.py :L60-L84](../../../../OSS/sglang/python/sglang/srt/mem_cache/radix_cache.py#L60-L84) | .py | defines: RadixKey, TreeNode, RadixCache |
| [python/sglang/srt/mem_cache/registry.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/mem_cache/registry.py#L38-L62) | .py | doc: Registry for pluggable RadixCache factories. defines: TreeCacheBuildContext, register_radix_cache_backend, get_radix_cache_factory, registered_radix_cache_backends, default_radix_cache… |
| [python/sglang/srt/mem_cache/static_kv_storage.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/mem_cache/static_kv_storage.py#L52-L76) | .py | doc: The pools built without unified memory, as a request's lifecycle and a PD defines: StaticPoolShape, kv_storage_of, acquire_rows, StaticKVStorage, _StaticStateEntries, _static_owner_reg… |
| [python/sglang/srt/mem_cache/storage_key_binding.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/mem_cache/storage_key_binding.py#L19-L43) | .py | defines: storage_key_to_event_hashes |
| [python/sglang/srt/mem_cache/storage_prefetch.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/mem_cache/storage_prefetch.py#L16-L40) | .py | defines: _StoragePrefetchRetry, StoragePrefetchRetries, WindowLoadBackPlan, StagedPrefetchPlan |
| [python/sglang/srt/mem_cache/swa_memory_pool.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/mem_cache/swa_memory_pool.py#L23-L47) | .py | defines: filter_window_cpu_copy, SWAKVPool |
| [python/sglang/srt/mem_cache/unified_draft_pool.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_draft_pool.py#L32-L56) | .py | doc: KV pools a DRAFT runner binds over the draft lanes fused into the target's defines: draft_kv_layer_ids, draft_state_layer_classes, FusedDraftBinding, BindContext, register_draft_binder… |
| [python/sglang/srt/mem_cache/unified_memory_pool.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_memory_pool.py#L29-L53) | .py | doc: The slot allocator of a unified pool's state band, as the static slot defines: UnifiedMambaSlotAllocator, _wire_mamba_slot_allocator |
| [python/sglang/srt/mem_cache/unified_radix_cache.py :L164-L188](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_radix_cache.py#L164-L188) | .py | defines: _c128_transfer_num_pages, _OngoingWriteThrough, _OngoingLoadBack, _StoragePrefetchWait, _OngoingPrefetch, UnifiedRadixCache |
| [python/sglang/srt/mem_cache/utils.py :L51-L75](../../../../OSS/sglang/python/sglang/srt/mem_cache/utils.py#L51-L75) | .py | doc: Common utilities. defines: get_eviction_strategy, maybe_init_custom_mem_pool, get_hash_str, storage_namespace_seed, get_storage_hash_str, get_event_hash_str, hash_str_to_int64, compute… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 14 — Long Context and Memory](../../../originals/inference-engineering-curriculum/modules/14-long-context-and-memory.md)
- [Module 47 — SGLang Internals and Contributions](../../../originals/inference-engineering-curriculum/modules/47-sglang-internals-and-contributions.md)

### Combined weekly plans
- [Week 08: Positions, GQA and cached decoding](../../../weeks/week-08.md)
- [Week 33: Runtime alternatives and deployment choices](../../../weeks/week-33.md)
