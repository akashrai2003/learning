# SGLang router: src/workers

**Scope:** sgl-router/src/workers · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/workers/control.rs :L18-L42](../../../../OSS/sglang/sgl-router/src/workers/control.rs#L18-L42) | .rs | Rust declarations: WorkerSource, ExternalWorkerSource, from, WorkerInput, into_spec, WorkerControlKind, as_str, OperationState, is_in_progress, OperationView |
| [sgl-router/src/workers/decode_gate.rs :L11-L35](../../../../OSS/sglang/sgl-router/src/workers/decode_gate.rs#L11-L35) | .rs | Rust declarations: DecodeGate, new, is_enabled, admit, DecodeSlot, release |
| [sgl-router/src/workers/introspect.rs :L58-L82](../../../../OSS/sglang/sgl-router/src/workers/introspect.rs#L58-L82) | .rs | Rust declarations: ServerInfo, DisaggregationRole, worker_client, WorkerIntrospector, new, with_client, fetch, fetch_with_retry, resolve_disaggregation_role, resolve_event_config |
| [sgl-router/src/workers/manager.rs :L36-L60](../../../../OSS/sglang/sgl-router/src/workers/manager.rs#L36-L60) | .rs | Rust declarations: PendingRegistration, cb_config_for_spec, dials_cleartext, resolve_protocol, run, run_with_config, run_with_config_and_control, run_with_introspector, run_with_introspecto… |
| [sgl-router/src/workers/mod.rs :L3-L16](../../../../OSS/sglang/sgl-router/src/workers/mod.rs#L3-L16) | .rs | Rust declarations: control, decode_gate, introspect, manager, registry, worker |
| [sgl-router/src/workers/registry.rs :L13-L37](../../../../OSS/sglang/sgl-router/src/workers/registry.rs#L13-L37) | .rs | Rust declarations: AddWorkerError, WorkerRegistry, add, add_with_cb, remove, remove_locked, workers_for, healthy_workers_for, workers_for_mode, len |
| [sgl-router/src/workers/worker.rs :L28-L52](../../../../OSS/sglang/sgl-router/src/workers/worker.rs#L28-L52) | .rs | Rust declarations: WireProtocol, EngineProfile, from, grpc_client, DpRankGuard, drop, parse_bootstrap_host, SlotRegistry, new, claim |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
