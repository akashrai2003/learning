# Registered tests: kernels/benchmark/kv canary

**Scope:** test/registered/kernels/benchmark/kv_canary · **Tracked files:** 5 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/kv_canary/bench_canary_info.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/benchmark/kv_canary/bench_canary_info.py#L33-L57) | .py | defines: _build_inputs, _working_set_bytes, _num_copies, benchmark |
| [test/registered/kernels/benchmark/kv_canary/bench_plan.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/benchmark/kv_canary/bench_plan.py#L38-L62) | .py | defines: _TotalTokensBenchCase, _build_total_tokens_cases, _PoolCapacityBenchCase, _build_pool_capacity_cases, _cases_to_matrix_x_vals, _build_plan_inputs, _make_plan_callable, benchmark_ma… |
| [test/registered/kernels/benchmark/kv_canary/bench_scatter_req_token_ids.py :L33-L57](../../../../OSS/sglang/test/registered/kernels/benchmark/kv_canary/bench_scatter_req_token_ids.py#L33-L57) | .py | defines: _BenchCase, _build_cases, _build_inputs, benchmark |
| [test/registered/kernels/benchmark/kv_canary/bench_verify.py :L63-L87](../../../../OSS/sglang/test/registered/kernels/benchmark/kv_canary/bench_verify.py#L63-L87) | .py | defines: _verify_entry_count, _verify_num_slots, _build_verify_inputs, _build_context, benchmark, benchmark_kernel_kind |
| [test/registered/kernels/benchmark/kv_canary/bench_write.py :L64-L88](../../../../OSS/sglang/test/registered/kernels/benchmark/kv_canary/bench_write.py#L64-L88) | .py | defines: _write_entry_count, _write_num_slots, _build_write_inputs, _build_context, benchmark, benchmark_kernel_kind |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
