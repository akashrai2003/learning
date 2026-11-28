# KV memory/cache: kv

**Scope:** python/sglang/srt/mem_cache/kv · **Tracked files:** 44 · **Revision:** 0d311f2508d8

KV pools, allocators, radix trees, host storage, and eviction policies coordinate device-state lifetime and cache reuse. Read owners and lock/refcount transitions with allocator tests.

## How the files collaborate

Read the interface and the state owner before the tree algorithm: request-token mapping and physical KV allocator are separate from logical prefix nodes. Follow match → lock/refcount → insert → eviction → allocator release, and verify each transition with the nearest cache/pool test. Page alignment and in-flight references constrain correctness.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 44 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/mem_cache/kv/__init__.py :L4-L12](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/__init__.py#L4-L12) | .py | defines: __getattr__ |
| [python/sglang/srt/mem_cache/kv/advance.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/advance.py#L18-L42) | .py | doc: Effects of a request advancing: past a state checkpoint boundary, and defines: TrackingAdvance, advance_tracking, coalesce_ranges, retire_window_rows |
| [python/sglang/srt/mem_cache/kv/alloc/__init__.py](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/kv/alloc/band.py :L111-L135](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/band.py#L111-L135) | .py | doc: A band: one sub-pool's units in a `KVArena`. defines: Release, _page_hazard, _page_runs, _holds_stream_copy, _emit_all_final_stats, _signal_handler, _install_signal_handlers_once, _Cap… |
| [python/sglang/srt/mem_cache/kv/alloc/chain.py :L101-L125](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/chain.py#L101-L125) | .py | doc: One allocator over the chain of bands in a `KVArena`. defines: _units_key, _one_operation, _ScopedPhysicalTakes, ChainRoles, _chain_order, _wire_chain, take_new_pages, _shared_copy … |
| [python/sglang/srt/mem_cache/kv/alloc/demand.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/demand.py#L14-L38) | .py | doc: What an allocation takes from each sub-pool, and what a request needs. defines: KVDemand, retained_window_tokens, request_demand, DemandPurpose, StateSlots, DemandRule, decode_estimate… |
| [python/sglang/srt/mem_cache/kv/alloc/forward_steps.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/forward_steps.py#L34-L58) | .py | doc: The forwards a lazily compacting unified pool may still be read or written by. defines: ForwardLaunch, _Batch, PendingPages, ForwardSteps, forward_steps_of |
| [python/sglang/srt/mem_cache/kv/alloc/host_free_list.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/host_free_list.py#L14-L38) | .py | doc: The host copy of a band's free list. defines: HostFreeList |
| [python/sglang/srt/mem_cache/kv/alloc/id_space.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/id_space.py#L35-L59) | .py | doc: How a sub-pool names its units. defines: IdSpaceKind, IdSpace, state_id_space, UnitIds, WindowRead, window_read, ReplicatedTokenIds |
| [python/sglang/srt/mem_cache/kv/alloc/invariants.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/invariants.py#L1-L25) | .py | doc: Invariants the chain allocator checks, registered once per process: a |
| [python/sglang/srt/mem_cache/kv/alloc/iteration_ids.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/iteration_ids.py#L57-L81) | .py | doc: One scheduler iteration's KV slot ids, per sub-pool. defines: window_read_extent, TokenSpan, pad_with_sink, IterationIds |
| [python/sglang/srt/mem_cache/kv/alloc/page_usage.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/page_usage.py#L44-L68) | .py | doc: Who may still touch a band's physical pages, and until when. defines: Consumer, Hazard, Wait, _clearance_row, must_wait, Clearance, _owned, PageUse … |
| [python/sglang/srt/mem_cache/kv/alloc/pricing.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/pricing.py#L21-L45) | .py | doc: Capacity pricing over a host-only snapshot of a chain's bands. defines: BandSnapshot, ChainSnapshot, snapshot_band, snapshot_chain, reclaimed_snapshot, PlanTake, TakePlan, _align_up … |
| [python/sglang/srt/mem_cache/kv/alloc/runner_ids.py :L93-L117](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/runner_ids.py#L93-L117) | .py | doc: Turns the KV ids stored in `req_to_token` into ids attention kernels can use. defines: _localized, _target_swa_space, _window_metadata_builders, check_window_capacity, ReadTable, Runne… |
| [python/sglang/srt/mem_cache/kv/alloc/signals.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/signals.py#L16-L40) | .py | doc: What page moves wait for. defines: TransferRelease, ReceiveHold, NetworkTransfer, StreamTransfer, keys_of, signals_of, unreleased_transfers, signal_fired … |
| [python/sglang/srt/mem_cache/kv/alloc/stage_capacity.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/alloc/stage_capacity.py#L20-L44) | .py | doc: Capacity under pipeline parallelism: every stage asks every stage. defines: BandGeometry, StageGeometry, check_stage_pools, stage_geometry, simulated_snapshot, _canonical, StageCapacity |
| [python/sglang/srt/mem_cache/kv/build.py :L63-L87](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/build.py#L63-L87) | .py | doc: Build the unified KV storage from declarations: plan, size, then construct. defines: UnifiedBuildContext, _log_banner, _build_request_table, _request_parts_of, _build_state_storage, _b… |
| [python/sglang/srt/mem_cache/kv/decl.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/decl.py#L15-L39) | .py | doc: What each layer of a model stores in the unified KV pool, declared once. defines: FullLifetime, WindowLifetime, StateLifetime, RequestLifetime, declares_lifetime_beside_full, declared_… |
| [python/sglang/srt/mem_cache/kv/layout/__init__.py](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/kv/layout/base.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/base.py#L14-L38) | .py | doc: The spec every unified sub-pool layout implements, and the row checks layouts share. defines: _check_row_alignment, check_physical_id_bound, dense_rows, _store_dtype_for, SubPoolSpec, … |
| [python/sglang/srt/mem_cache/kv/layout/composite.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/composite.py#L37-L61) | .py | doc: A sub-pool whose unit holds several parts: the layout the plan gives a defines: UnitPart, LayerMajorRows, PageBlobs, TokenRows, UnitPartGeometry, CompositeSubPoolSpec |
| [python/sglang/srt/mem_cache/kv/layout/index_key.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/index_key.py#L13-L37) | .py | doc: A sparse-attention indexer's keys as a part of a composite unit: one blob per defines: IndexKeyView |
| [python/sglang/srt/mem_cache/kv/layout/mha.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/mha.py#L57-L81) | .py | doc: The MHA layout: per-layer K and V rows in one token-major entry, and the defines: MHASubPoolSpec, MHAView, DraftMHAView, MHAHostLayout |
| [python/sglang/srt/mem_cache/kv/layout/mla.py :L51-L75](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/mla.py#L51-L75) | .py | doc: The MLA layout: one latent row per layer in a token-major entry, and the defines: MLASubPoolSpec, MLAView, LayerMajorMLAView, DraftMLAView, MLAHostLayout |
| [python/sglang/srt/mem_cache/kv/layout/page.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/page.py#L11-L35) | .py | doc: A host view of a complete typed entry's page envelope. defines: PageEnvelopeHostLayout, page_envelope_host_layout |
| [python/sglang/srt/mem_cache/kv/layout/parts.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/parts.py#L11-L35) | .py | doc: Typed entry parts with physical row alignment supplied by their consumers. defines: TensorEntryLayout |
| [python/sglang/srt/mem_cache/kv/layout/request.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/request.py#L16-L40) | .py | doc: The request layout: payload a running request owns beside its state slot and defines: RequestSubPoolSpec |
| [python/sglang/srt/mem_cache/kv/layout/state.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/layout/state.py#L41-L65) | .py | doc: The state layout: conv and temporal state rows of every layer in one slot defines: _prod, state_entry_layout, _as_widest_words, MambaSubPoolSpec, StateView, DraftStateView, StateHostLa… |
| [python/sglang/srt/mem_cache/kv/memory/__init__.py](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/mem_cache/kv/memory/arena.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/arena.py#L38-L62) | .py | doc: The unified placement's device bytes. defines: ArenaBand, plan_bands, KVArena |
| [python/sglang/srt/mem_cache/kv/memory/fixed.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/fixed.py#L15-L39) | .py | doc: Stable allocations outside the movable KV chain, owned by its plan. defines: FixedMemory |
| [python/sglang/srt/mem_cache/kv/memory/host.py :L19-L29](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/host.py#L19-L29) | .py | doc: Host memory in the unified buffer's layouts. defines: page_envelope_pair |
| [python/sglang/srt/mem_cache/kv/memory/host_backing.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/host_backing.py#L23-L47) | .py | defines: _SharedPageEnvelopeHostBacking |
| [python/sglang/srt/mem_cache/kv/memory/request_window.py :L14-L38](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/request_window.py#L14-L38) | .py | doc: Fixed request-window backing for the static packed-page adapter. defines: RequestWindowMemory |
| [python/sglang/srt/mem_cache/kv/memory/snapshot.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/snapshot.py#L13-L37) | .py | doc: Retraction copies preserve every part of the plan's entries: a request's defines: BandSnapshot, StorageSnapshot, _physical, _whole_pages, _band_ids, _page_positions, _copy_tiles, _gath… |
| [python/sglang/srt/mem_cache/kv/memory/views.py :L12-L25](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/memory/views.py#L12-L25) | .py | doc: Public layout view types. defines: KVLayoutView, MHAKVView, MLAKVView |
| [python/sglang/srt/mem_cache/kv/plan.py :L68-L92](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/plan.py#L68-L92) | .py | doc: The sub-pools a model's declarations need, their layouts and chain order. defines: SubPoolExternal, window_tree_component, _window_external, TreeSlot, WireEntry, PlannedPart, PlannedSu… |
| [python/sglang/srt/mem_cache/kv/requests.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/requests.py#L40-L64) | .py | doc: Which ids each request holds: one row per request, a column per sub-pool kind defines: StateTracking, RowResets, RowState, RowUnits, RequestTable |
| [python/sglang/srt/mem_cache/kv/routed_cache.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/routed_cache.py#L24-L48) | .py | doc: The token KV cache of a unified pool. defines: RoutedKVCache |
| [python/sglang/srt/mem_cache/kv/router.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/router.py#L21-L45) | .py | doc: Routes a model layer to the sub-pool view that stores its KV. defines: PartRoute, KVLayer, PublicSubPool, KVLayerRouter, PlainPoolRouter |
| [python/sglang/srt/mem_cache/kv/sizing.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/sizing.py#L16-L40) | .py | doc: The unified buffer's byte budget and its bs=1 floor, from a plan. defines: check_bs1_floor, KVSizingInputs, FixedAllocation, SizedKVStorage, _request_estimate, _fixed_terms, _derived_t… |
| [python/sglang/srt/mem_cache/kv/state_policy.py :L8-L32](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/state_policy.py#L8-L32) | .py | doc: Request state-slot demand shared by sizing, admission and row acquisition. defines: StateSlotStrategy |
| [python/sglang/srt/mem_cache/kv/state_storage.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/state_storage.py#L24-L48) | .py | doc: A request's recurrent state: the state sub-pool's storage and its slots. defines: StateSlotsExhausted, StateStorage |
| [python/sglang/srt/mem_cache/kv/storage.py :L58-L82](../../../../OSS/sglang/python/sglang/srt/mem_cache/kv/storage.py#L58-L82) | .py | doc: The unified pool as host and peer transfers see it. defines: window_tail_len, StorageSubPool, SubPoolUsage, ResumeUnits, _consumer, KVStorage, _lifetime, _page_pairs |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
