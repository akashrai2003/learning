# SGLang router: sgl-kv-indexer/src

**Scope:** sgl-router/sgl-kv-indexer/src · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/sgl-kv-indexer/src/admission.rs :L19-L43](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/admission.rs#L19-L43) | .rs | Rust declarations: Arrival, RejectionLog, record, stamp_arrival, reject_if_deadline_passed, caller_deadline, tests, metadata, extensions, parses_every_wire_unit |
| [sgl-router/sgl-kv-indexer/src/bin/kv-indexer-bridge.rs :L8-L18](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/bin/kv-indexer-bridge.rs#L8-L18) | .rs | Rust declarations: main |
| [sgl-router/sgl-kv-indexer/src/bin/kv-indexer-server.rs :L20-L44](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/bin/kv-indexer-server.rs#L20-L44) | .rs | Rust declarations: main, prefix_query_max_inflight_from_env, parse_prefix_query_max_inflight, max_concurrent_streams_from_env, parse_max_concurrent_streams, tests, parses_positive_prefix_qu… |
| [sgl-router/sgl-kv-indexer/src/bridge.rs :L38-L62](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/bridge.rs#L38-L62) | .rs | Rust declarations: BridgeConfig, from_env, BridgeError, fmt, is_permanent, from, from, classify_rpc, Action, EventActions |
| [sgl-router/sgl-kv-indexer/src/client.rs :L32-L56](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/client.rs#L32-L56) | .rs | Rust declarations: PrefixMatch, PrefixIndexError, fmt, InvalidEndpoint, fmt, PrefixOutcome, PrefixIndexConfig, new, PrefixIndex, match_prefix |
| [sgl-router/sgl-kv-indexer/src/lib.rs :L7-L31](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/lib.rs#L7-L31) | .rs | Rust declarations: bridge, client, lora, pb, admission, memory_backend, service, shutdown |
| [sgl-router/sgl-kv-indexer/src/lora.rs :L14-L38](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/lora.rs#L14-L38) | .rs | Rust declarations: LoraBlock, LoraStore, LookupStore, LoraIndex, digest, lookup_hash, has_blocks, snapshot, restore, clear |
| [sgl-router/sgl-kv-indexer/src/memory_backend.rs :L26-L50](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/memory_backend.rs#L26-L50) | .rs | Rust declarations: ParentLink, BlockRecord, WorkerRecord, State, WorkerView, PrefixCandidate, FastPathKind, InMemoryKvIndexerBackend, new, read_state |
| [sgl-router/sgl-kv-indexer/src/service.rs :L50-L74](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/service.rs#L50-L74) | .rs | Rust declarations: KvIndexerBackend, apply_external_kv_batch, match_external_kv, collect_worker_prefix_inputs, match_external_kv_prefix, get_external_kv_hit_counts, apply_external_kv_batch,… |
| [sgl-router/sgl-kv-indexer/src/shutdown.rs :L13-L37](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/src/shutdown.rs#L13-L37) | .rs | Rust declarations: shutdown_signal |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
