# Registered tests: bench fn

**Scope:** test/registered/bench_fn · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/bench_fn/test_bench_serving_reasoning_stream.py :L32-L56](../../../../OSS/sglang/test/registered/bench_fn/test_bench_serving_reasoning_stream.py#L32-L56) | .py | doc: Unit tests for bench_serving streaming with reasoning chunks. defines: _free_port, _SSEHandler, _JSONHandler, _make_chunk, _make_response, _StrictStringTokenizer, TestBenchServingReaso… |
| [test/registered/bench_fn/test_benchmark_datasets_api.py :L93-L117](../../../../OSS/sglang/test/registered/bench_fn/test_benchmark_datasets_api.py#L93-L117) | .py | defines: _bench_serving_cli_results, _DummyTokenTensor, create_lightweight_tokenizer, TestEmbeddingBenchmarkBackends, TestBenchmarkCacheFlush, DummyProcessor, KimiK3Processor, _FakeMMMUData… |
| [test/registered/bench_fn/test_steady_state_benchmark.py :L19-L43](../../../../OSS/sglang/test/registered/bench_fn/test_steady_state_benchmark.py#L19-L43) | .py | defines: _StringTokenizer, _RequestOutput, _InputRequest, _request, TestSteadyStateMetrics |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
