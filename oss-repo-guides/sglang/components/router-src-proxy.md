# SGLang router: src/proxy

**Scope:** sgl-router/src/proxy · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/proxy/abort.rs :L10-L34](../../../../OSS/sglang/sgl-router/src/proxy/abort.rs#L10-L34) | .rs | Rust declarations: AbortOnDrop, new, disarm, drop |
| [sgl-router/src/proxy/grpc.rs :L27-L51](../../../../OSS/sglang/sgl-router/src/proxy/grpc.rs#L27-L51) | .rs | Rust declarations: Replies, GrpcResponse, is_error_event, response_status, RoutingView, media_count, Error, try_from, Additions, BootstrapFields |
| [sgl-router/src/proxy/mod.rs :L5-L29](../../../../OSS/sglang/sgl-router/src/proxy/mod.rs#L5-L29) | .rs | Rust declarations: abort, grpc, sse, parse_worker_url, BreakerOutcome, record, breaker_outcome, stream_breaker_outcome, Proxy, build_client |
| [sgl-router/src/proxy/sse.rs :L19-L43](../../../../OSS/sglang/sgl-router/src/proxy/sse.rs#L19-L43) | .rs | Rust declarations: StreamEndReason, RouterStreamError, io, fmt, StreamEnd, is_error_event_line, is_error_payload, ErrorEventScanner, feed, scan_native |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
