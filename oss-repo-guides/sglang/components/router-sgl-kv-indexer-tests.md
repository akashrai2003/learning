# SGLang router: sgl-kv-indexer/tests

**Scope:** sgl-router/sgl-kv-indexer/tests · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/sgl-kv-indexer/tests/common/id.rs :L5-L11](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/tests/common/id.rs#L5-L11) | .rs | Rust declarations: nanos |
| [sgl-router/sgl-kv-indexer/tests/common/kv.rs :L7-L31](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/tests/common/kv.rs#L7-L31) | .rs | Rust declarations: hbm, dram, action, action_with_parent, component_report, component_report_with_parent, apply_request |
| [sgl-router/sgl-kv-indexer/tests/common/net.rs :L8-L13](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/tests/common/net.rs#L8-L13) | .rs | Rust declarations: free_addr |
| [sgl-router/sgl-kv-indexer/tests/grpc_contract.rs :L8-L32](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/tests/grpc_contract.rs#L8-L32) | .rs | Rust declarations: test_id, test_kv, test_net, start_backend, BlockingPrefixBackend, apply_external_kv_batch, match_external_kv, match_external_kv_prefix, get_external_kv_hit_counts, start_… |
| [sgl-router/sgl-kv-indexer/tests/memory_integration.rs :L7-L31](../../../../OSS/sglang/sgl-router/sgl-kv-indexer/tests/memory_integration.rs#L7-L31) | .rs | Rust declarations: test_kv, backend, match_req, tiers_for, DefaultViaMemory, apply_external_kv_batch, match_external_kv, collect_worker_prefix_inputs, get_external_kv_hit_counts, shared_sta… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
