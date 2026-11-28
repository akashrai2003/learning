# SGLang router: src/policies reorg

**Scope:** sgl-router/src/policies_reorg · **Tracked files:** 7 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/policies_reorg/admission.rs :L18-L42](../../../../OSS/sglang/sgl-router/src/policies_reorg/admission.rs#L18-L42) | .rs | Rust declarations: Decision, EngineMetrics, observe, EngineAdmission, check, partition_admitted, AdmissionLimits, validate, or, check |
| [sgl-router/src/policies_reorg/affinity.rs :L12-L36](../../../../OSS/sglang/sgl-router/src/policies_reorg/affinity.rs#L12-L36) | .rs | Rust declarations: choose, prefer_alternative |
| [sgl-router/src/policies_reorg/cache_aware.rs :L32-L56](../../../../OSS/sglang/sgl-router/src/policies_reorg/cache_aware.rs#L32-L56) | .rs | Rust declarations: Signal, Lookup, CacheSource, fmt, lookup, PrefixMemo, fmt, local_signal, cell, Candidate |
| [sgl-router/src/policies_reorg/factory.rs :L35-L59](../../../../OSS/sglang/sgl-router/src/policies_reorg/factory.rs#L35-L59) | .rs | Rust declarations: BucketsConfig, BucketSpec, GroupSpec, AffinitySpec, validate, or, default_buckets, validate, build_resolver, local_prefix_provider |
| [sgl-router/src/policies_reorg/mod.rs :L6-L30](../../../../OSS/sglang/sgl-router/src/policies_reorg/mod.rs#L6-L30) | .rs | Rust declarations: admission, affinity, cache_aware, factory, power_of_two, session_aware, PickRequest, new, Pick, Rejection |
| [sgl-router/src/policies_reorg/power_of_two.rs :L21-L45](../../../../OSS/sglang/sgl-router/src/policies_reorg/power_of_two.rs#L21-L45) | .rs | Rust declarations: PowerOfTwoPolicy, new, pick |
| [sgl-router/src/policies_reorg/session_aware.rs :L27-L51](../../../../OSS/sglang/sgl-router/src/policies_reorg/session_aware.rs#L27-L51) | .rs | Rust declarations: SessionAwarePolicy, new, assignment_key, check, pick, fallback |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
