# Registered tests: unit/observability

**Scope:** test/registered/unit/observability · **Tracked files:** 20 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 20 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/observability/test_cpu_monitor.py :L13-L37](../../../../OSS/sglang/test/registered/unit/observability/test_cpu_monitor.py#L13-L37) | .py | defines: TestCpuMonitor |
| [test/registered/unit/observability/test_crash_dump.py :L50-L74](../../../../OSS/sglang/test/registered/unit/observability/test_crash_dump.py#L50-L74) | .py | doc: The `--crash-dump-folder` pickle: the Python TokenizerManager and the Rust defines: _load_script, _request, _out, _load_only_dump, _assert_secrets_redacted, TestTokenizerManagerCrashDu… |
| [test/registered/unit/observability/test_forward_pass_metrics.py :L57-L81](../../../../OSS/sglang/test/registered/unit/observability/test_forward_pass_metrics.py#L57-L81) | .py | defines: FakeInterval, capture_timing, TestDeviceTimerCapture, TestSpecDecodeLengthSnapshot, _FakeReq, _FakeForwardMode, _CollectingPublisher, _DummyPublisherThread … |
| [test/registered/unit/observability/test_func_timer.py :L16-L40](../../../../OSS/sglang/test/registered/unit/observability/test_func_timer.py#L16-L40) | .py | doc: Unit tests for func_timer.py — no server, no model loading. defines: TestFuncTimer |
| [test/registered/unit/observability/test_http_request_metrics.py :L19-L41](../../../../OSS/sglang/test/registered/unit/observability/test_http_request_metrics.py#L19-L41) | .py | defines: TestHttpRequestMetrics |
| [test/registered/unit/observability/test_metrics_utils.py :L13-L37](../../../../OSS/sglang/test/registered/unit/observability/test_metrics_utils.py#L13-L37) | .py | defines: TestMetricsUtils |
| [test/registered/unit/observability/test_npu_trace_handler.py :L27-L51](../../../../OSS/sglang/test/registered/unit/observability/test_npu_trace_handler.py#L27-L51) | .py | doc: Shared NPU trace policy and both SRT callers, with real CPU profiling. defines: TestNPUTraceHandler, TestSRTNPUTraceHandler |
| [test/registered/unit/observability/test_per_stage_latency_metrics.py :L17-L41](../../../../OSS/sglang/test/registered/unit/observability/test_per_stage_latency_metrics.py#L17-L41) | .py | doc: Per-stage request latency reuses one histogram child per stage. defines: _collector, TestPerStageLatencyMetrics |
| [test/registered/unit/observability/test_prealloc_token_usage.py :L38-L62](../../../../OSS/sglang/test/registered/unit/observability/test_prealloc_token_usage.py#L38-L62) | .py | doc: prealloc_{full,window}_token_usage: KV held by PD decode requests whose defines: _transfer_req, _queue, _waiting_req, TestNumTokensPendingPrealloc, TestPreAllocatedTokenCounts, _report… |
| [test/registered/unit/observability/test_profile_analysis_npu.py :L23-L47](../../../../OSS/sglang/test/registered/unit/observability/test_profile_analysis_npu.py#L23-L47) | .py | doc: Real detached parser lifecycles with a fake torch_npu analysis pool (no NPU). defines: daemon_worker, alive, TestNPUProfileAnalysis |
| [test/registered/unit/observability/test_ray_wrappers.py :L39-L63](../../../../OSS/sglang/test/registered/unit/observability/test_ray_wrappers.py#L39-L63) | .py | doc: Unit tests for :mod:`sglang.srt.observability.ray_wrappers`. defines: TestRayWrapperBase, TestNameSanitization, TestReplicaIdInjection, TestCounterWrapper, TestGaugeWrapper, TestHistog… |
| [test/registered/unit/observability/test_req_time_stats.py :L30-L54](../../../../OSS/sglang/test/registered/unit/observability/test_req_time_stats.py#L30-L54) | .py | doc: Unit tests for ReqTimeStats. defines: _round_trip, _meta_info, TestOutputTimeStatsKeepUnsetStamps, TestOutputMetaInfo, TestConvertToGenAiSpanAttrs, TestSetFinishedTimeSpanAttrs, TestQu… |
| [test/registered/unit/observability/test_request_logger_multimodal.py :L21-L45](../../../../OSS/sglang/test/registered/unit/observability/test_request_logger_multimodal.py#L21-L45) | .py | doc: Request logs summarize media inputs per modality at every log level, and defines: _logger, _lines, TestRequestLoggerMultimodal |
| [test/registered/unit/observability/test_request_logger_redaction.py :L25-L49](../../../../OSS/sglang/test/registered/unit/observability/test_request_logger_redaction.py#L25-L49) | .py | doc: Watermark secrets stay redacted in request logs, and the redaction walk is defines: ExtraOptions, _request, _log_all_entry_points, _LongestWalkSpy, TestRequestLogRedaction |
| [test/registered/unit/observability/test_request_metrics_exporter.py :L26-L50](../../../../OSS/sglang/test/registered/unit/observability/test_request_metrics_exporter.py#L26-L50) | .py | doc: Unit tests for request_metrics_exporter.py — no server, no model loading. defines: _GenerateReqInput, _EmbeddingReqInput, _ServerArgs, setUpModule, tearDownModule, _make_server_args, T… |
| [test/registered/unit/observability/test_rust_metrics_fixtures.py :L37-L61](../../../../OSS/sglang/test/registered/unit/observability/test_rust_metrics_fixtures.py#L37-L61) | .py | doc: Fixtures pinning the Rust frontend's ``/metrics`` to Python's. defines: _write_process, _metrics, build_rust_multiprocess_fixture, _render_python, build_rust_tokenizer_metrics_fixture,… |
| [test/registered/unit/observability/test_scheduler_stage_metrics.py :L24-L48](../../../../OSS/sglang/test/registered/unit/observability/test_scheduler_stage_metrics.py#L24-L48) | .py | defines: TestSchedulerStageMetricsRecorder |
| [test/registered/unit/observability/test_stat_loggers_di.py :L54-L78](../../../../OSS/sglang/test/registered/unit/observability/test_stat_loggers_di.py#L54-L78) | .py | doc: Pure-CPU unit tests for ``ServerArgs.stat_loggers`` DI plumbing. defines: _BoundRecordingMetric, _RecordingMetric, _RecordingTokenizerMetricsCollector, _RecordingStorageMetricsCollecto… |
| [test/registered/unit/observability/test_trace.py :L37-L61](../../../../OSS/sglang/test/registered/unit/observability/test_trace.py#L37-L61) | .py | doc: Unit tests for trace.py — no server, no model loading. defines: TestTraceFunctions, TestSpanAttributes, TestGetOtlpSpanExporter, TestProcessTracingInit, TestTraceReqContextDisabled, Te… |
| [test/registered/unit/observability/test_window_pool_metrics.py :L33-L57](../../../../OSS/sglang/test/registered/unit/observability/test_window_pool_metrics.py#L33-L57) | .py | doc: Every sliding-window KV pool reports its usage under its own window name, defines: _usage, _three_window_observer, _collector, TestWindowPoolMetrics, _legacy_samples |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
