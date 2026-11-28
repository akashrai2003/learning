# Registered tests: unit/bench

**Scope:** test/registered/unit/bench · **Tracked files:** 10 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/bench/test_bench_serving_benchmark.py :L25-L49](../../../../OSS/sglang/test/registered/unit/bench/test_bench_serving_benchmark.py#L25-L49) | .py | doc: Regression tests for bench_serving's benchmark() run, against a stub server. defines: _ServerHandler, _Tokenizer, _BenchmarkRunTestCase, TestBenchServingTraceTimestamps, TestBenchServi… |
| [test/registered/unit/bench/test_bench_serving_goodput.py :L16-L40](../../../../OSS/sglang/test/registered/unit/bench/test_bench_serving_goodput.py#L16-L40) | .py | doc: Unit tests for the goodput bench_serving reports under --goodput. defines: _output, TestBenchServingGoodput |
| [test/registered/unit/bench/test_bench_serving_prompt_len.py :L25-L49](../../../../OSS/sglang/test/registered/unit/bench/test_bench_serving_prompt_len.py#L25-L49) | .py | doc: Unit tests for the per-request prompt length bench_serving records. defines: _ChatHandler, TestBenchServingPromptLen |
| [test/registered/unit/bench/test_bench_serving_request_rate.py :L16-L40](../../../../OSS/sglang/test/registered/unit/bench/test_bench_serving_request_rate.py#L16-L40) | .py | defines: TestBenchServingRequestRate |
| [test/registered/unit/bench/test_benchmark_endpoint.py :L14-L38](../../../../OSS/sglang/test/registered/unit/bench/test_benchmark_endpoint.py#L14-L38) | .py | doc: Unit tests for sglang/benchmark/endpoint.py defines: _noop_launch_server, _StubServerArgs, TestLaunchOrReuseServer |
| [test/registered/unit/bench/test_benchmark_modelscope.py :L20-L44](../../../../OSS/sglang/test/registered/unit/bench/test_benchmark_modelscope.py#L20-L44) | .py | doc: Regression tests for the SGLANG_USE_MODELSCOPE switch in the benchmark clients. defines: _fake_modelscope, _ReachedServerArgs, _stop_at_server_args, TestBenchmarkModelScopeSwitch |
| [test/registered/unit/bench/test_mixed_prefix_gsm8k.py :L17-L41](../../../../OSS/sglang/test/registered/unit/bench/test_mixed_prefix_gsm8k.py#L17-L41) | .py | defines: _write_synthetic_dataset, TestMixedPrefixGSM8KEval |
| [test/registered/unit/bench/test_one_batch_dp_listeners.py :L26-L50](../../../../OSS/sglang/test/registered/unit/bench/test_one_batch_dp_listeners.py#L26-L50) | .py | doc: Unit tests for spreading a one-batch /generate over per-DP-rank listeners. defines: _Counters, _FakeListener, _IndexRecorder, _server_info, TestDpListenerSplit |
| [test/registered/unit/bench/test_one_batch_inputs.py :L20-L44](../../../../OSS/sglang/test/registered/unit/bench/test_one_batch_inputs.py#L20-L44) | .py | doc: Regression tests for the requests the one-batch benchmark builds. defines: _Tokenizer, TestOneBatchRequestTokenBudget |
| [test/registered/unit/bench/test_one_batch_ragged_capacity.py :L12-L36](../../../../OSS/sglang/test/registered/unit/bench/test_one_batch_ragged_capacity.py#L12-L36) | .py | doc: Unit tests for the one-batch KV-capacity skip with ragged --input-len-list batches. defines: TestRaggedTokenCapacity |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
