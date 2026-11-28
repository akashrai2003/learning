# SRT observability

**Scope:** python/sglang/srt/observability · **Tracked files:** 18 · **Revision:** 0d311f2508d8

Metrics, traces and timing expose queue, request, cache and device behavior.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 18 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/observability/cpu_monitor.py :L7-L31](../../../../OSS/sglang/python/sglang/srt/observability/cpu_monitor.py#L7-L31) | .py | defines: start_cpu_monitor_thread |
| [python/sglang/srt/observability/forward_pass_metrics.py :L46-L70](../../../../OSS/sglang/python/sglang/srt/observability/forward_pass_metrics.py#L46-L70) | .py | doc: Forward pass metrics for per-iteration scheduler telemetry. defines: WelfordAccumulator, ScheduledRequestMetrics, QueuedRequestMetrics, ForwardPassMetrics, encode, decode, TimingSegmen… |
| [python/sglang/srt/observability/func_timer.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/observability/func_timer.py#L28-L52) | .py | doc: Records the latency of some functions defines: enable_func_timer, time_func_latency |
| [python/sglang/srt/observability/http_request_metrics.py :L6-L30](../../../../OSS/sglang/python/sglang/srt/observability/http_request_metrics.py#L6-L30) | .py | defines: RefCountedGauge, _HttpRequestMetrics, init_http_request_metrics, add_http_request_metrics_middleware, _get_fastapi_request_path |
| [python/sglang/srt/observability/metrics_collector.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/observability/metrics_collector.py#L57-L81) | .py | doc: Utilities for Prometheus Metrics Collection. defines: QueueCount, SchedulerStats, compute_routing_key_stats, DPCooperationInfo, DPBalanceStats, resolve_collector_class, _StatLoggerDIMi… |
| [python/sglang/srt/observability/mooncake_trace.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/observability/mooncake_trace.py#L11-L35) | .py | defines: MooncakeRequestStage, mooncake_trace_slice, mooncake_trace_func |
| [python/sglang/srt/observability/profile_analysis_npu.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/observability/profile_analysis_npu.py#L28-L52) | .py | doc: NPU trace handling shared by serving and diffusion profilers. defines: NPUTraceHandler, _trace_path, _write_status, start_npu_profile_analysis, main |
| [python/sglang/srt/observability/profile_utils.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/observability/profile_utils.py#L37-L61) | .py | defines: graph_capture_profile_dir, export_cuda_graph_capture_trace, ProfileManager, _get_stage_from_forward_mode, _StageBasedTrigger, _ProfilerBase, _ProfilerList, _ProfilerConcreteBase … |
| [python/sglang/srt/observability/ray_wrappers.py :L59-L83](../../../../OSS/sglang/python/sglang/srt/observability/ray_wrappers.py#L59-L83) | .py | doc: Ray-backed implementations of the prometheus_client API surface used by defines: _get_replica_id, RayPrometheusMetric, RayCounterWrapper, RayGaugeWrapper, RayHistogramWrapper, RaySumma… |
| [python/sglang/srt/observability/req_time_stats.py :L62-L86](../../../../OSS/sglang/python/sglang/srt/observability/req_time_stats.py#L62-L86) | .py | doc: Utilities for Request Time Stats. defines: calibrate_time_diff, convert_time_to_realtime, convert_time_to_realtime_ns, convert_realtime_to_time, compute_ttft_breakdown, RequestStageCon… |
| [python/sglang/srt/observability/request_dump.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/observability/request_dump.py#L39-L63) | .py | doc: The request dump file: requests the Python ``TokenizerManager`` served, defines: crash_dump_hostname, _redacted_config, build_request_dump, save_request_dump, write_crash_dump, dumping… |
| [python/sglang/srt/observability/request_logger.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/observability/request_logger.py#L52-L76) | .py | defines: _media_payload_len, _summarize_multimodal, _summarize_openai_multimodal, _extract_whitelisted_headers, RequestLogger, _watermark_redaction_enabled, _maybe_redact_watermark_secrets,… |
| [python/sglang/srt/observability/request_metrics_exporter.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/observability/request_metrics_exporter.py#L25-L49) | .py | defines: RequestMetricsExporter, FileRequestMetricsExporter, RequestMetricsExporterManager, create_request_metrics_exporters |
| [python/sglang/srt/observability/scheduler_stage_metrics.py :L65-L89](../../../../OSS/sglang/python/sglang/srt/observability/scheduler_stage_metrics.py#L65-L89) | .py | defines: SchedulerStageMetricsRecorder, scheduler_stage_method |
| [python/sglang/srt/observability/startup_time.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/observability/startup_time.py#L11-L35) | .py | defines: build_scheduler_startup_time, aggregate_scheduler_startup_times, build_engine_startup_time |
| [python/sglang/srt/observability/trace.py :L74-L98](../../../../OSS/sglang/python/sglang/srt/observability/trace.py#L74-L98) | .py | doc: package for sglang requests tracing defines: extract_trace_headers, get_global_trace_level, set_global_trace_level, TraceThreadInfo, TraceEvent, TraceSliceContext, TraceThreadContext, … |
| [python/sglang/srt/observability/trace_async.py :L100-L124](../../../../OSS/sglang/python/sglang/srt/observability/trace_async.py#L100-L124) | .py | doc: Async tracing — decouples OTel span creation from the inference hot path via ZMQ. defines: _get_zmq_socket, start_trace_exporter, stop_trace_exporter, _forward_thread_info_to_exporter,… |
| [python/sglang/srt/observability/utils.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/observability/utils.py#L20-L44) | .py | doc: Utilities for Prometheus Metrics. defines: two_sides_exponential_buckets, generate_buckets, exponential_buckets |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
