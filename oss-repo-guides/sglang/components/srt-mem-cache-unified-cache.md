# KV memory/cache: unified cache

**Scope:** python/sglang/srt/mem_cache/unified_cache · **Tracked files:** 19 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/unified_cache/__init__.py :L1-L18](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/__init__.py#L1-L18) | .py | doc: Components of Unified Radix Cache. |
| [python/sglang/srt/mem_cache/unified_cache/cache_action.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/cache_action.py#L19-L43) | .py | doc: A TreeCore emits CacheActions through the TreeCoreInterface to guide defines: FreeDeviceKV, FreeDeviceKVFullOnly, ComponentAction, UpdatePendingBackupOnNodeSplit, FreeComponentDeviceSl… |
| [python/sglang/srt/mem_cache/unified_cache/component_type.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/component_type.py#L6-L30) | .py | doc: The per-attention component identity; a leaf module importable from anywhere. defines: _ComponentTypeMeta, ComponentType, tree_slot_ids |
| [python/sglang/srt/mem_cache/unified_cache/components/README.md :L1-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/components/README.md#L1-L25) | .md | Headings: Unified Radix Cache; Design Goals; Architecture; Key Data Structures; File Layout |
| [python/sglang/srt/mem_cache/unified_cache/components/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/components/__init__.py#L1-L25) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/unified_cache/components/base.py :L66-L90](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/components/base.py#L66-L90) | .py | defines: windows_stand_alone, slot_width, lru_pointer_slot, _uuid_range_start, ComponentData, _AbsentComponentData, _absent_component_data, node_component_records … |
| [python/sglang/srt/mem_cache/unified_cache/components/full.py :L47-L71](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/components/full.py#L47-L71) | .py | defines: FullComponent |
| [python/sglang/srt/mem_cache/unified_cache/components/mamba.py :L68-L92](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/components/mamba.py#L68-L92) | .py | defines: branching_checkpoint_depth, MambaComponent, _MambaBufferLoadBackContext |
| [python/sglang/srt/mem_cache/unified_cache/components/swa.py :L63-L87](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/components/swa.py#L63-L87) | .py | defines: SWAComponent |
| [python/sglang/srt/mem_cache/unified_cache/linker_attachment.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/linker_attachment.py#L26-L50) | .py | doc: Runtime attach / detach of the unified cache external linker. defines: _LinkerRollbackError, LinkerAttachment |
| [python/sglang/srt/mem_cache/unified_cache/linker_config.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/linker_config.py#L13-L37) | .py | doc: Serializable configuration for the dynamic linker backend. defines: parse_linker_load_options, UnifiedCacheLinkerConfig |
| [python/sglang/srt/mem_cache/unified_cache/linker_factory.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/linker_factory.py#L31-L55) | .py | doc: Worker-side construction of built-in and out-of-tree cache linkers. defines: get_startup_linker_config, create_unified_cache_linker |
| [python/sglang/srt/mem_cache/unified_cache/linker_mla_dedup.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/linker_mla_dedup.py#L15-L39) | .py | doc: Backend-independent MLA broadcast adapter for external cache linkers. defines: LinkerMLADedupBroadcaster |
| [python/sglang/srt/mem_cache/unified_cache/session_ref_tracker.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/session_ref_tracker.py#L31-L55) | .py | doc: Session ref tracking for UnifiedRadixCache (``--enable-session-radix-cache``): defines: UnifiedSessionRefTracker |
| [python/sglang/srt/mem_cache/unified_cache/storage_attachment.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/storage_attachment.py#L41-L65) | .py | doc: Runtime attach / detach of the HiCache (L3) storage backend. defines: StorageAttachment |
| [python/sglang/srt/mem_cache/unified_cache/tree_core_registry.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/tree_core_registry.py#L57-L81) | .py | doc: Registry for pluggable TreeCore implementations. defines: several_window_slots, non_native_slots, _rust_fallback_reason, resolve_tree_core_backend, select_tree_core_backend, register_t… |
| [python/sglang/srt/mem_cache/unified_cache/unified_cache_linker.py :L78-L102](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/unified_cache_linker.py#L78-L102) | .py | doc: Direct L3 support for :class:`UnifiedRadixCache`. defines: LayerWiseLoadCounter, OffsetLayerCounter, TransferReady, UnifiedCacheLinker, ExternalCacheHitMarker, _ExternalCachePrefetch, … |
| [python/sglang/srt/mem_cache/unified_cache/unified_tree_core.py :L108-L132](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/unified_tree_core.py#L108-L132) | .py | doc: The radix tree mechanism. defines: StorageBackupSpec, UnifiedTreeNode, _set_tlru_lens_and_raise_history, JointLRU, _JointEvictionWalk, UnifiedLRUList, _InsertPhase, _InsertWalkState … |
| [python/sglang/srt/mem_cache/unified_cache/unified_tree_core_interface.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/mem_cache/unified_cache/unified_tree_core_interface.py#L22-L46) | .py | doc: Interface of the TreeCore: the radix tree mechanism that owns the tree defines: BaseEvictionResult, EvictDeviceNextNodeResult, EvictDeviceLeafResult, DemoteResult, DropSubtreeNoHostRes… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
