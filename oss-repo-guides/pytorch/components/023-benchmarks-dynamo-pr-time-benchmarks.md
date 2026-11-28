# Component 023: benchmarks/dynamo / pr_time_benchmarks

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 28 · **Common types:** `.py` 23, `.csv` 3, `.md` 1, `.sh` 1

## Responsibility and collaboration

Benchmark files define workloads and measurement boundaries; they support performance decisions but do not prove a speedup unless workload, warm-up, synchronization, compilation and correctness are controlled.

**Exact scope:** `benchmarks/dynamo/pr_time_benchmarks`, `benchmarks/dynamo/pr_time_benchmarks/benchmarks`, `benchmarks/dynamo/pr_time_benchmarks/test_check_result`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Benchmark evidence flow:** Treat these programs as measurement pipelines: workload/model and input setup → warm-up/compile/autotune → synchronization and measurement → correctness/performance result. Identify which path includes Python/framework overhead and which isolates kernels. A benchmark is evidence for a workload and environment, not a correctness oracle; pair it with the implementation and behavior tests in the neighboring component guides.

**Scope-specific walk:** PR-time benchmarks are designed for change-sensitive runtime checks. Trace the shell runner and benchmark implementation into result collection/comparison; preserve stable inputs, timeout behavior and output schema so CI can compare revisions reproducibly.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [022](../components/022-benchmarks-dynamo-direct-files-ci-expected-accuracy-genai-layers-microbe.md), [074](../components/074-test-inductor-direct-files-cpp-extension-backends.md), [079](../components/079-tools-stats-test-testing-torchtlx-more.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`benchmarks/dynamo/pr_time_benchmarks/check_results.py` — main](<../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/check_results.py#L54>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/benchmarks/dynamo/pr_time_benchmarks/check_results.py#L54)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`benchmarks/dynamo/pr_time_benchmarks/README.md`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/README.md) | Documentation: Instructions on how to make a new compile time benchmark; opening: 1. Make a new benchmark file in /benchmarks/dynamo/pr_time_benchmarks/benchmarks/ eg. (PyTorch repository reference in source file)… |
| [`benchmarks/dynamo/pr_time_benchmarks/__init__.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/__init__.py) | Python module |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmark_runner.sh`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmark_runner.sh) | .sh text/data; first record: if [ $# -eq 0 ] |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/add_loop.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/add_loop.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/aotdispatcher.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/aotdispatcher.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/aotdispatcher_partitioner.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/aotdispatcher_partitioner.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/aotdispatcher_partitioner2.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/aotdispatcher_partitioner2.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/autograd_function.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/autograd_function.py) | Python module; top-level: _OUTPUTS, NoSave, Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/basic_modules_benchmarks.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/basic_modules_benchmarks.py) | Python module; top-level: ListOfLinears, Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/benchmark_base.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/benchmark_base.py) | Python module; top-level: log_to_scuba, BenchmarkBase |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/diffusion_dit.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/diffusion_dit.py) | Python module; top-level: DIM, NUM_HEADS, MLP_RATIO, NUM_BLOCKS, IMAGE_TOKENS, TEXT_TOKENS, DYNAMIC_IMAGE_TOKENS |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/disable_overhead.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/disable_overhead.py) | Python module; top-level: _trivial, Benchmark, _benchmarks, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/dtensor.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/dtensor.py) | Python module; top-level: BenchmarkDTensorDispatch, BenchmarkDetach, BenchmarkToFromLocal, BenchmarkCollectives, BenchmarkAddBackward, BenchmarkInplace, BenchmarkView |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/dynamo_inline.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/dynamo_inline.py) | Python module; top-level: fn, fn1, fn2, fn3, fn4, fn5, fn6 |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/float_args.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/float_args.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/mm_loop.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/mm_loop.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/nested_module.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/nested_module.py) | Python module; top-level: NestedModule, Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/nn_module_guard_eval.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/nn_module_guard_eval.py) | Python module; top-level: Shared, GuardEvalLayer, RepeatedModules, Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/runtime_overhead.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/runtime_overhead.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/sum_floordiv.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/sum_floordiv.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/symint_sum.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/symint_sum.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/unbind_split_flip_cat.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/unbind_split_flip_cat.py) | Python module; top-level: UnbindSplitFlipCatModel, Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/benchmarks/update_hint_benchmark.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/benchmarks/update_hint_benchmark.py) | Python module; top-level: Benchmark, main |
| [`benchmarks/dynamo/pr_time_benchmarks/check_results.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/check_results.py) | Python module; top-level: ExpectedFileEntry, ResultFileEntry, replace_with_zeros, main |
| [`benchmarks/dynamo/pr_time_benchmarks/expected_results.csv`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/expected_results.csv) | .csv text/data; first record: add_loop_eager,compile_time_instruction_count,2994000000,0.1 |
| [`benchmarks/dynamo/pr_time_benchmarks/log_benchmarking_time.py`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/log_benchmarking_time.py) | Python module; top-level: main |
| [`benchmarks/dynamo/pr_time_benchmarks/test_check_result/expected_test.csv`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/test_check_result/expected_test.csv) | .csv text/data; first record: a, instruction count, 11011111111, 0.01 |
| [`benchmarks/dynamo/pr_time_benchmarks/test_check_result/result_test.csv`](../../../../OSS/pytorch/benchmarks/dynamo/pr_time_benchmarks/test_check_result/result_test.csv) | .csv text/data; first record: a, instruction count, 9011111111 |

</details>
