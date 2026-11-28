# SGLang router: benches

**Scope:** sgl-router/benches · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/benches/policy_select.rs :L17-L41](../../../../OSS/sglang/sgl-router/benches/policy_select.rs#L17-L41) | .rs | Rust declarations: workers, bench_policy, bench_round_robin, bench_random, bench_power_of_two |
| [sgl-router/benches/tree_lookup.rs :L36-L60](../../../../OSS/sglang/sgl-router/benches/tree_lookup.rs#L36-L60) | .rs | Rust declarations: build_tree, bench_insert, bench_insert_continuation, bench_match_prefix, WriterShape, label, bench_contended_match, bench_contended_match_with, StopOnDrop, drop |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
