# benchmark: simulator

**Scope:** benchmark/simulator · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/simulator/bench_runner.py :L36-L60](../../../../OSS/sglang/benchmark/simulator/bench_runner.py#L36-L60) | .py | doc: In-process benchmark runner for SGLang Simulator. defines: SGLangBenchmarkRunner |
| [benchmark/simulator/bench_serving.py :L42-L66](../../../../OSS/sglang/benchmark/simulator/bench_serving.py#L42-L66) | .py | doc: SGLang serving benchmark adapter for simulator traffic. defines: _metrics_path, _load_backend_metrics, _DurationReplacingStream, _set_simulation_metadata, simulator_get_request, instal… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
