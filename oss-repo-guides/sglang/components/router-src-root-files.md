# SGLang router: src/root-files

**Scope:** sgl-router/src/root-files · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/buckets_reorg.rs :L32-L56](../../../../OSS/sglang/sgl-router/src/buckets_reorg.rs#L32-L56) | .rs | Rust declarations: TokenLimits, fits, EngineGroup, new, pick, members, candidates, pick_from, BucketGroups, BucketRequest |
| [sgl-router/src/lib.rs :L7-L20](../../../../OSS/sglang/sgl-router/src/lib.rs#L7-L20) | .rs | Rust declarations: buckets_reorg, config, discovery, health, off_worker, policies, policies_reorg, protocol, proxy, server |
| [sgl-router/src/main.rs :L58-L82](../../../../OSS/sglang/sgl-router/src/main.rs#L58-L82) | .rs | Rust declarations: main, init_tracing, install_fips_crypto_provider, install_signal_handlers, log_startup, create_external_kv_indexer_client, prefix_index_config, start_engine_state_monitor… |
| [sgl-router/src/off_worker.rs :L21-L45](../../../../OSS/sglang/sgl-router/src/off_worker.rs#L21-L45) | .rs | Rust declarations: run, run_for_body, test_support, slow_template_dir, slow_chat_body, time_beside_a_timer, tests, blocking_work_leaves_the_runtime_serving, a_current_thread_runtime_runs_th… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
