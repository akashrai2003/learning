# SGLang router: src/discovery

**Scope:** sgl-router/src/discovery · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/discovery/k8s.rs :L18-L42](../../../../OSS/sglang/sgl-router/src/discovery/k8s.rs#L18-L42) | .rs | Rust declarations: peers, classify_mode, labels_match_selector, version_group, extract_workers, endpoint_ready, slice_key, emit_diff, process_events, workers_for_slice |
| [sgl-router/src/discovery/k8s/peers.rs :L28-L52](../../../../OSS/sglang/sgl-router/src/discovery/k8s/peers.rs#L28-L52) | .rs | Rust declarations: AddressFamily, as_str, peer_address_family, SelfIdentity, env_non_empty, from_env, is_unknown, matches_endpoint, PeerAddr, PeerFilter |
| [sgl-router/src/discovery/mod.rs :L3-L27](../../../../OSS/sglang/sgl-router/src/discovery/mod.rs#L3-L27) | .rs | Rust declarations: k8s, static_urls, types, spawn_discovery |
| [sgl-router/src/discovery/static_urls.rs :L34-L58](../../../../OSS/sglang/sgl-router/src/discovery/static_urls.rs#L34-L58) | .rs | Rust declarations: spawn, tests, exits_when_receiver_dropped, stays_alive_after_fanout_until_receiver_dropped |
| [sgl-router/src/discovery/types.rs :L10-L34](../../../../OSS/sglang/sgl-router/src/discovery/types.rs#L10-L34) | .rs | Rust declarations: WorkerId, fmt, ModelId, fmt, WorkerMode, WorkerSpec, DiscoveryEvent, tests, worker_spec_serde_round_trip, worker_spec_with_bootstrap_port_round_trip |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
