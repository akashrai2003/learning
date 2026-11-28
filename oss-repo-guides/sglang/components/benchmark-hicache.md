# benchmark: hicache

**Scope:** benchmark/hicache · **Tracked files:** 14 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/hicache/README.md :L1-L25](../../../../OSS/sglang/benchmark/hicache/README.md#L1-L25) | .md | Headings: Run synthetic multi-turn benchmark; SGLang server with radix cache disabled; SGLang server with radix cache on and first-come-first-serve policy; The default SGLang server with ra… |
| [benchmark/hicache/bench_buffer_mode.py :L42-L66](../../../../OSS/sglang/benchmark/hicache/bench_buffer_mode.py#L42-L66) | .py | doc: Benchmark driver for HiCache buffer_only mode. defines: parse_args, scrape_metrics, Server, run_multiturn, _gen_token_prompt, run_longctx, main |
| [benchmark/hicache/bench_hicache_write_back.py :L37-L61](../../../../OSS/sglang/benchmark/hicache/bench_hicache_write_back.py#L37-L61) | .py | defines: BenchRow, _make_page_starts, _make_token_indices, _to_gib_per_s, _bench, _validate_mha_correctness, _validate_mla_correctness, _bench_mha … |
| [benchmark/hicache/bench_host_memory_migration.py :L42-L66](../../../../OSS/sglang/benchmark/hicache/bench_host_memory_migration.py#L42-L66) | .py | doc: Reproduce ROCm HiCache USERPTR eviction stalls on an otherwise idle NUMA host. defines: memory_nodes, evicted_ms, PageMover, main |
| [benchmark/hicache/bench_long_context.py :L19-L43](../../../../OSS/sglang/benchmark/hicache/bench_long_context.py#L19-L43) | .py | defines: ContextWorkloadGenerator |
| [benchmark/hicache/bench_mix.py :L28-L52](../../../../OSS/sglang/benchmark/hicache/bench_mix.py#L28-L52) | .py | defines: write_debug_log, parse_args, load_config, UserData, synchronized, UserGenerator, gen_payload, async_request_sglang_generate … |
| [benchmark/hicache/bench_mix.sh :L1-L25](../../../../OSS/sglang/benchmark/hicache/bench_mix.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [benchmark/hicache/bench_multiturn.py :L26-L50](../../../../OSS/sglang/benchmark/hicache/bench_multiturn.py#L26-L50) | .py | defines: parse_json_object, parse_args, log_to_jsonl_file, ReadyQueue, WorkloadGenerator |
| [benchmark/hicache/bench_serving.py :L46-L70](../../../../OSS/sglang/benchmark/hicache/bench_serving.py#L46-L70) | .py | doc: Benchmark online serving with dynamic requests. defines: RequestFuncInput, RequestFuncOutput, async_request_openai_completions, async_request_profile, BenchmarkMetrics, get_requests, c… |
| [benchmark/hicache/bench_warm_cache.py :L44-L68](../../../../OSS/sglang/benchmark/hicache/bench_warm_cache.py#L44-L68) | .py | doc: Benchmark warm-cache serving with exact shared-prefix control. defines: RequestFuncOutput, BenchmarkMetrics, _create_bench_client_session, async_request_sglang_generate, run_batch, flu… |
| [benchmark/hicache/data_processing.py :L37-L61](../../../../OSS/sglang/benchmark/hicache/data_processing.py#L37-L61) | .py | defines: common_filter_chat, sample_sharegpt_requests, sample_ultrachat_requests, sample_loogle_requests, sample_nextqa_requests, sample_random_requests, sample_generated_shared_prefix_requ… |
| [benchmark/hicache/download.sh :L1-L25](../../../../OSS/sglang/benchmark/hicache/download.sh#L1-L25) | .sh | .sh file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [benchmark/hicache/nextqa.py :L9-L33](../../../../OSS/sglang/benchmark/hicache/nextqa.py#L9-L33) | .py | defines: find_video_files, video_frames, Video, VideoPrompt, VideoLoader, VideoFileLoader, NExTQALoader |
| [benchmark/hicache/perf.py :L8-L32](../../../../OSS/sglang/benchmark/hicache/perf.py#L8-L32) | .py | defines: jit_hicache_impl, ref_hicache_impl, HicacheBenchArgs, perf, test_hicache_kernel, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
