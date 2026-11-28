# Registered tests: core

**Scope:** test/registered/core · **Tracked files:** 15 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 15 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/core/test_basic_sanity.py :L32-L56](../../../../OSS/sglang/test/registered/core/test_basic_sanity.py#L32-L56) | .py | doc: Stage-a basic sanity: small-but-broad server coverage that downstream defines: TestBasicSanity |
| [test/registered/core/test_basic_sanity_dflash.py :L30-L54](../../../../OSS/sglang/test/registered/core/test_basic_sanity_dflash.py#L30-L54) | .py | doc: Stage-a basic sanity with DFLASH spec decoding enabled. Mirrors defines: TestBasicSanityDFlash |
| [test/registered/core/test_basic_sanity_dspark.py :L38-L62](../../../../OSS/sglang/test/registered/core/test_basic_sanity_dspark.py#L38-L62) | .py | defines: _DSparkSanityMixin, TestBasicSanityDSpark |
| [test/registered/core/test_basic_sanity_eagle3.py :L33-L57](../../../../OSS/sglang/test/registered/core/test_basic_sanity_eagle3.py#L33-L57) | .py | doc: Stage-a basic sanity with EAGLE3 spec decoding enabled. Mirrors defines: TestBasicSanityEagle3 |
| [test/registered/core/test_engine_child_pids.py :L27-L51](../../../../OSS/sglang/test/registered/core/test_engine_child_pids.py#L27-L51) | .py | doc: Unit tests for Engine.get_all_child_pids(). defines: TestEngineChildPids |
| [test/registered/core/test_gated_launch.py :L26-L50](../../../../OSS/sglang/test/registered/core/test_gated_launch.py#L26-L50) | .py | defines: TestGatedLaunch |
| [test/registered/core/test_hidden_states.py :L21-L45](../../../../OSS/sglang/test/registered/core/test_hidden_states.py#L21-L45) | .py | defines: TestHiddenState |
| [test/registered/core/test_no_extra_forked_cuda_context.py :L21-L45](../../../../OSS/sglang/test/registered/core/test_no_extra_forked_cuda_context.py#L21-L45) | .py | defines: TestTPServerGPUProcesses |
| [test/registered/core/test_request_queue_validation.py :L24-L48](../../../../OSS/sglang/test/registered/core/test_request_queue_validation.py#L24-L48) | .py | defines: TestMaxQueuedRequests |
| [test/registered/core/test_rust_server_graceful_shutdown.py :L34-L58](../../../../OSS/sglang/test/registered/core/test_rust_server_graceful_shutdown.py#L34-L58) | .py | doc: SIGTERM drains the embedded Rust server (``SGLANG_RUST_SERVER=1``) as it defines: TestRustServerGracefulShutdown |
| [test/registered/core/test_rust_server_multi_node.py :L46-L70](../../../../OSS/sglang/test/registered/core/test_rust_server_multi_node.py#L46-L70) | .py | doc: The embedded Rust server in a two-node engine, both nodes on one host. defines: TwoNodeRustServerGang, _stream_generate, TestRustServerMultiNode, TestRustServerMultiNodeLifecycle |
| [test/registered/core/test_rust_server_startup.py :L27-L51](../../../../OSS/sglang/test/registered/core/test_rust_server_startup.py#L27-L51) | .py | doc: A failed startup warmup takes the server down, in Rust-server mode defines: TestRustServerStartupWarmupFailure |
| [test/registered/core/test_srt_empty_deps.py :L34-L58](../../../../OSS/sglang/test/registered/core/test_srt_empty_deps.py#L34-L58) | .py | doc: Test that runtime_base in pyproject_other.toml remains torch-free. defines: _parse_runtime_base, test_runtime_base_no_torch_deps, test_runtime_base_not_empty |
| [test/registered/core/test_srt_endpoint.py :L40-L64](../../../../OSS/sglang/test/registered/core/test_srt_endpoint.py#L40-L64) | .py | doc: python3 -m unittest test_srt_endpoint.TestSRTEndpoint.test_simple_decode defines: TestSRTEndpoint, TestTokenizeDetokenize, TestRustServerEndpoint |
| [test/registered/core/test_srt_engine.py :L27-L51](../../../../OSS/sglang/test/registered/core/test_srt_engine.py#L27-L51) | .py | doc: Usage: defines: TestSRTEngine |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
