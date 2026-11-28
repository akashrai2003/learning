# JIT kernels: benchmark

**Scope:** python/sglang/kernels/jit/benchmark · **Tracked files:** 9 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 9 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/benchmark/marker/__init__.py :L1-L18](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/__init__.py#L1-L18) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/jit/benchmark/marker/case.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/case.py#L16-L40) | .py | doc: What a benchmark runs: one `Case` per (parameter row, line), planned before any run. defines: Tolerance, BenchInfo, Case, CaseResult, canonical_value, check_canonical, make_case_id, ma… |
| [python/sglang/kernels/jit/benchmark/marker/config.py :L1-L14](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/config.py#L1-L14) | .py | doc: Benchmark settings, read once from the environment at import. |
| [python/sglang/kernels/jit/benchmark/marker/harness.py :L38-L62](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/harness.py#L38-L62) | .py | defines: _Axis, Benchmark, benchmark, parametrize, range |
| [python/sglang/kernels/jit/benchmark/marker/record.py :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/record.py#L36-L60) | .py | doc: JSONL records of benchmark cases, one per case result. defines: Metrics, GPUState, EnvInfo, RunInfo, BenchRecord, RecordReporter, make_record, make_metrics … |
| [python/sglang/kernels/jit/benchmark/marker/reporter.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/reporter.py#L13-L37) | .py | doc: Where planned cases and their results go: the printed table, the JSONL records, ... defines: Reporter, make_reporters, _Table, TableReporter, _or_nan |
| [python/sglang/kernels/jit/benchmark/marker/result.py :L6-L29](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/result.py#L6-L29) | .py | defines: BenchSkip, skip, BenchResult |
| [python/sglang/kernels/jit/benchmark/marker/timing.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/marker/timing.py#L28-L52) | .py | defines: _get_benchmark_stream, _clone_strided, _clone_recursive, _get_nbytes_recursive, _process_metrics, _L2FlushBuffer, _calculate_rotation_count, _do_bench_internal_graph … |
| [python/sglang/kernels/jit/benchmark/utils.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/jit/benchmark/utils.py#L12-L36) | .py | doc: Common utilities for jit_kernel benchmark files. defines: multigpu_bench_main, create_empty, create_random, get_benchmark_range, run_benchmark, run_benchmark_no_cudagraph |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
