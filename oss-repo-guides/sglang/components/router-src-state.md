# SGLang router: src/state

**Scope:** sgl-router/src/state · **Tracked files:** 31 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 31 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/state/affinity_store.rs :L19-L43](../../../../OSS/sglang/sgl-router/src/state/affinity_store.rs#L19-L43) | .rs | Rust declarations: Assignment, AffinityStore, new, with_clock, bound, contains, binding, bind, len, is_empty |
| [sgl-router/src/state/kv_events/block_size_oracle.rs :L49-L73](../../../../OSS/sglang/sgl-router/src/state/kv_events/block_size_oracle.rs#L49-L73) | .rs | Rust declarations: BlockSizeOracle, BlockSizeMismatch, new, get, set_bigram, is_bigram, block_hashes, hash_config, try_set, tests |
| [sgl-router/src/state/kv_events/bootstrap.rs :L37-L61](../../../../OSS/sglang/sgl-router/src/state/kv_events/bootstrap.rs#L37-L61) | .rs | Rust declarations: fetch, peers, tracker, vet, BootstrapState, as_metric, is_terminal, SnapshotOutcome, as_label, SweepOutcome |
| [sgl-router/src/state/kv_events/bootstrap/fetch.rs :L25-L49](../../../../OSS/sglang/sgl-router/src/state/kv_events/bootstrap/fetch.rs#L25-L49) | .rs | Rust declarations: snapshot_url, cursors_url, FetchAnswer, fetch_snapshot, fetch_cursors, fetch_body, past_ceiling, read_bounded, decode_snapshot, tests |
| [sgl-router/src/state/kv_events/bootstrap/peers.rs :L13-L37](../../../../OSS/sglang/sgl-router/src/state/kv_events/bootstrap/peers.rs#L13-L37) | .rs | Rust declarations: PeerRegistry, PeerState, new, replace, len, is_empty, synced, len_and_synced, known_to_have_no_peers, candidates |
| [sgl-router/src/state/kv_events/bootstrap/tracker.rs :L19-L43](../../../../OSS/sglang/sgl-router/src/state/kv_events/bootstrap/tracker.rs#L19-L43) | .rs | Rust declarations: seed_gate_timeout, PeerOutcomeKey, AttemptLog, LabelTally, bump, snapshot, is_empty, BootstrapTracker, deadline_after, new |
| [sgl-router/src/state/kv_events/bootstrap/vet.rs :L14-L38](../../../../OSS/sglang/sgl-router/src/state/kv_events/bootstrap/vet.rs#L14-L38) | .rs | Rust declarations: VetError, fmt, outcome, VettedSnapshot, node_count, worker_count, has_worker, dropped_workers, carrier_counts, graft_into |
| [sgl-router/src/state/kv_events/discovery.rs :L34-L58](../../../../OSS/sglang/sgl-router/src/state/kv_events/discovery.rs#L34-L58) | .rs | Rust declarations: EventConfig, fetch_event_config, fetch_with_retry, ServerInfoResponse, classify_bigram, tests, spawn_fake_worker, client, fetch_returns_event_config_when_block_present, f… |
| [sgl-router/src/state/kv_events/hash.rs :L47-L71](../../../../OSS/sglang/sgl-router/src/state/kv_events/hash.rs#L47-L71) | .rs | Rust declarations: CacheNamespace, block_hashes, sha256_parts, compute_block_hashes, chain, chain_block, sha256_to_i64, compute_block_hashes_bigram, chain_bigram, chain_block_bigram |
| [sgl-router/src/state/kv_events/index.rs :L61-L85](../../../../OSS/sglang/sgl-router/src/state/kv_events/index.rs#L61-L85) | .rs | Rust declarations: coordinator, fallback, graft, probe, producer, sweep, test_support, tests, PumpControl, WorkerEntry |
| [sgl-router/src/state/kv_events/index/coordinator.rs :L17-L41](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/coordinator.rs#L17-L41) | .rs | Rust declarations: PendingSweep, absorb, fold, admit_late, retain_graftable, from, bootstrap_coordinator, take_pending, drain_ready, enqueue_bootstrap |
| [sgl-router/src/state/kv_events/index/fallback.rs :L20-L44](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/fallback.rs#L20-L44) | .rs | Rust declarations: fail_rank, discard_graft, resolve_gap, demote_unproven_rank, resolve_from_origin, tests, pump_detects_deferred_sequence_gap_and_runs_cold, pump_requeues_a_gapped_rank_onc… |
| [sgl-router/src/state/kv_events/index/graft.rs :L20-L44](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/graft.rs#L20-L44) | .rs | Rust declarations: leaves_gap, still_owed, apply_snapshot, tests, pump_holds_batches_while_rank_pending, pump_splices_snapshot_then_drains_held_batches, pump_seeded_cursor_filters_already_r… |
| [sgl-router/src/state/kv_events/index/probe.rs :L55-L79](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/probe.rs#L55-L79) | .rs | Rust declarations: PendingProof, new, due_for_probe, SpliceVerdict, ProbeTarget, spawn_splice_probe, probe_fleet, tests, probe_pass_gives_up_on_a_hung_peer_within_its_budget, probe_pass |
| [sgl-router/src/state/kv_events/index/producer.rs :L24-L48](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/producer.rs#L24-L48) | .rs | Rust declarations: CachedSnapshot, SnapshotBody, is_empty, meets_max_age, encode_json, encode_snapshot, strip_lora, snapshot_source, peer_snapshot_body, peer_snapshot_body_for_client |
| [sgl-router/src/state/kv_events/index/sweep.rs :L48-L72](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/sweep.rs#L48-L72) | .rs | Rust declarations: peer_cooldown_passes, snapshot_fetch_timeout, BootstrapDeps, deadline, SweepResult, outcome, peers_tried, sweep_until_deadline, sweep_recording_settled, settle_ranks_cold |
| [sgl-router/src/state/kv_events/index/test_support.rs :L9-L33](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/test_support.rs#L9-L33) | .rs | Rust declarations: worker_id, batch, PumpHarness, spawn_pump, spawn_pump_with_bootstrap, stored, obligations, pending_tracker, vetted_for, vetted_for_workers |
| [sgl-router/src/state/kv_events/index/tests.rs :L10-L34](../../../../OSS/sglang/sgl-router/src/state/kv_events/index/tests.rs#L10-L34) | .rs | Rust declarations: pump_keeps_lora_tokens_while_bootstrap_holds_batches, register_for_bootstrap_skips_ranks_the_tracker_already_holds, pump_publisher_reset_clears_cursor_so_restarted_stream… |
| [sgl-router/src/state/kv_events/mod.rs :L21-L45](../../../../OSS/sglang/sgl-router/src/state/kv_events/mod.rs#L21-L45) | .rs | Rust declarations: block_size_oracle, bootstrap, discovery, hash, index, pending, prefix_provider, subscriber, tally, tree |
| [sgl-router/src/state/kv_events/pending.rs :L26-L50](../../../../OSS/sglang/sgl-router/src/state/kv_events/pending.rs#L26-L50) | .rs | Rust declarations: PendingPrefixes, default, Owner, refresh, State, owner, trim, enable, is_enabled, millis |
| [sgl-router/src/state/kv_events/prefix_provider.rs :L12-L36](../../../../OSS/sglang/sgl-router/src/state/kv_events/prefix_provider.rs#L12-L36) | .rs | Rust declarations: PrefixLookupResult, RankDepths, RadixTreePrefixProvider, new, with_pending_consult_below, pending_consult_below, match_request_tokens, record_route, rank_depths, media_ch… |
| [sgl-router/src/state/kv_events/subscriber.rs :L104-L128](../../../../OSS/sglang/sgl-router/src/state/kv_events/subscriber.rs#L104-L128) | .rs | Rust declarations: SubKind, WorkerEvent, worker, SubscriberHandle, Inner, KvEventSubscriberRegistry, new, with_kind, with_tally, add_worker |
| [sgl-router/src/state/kv_events/tally.rs :L76-L100](../../../../OSS/sglang/sgl-router/src/state/kv_events/tally.rs#L76-L100) | .rs | Rust declarations: EventKind, ReplayOutcome, label, TallyRow, EventTally, new, medium_slot, warn_unknown_medium, record, record_lost_batches |
| [sgl-router/src/state/kv_events/tree.rs :L121-L145](../../../../OSS/sglang/sgl-router/src/state/kv_events/tree.rs#L121-L145) | .rs | Rust declarations: snapshot, shard_of, now_millis, KvWorkerId, new, Tiers, for_store, for_remove, known, insert |
| [sgl-router/src/state/kv_events/tree/snapshot.rs :L26-L50](../../../../OSS/sglang/sgl-router/src/state/kv_events/tree/snapshot.rs#L26-L50) | .rs | Rust declarations: SnapshotNode, retain_carriers, carrier_tiers, has_restorable_carrier, check_shape, ShapeViolation, RestoreError, fmt, LoraAliases, export_with_lora |
| [sgl-router/src/state/kv_events/wire.rs :L35-L59](../../../../OSS/sglang/sgl-router/src/state/kv_events/wire.rs#L35-L59) | .rs | Rust declarations: KvEventBatch, KvCacheEvent, BlockStored, BlockRemoved, DecodeError, decode_event_batch, BoundedI64Vec, deserialize, V, Value |
| [sgl-router/src/state/load_monitor/engine_ranking.rs :L15-L39](../../../../OSS/sglang/sgl-router/src/state/load_monitor/engine_ranking.rs#L15-L39) | .rs | Rust declarations: compare_prefill_engines, prefill_load_key, compare_prefill_load, compare_decode_engines, compare_decode_load, CandidateLoads, new, get, comparable_get, load_key |
| [sgl-router/src/state/load_monitor/engine_reported_load.rs :L30-L54](../../../../OSS/sglang/sgl-router/src/state/load_monitor/engine_reported_load.rs#L30-L54) | .rs | Rust declarations: NativeCacheRankLoad, LoadStat, EngineReportedWorkerLoad, RankLoad, EngineReportedSchedulingLoad, EngineReportedLoadSnapshot, fresh_load_for_url, fresh_min_rank_pending_fo… |
| [sgl-router/src/state/load_monitor/mod.rs :L5-L8](../../../../OSS/sglang/sgl-router/src/state/load_monitor/mod.rs#L5-L8) | .rs | Rust declarations: engine_ranking, engine_reported_load, router_inflight_load |
| [sgl-router/src/state/load_monitor/router_inflight_load.rs :L58-L82](../../../../OSS/sglang/sgl-router/src/state/load_monitor/router_inflight_load.rs#L58-L82) | .rs | Rust declarations: RequestId, new_v4, fmt, WorkerCounters, RequestEntry, Clock, now, SystemTimeClock, now, MockClock |
| [sgl-router/src/state/mod.rs :L7-L12](../../../../OSS/sglang/sgl-router/src/state/mod.rs#L7-L12) | .rs | Rust declarations: affinity_store, kv_events, load_monitor |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
