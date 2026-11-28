# benchmark: prefill only

**Scope:** benchmark/prefill_only · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/prefill_only/bench_embeddings.py :L81-L105](../../../../OSS/sglang/benchmark/prefill_only/bench_embeddings.py#L81-L105) | .py | doc: SGLang Embeddings Benchmark Script defines: build_embeddings_request, validate_embeddings_response, build_warmup_embeddings_request, run_benchmark, main |
| [benchmark/prefill_only/bench_rerank.py :L38-L62](../../../../OSS/sglang/benchmark/prefill_only/bench_rerank.py#L38-L62) | .py | doc: SGLang Rerank Benchmark Script defines: build_payload, validate_response, run_requests, benchmark, parse_args |
| [benchmark/prefill_only/bench_score.py :L65-L89](../../../../OSS/sglang/benchmark/prefill_only/bench_score.py#L65-L89) | .py | doc: SGLang Scoring Benchmark Script defines: create_score_request_builder, validate_score_response, build_warmup_score_request, run_benchmark, main |
| [benchmark/prefill_only/bench_setwise_score.py :L41-L65](../../../../OSS/sglang/benchmark/prefill_only/bench_setwise_score.py#L41-L65) | .py | doc: Engine benchmark for setwise (multi-position) scoring. defines: parse_args, _random_content, _build_setwise_request, _percentile, _run_set_size, _print_table, main |
| [benchmark/prefill_only/util.py :L22-L46](../../../../OSS/sglang/benchmark/prefill_only/util.py#L22-L46) | .py | doc: Common utilities for SGLang benchmark scripts. defines: BenchmarkConfig, generate_text_with_token_count, setup_profiler, prepare_all_requests_parallel, sleep_with_distribution, build_h… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
