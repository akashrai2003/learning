# SGLang router: src/config

**Scope:** sgl-router/src/config · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/config/cli.rs :L37-L61](../../../../OSS/sglang/sgl-router/src/config/cli.rs#L37-L61) | .rs | Rust declarations: Cli, ModelArgs, ServerArgs, DiscoveryArgs, RoutingArgs, CacheArgs, AffinityArgs, into_config, into_config, build_circuit_breaker |
| [sgl-router/src/config/gateway_flags.rs :L18-L42](../../../../OSS/sglang/sgl-router/src/config/gateway_flags.rs#L18-L42) | .rs | Rust declarations: Migration, fmt, gateway_only_flags_in, rejection_message, try_parse_rejecting_gateway_flags, tests, parse, sgl_router_flags, each_gateway_only_flag_fails_with_its_migrati… |
| [sgl-router/src/config/mod.rs :L1-L25](../../../../OSS/sglang/sgl-router/src/config/mod.rs#L1-L25) | .rs | Rust declarations: cli, gateway_flags, sampling, types, ShutdownDrainAdvisory, shutdown_drain_advisory, validate, validate_bucket_config, validate_range, tests |
| [sgl-router/src/config/sampling.rs :L19-L43](../../../../OSS/sglang/sgl-router/src/config/sampling.rs#L19-L43) | .rs | Rust declarations: SamplingOverrides, validate, ConflictPolicy, ParamSpec, SamplingField, from_wire_name, parse_sampling_overrides, validate_spec, parse_band, checked_value |
| [sgl-router/src/config/types.rs :L8-L32](../../../../OSS/sglang/sgl-router/src/config/types.rs#L8-L32) | .rs | Rust declarations: Config, ProxyConfig, backoff, default_proxy_request_timeout_secs, default, InflightLoadConfig, default_stale_request_timeout_secs, default, ChatRoutingKind, TokenizerBack… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
