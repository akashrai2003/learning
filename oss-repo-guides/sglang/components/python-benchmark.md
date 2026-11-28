# Python package: benchmark

**Scope:** python/sglang/benchmark · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Request generation and metrics tools; identify which latency/throughput boundary each benchmark reports.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/benchmark/__init__.py](../../../../OSS/sglang/python/sglang/benchmark/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/benchmark/bench_utils.py :L7-L23](../../../../OSS/sglang/python/sglang/benchmark/bench_utils.py#L7-L23) | .py | doc: Triton do_bench/do_bench_cudagraph compatible wrapper using flashinfer.testing.bench_gpu_time. defines: run_bench |
| [python/sglang/benchmark/deepseek_utils.py :L9-L33](../../../../OSS/sglang/python/sglang/benchmark/deepseek_utils.py#L9-L33) | .py | doc: Shared DeepSeek-V3 benchmark shapes and FP8 input preparation. defines: per_token_cast_to_fp8, per_block_cast_to_fp8, get_weight_shapes |
| [python/sglang/benchmark/dspark_sps_profiler.py :L26-L50](../../../../OSS/sglang/python/sglang/benchmark/dspark_sps_profiler.py#L26-L50) | .py | defines: _load_module_by_path, SpsRow, ServerContext, RoundSettings, LoadInfo, RoundOutcome, out_paths, run_profile … |
| [python/sglang/benchmark/dspark_sts_fit.py :L21-L45](../../../../OSS/sglang/python/sglang/benchmark/dspark_sts_fit.py#L21-L45) | .py | defines: default_temperature_grid, expected_calibration_error, fit_sts_temperatures, load_collected_shards, fit, main |
| [python/sglang/benchmark/endpoint.py :L29-L53](../../../../OSS/sglang/python/sglang/benchmark/endpoint.py#L29-L53) | .py | doc: Connection target for HTTP benchmark scripts. defines: server_is_up, _launch_server_target, launch_or_reuse_server, BenchEndpoint, acquire_endpoint |
| [python/sglang/benchmark/goodput.py :L15-L39](../../../../OSS/sglang/python/sglang/benchmark/goodput.py#L15-L39) | .py | doc: Goodput for the serving benchmark: the requests that met every given latency SLO. defines: GoodputMetrics, calculate_goodput, print_goodput |
| [python/sglang/benchmark/offline_throughput.py :L40-L64](../../../../OSS/sglang/python/sglang/benchmark/offline_throughput.py#L40-L64) | .py | doc: Benchmark the throughput in the offline mode. defines: BenchArgs, throughput_test_once, monitor_trace_file, _create_ray_engine_backend, throughput_test, cli_main |
| [python/sglang/benchmark/one_batch.py :L117-L141](../../../../OSS/sglang/python/sglang/benchmark/one_batch.py#L117-L141) | .py | doc: Benchmark the latency of running a single static batch without a server. defines: _init_process_global_configs, start_profile, stop_profile, BenchArgs, load_model, prepare_inputs_for_c… |
| [python/sglang/benchmark/one_batch_server.py :L61-L85](../../../../OSS/sglang/python/sglang/benchmark/one_batch_server.py#L61-L85) | .py | doc: Benchmark the latency of running a single batch with a server. defines: get_cache_tokens_from_metrics, _read_cache_tokens, calculate_cache_hit_rate, _get_cache_tokens_once_counted, Ben… |
| [python/sglang/benchmark/rust_client.py :L116-L140](../../../../OSS/sglang/python/sglang/benchmark/rust_client.py#L116-L140) | .py | doc: Run the benchmark through the Rust client (``sglang-bench``). defines: UnsupportedByRustClient, check_supported, build_config, _as_headers, _extension, run_rust_benchmark, main |
| [python/sglang/benchmark/serving.py :L72-L96](../../../../OSS/sglang/python/sglang/benchmark/serving.py#L72-L96) | .py | doc: Benchmark online serving with dynamic requests. defines: _create_bench_client_session, RequestFuncInput, RequestFuncOutput, get_auth_headers, get_request_headers, _combine_openai_chat_… |
| [python/sglang/benchmark/steady_state.py :L16-L40](../../../../OSS/sglang/python/sglang/benchmark/steady_state.py#L16-L40) | .py | doc: Steady-state metrics for online serving benchmarks. defines: RequestOutput, InputRequest, Tokenizer, SteadyStateWindow, SteadyStateMetrics, find_steady_state_window, _token_timestamps,… |
| [python/sglang/benchmark/steady_state_serving.py :L31-L55](../../../../OSS/sglang/python/sglang/benchmark/steady_state_serving.py#L31-L55) | .py | doc: Dedicated serving benchmark entry point with steady-state reporting. defines: _print_metrics, _append_metrics, _run_with_capture, run_steady_state_benchmark, _custom_parser, cli_main |
| [python/sglang/benchmark/stream_metrics.py :L17-L41](../../../../OSS/sglang/python/sglang/benchmark/stream_metrics.py#L17-L41) | .py | doc: Early-stop-aware accounting for one-batch streaming benchmarks. defines: SteadyStateWindow, validate_finish_reason, _Boundary, BatchStreamRecorder |
| [python/sglang/benchmark/utils.py :L23-L47](../../../../OSS/sglang/python/sglang/benchmark/utils.py#L23-L47) | .py | defines: remove_prefix, remove_suffix, parse_custom_headers, dp_listener_urls, get_model, get_tokenizer, get_processor, download_and_cache_hf_file … |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
