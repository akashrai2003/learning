# Registered tests: observability

**Scope:** test/registered/observability · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/observability/test_crash_dump.py :L24-L48](../../../../OSS/sglang/test/registered/observability/test_crash_dump.py#L24-L48) | .py | defines: TestCrashDump |
| [test/registered/observability/test_customized_info_streaming.py :L29-L53](../../../../OSS/sglang/test/registered/observability/test_customized_info_streaming.py#L29-L53) | .py | defines: TestCustomizedInfoStreaming |
| [test/registered/observability/test_encoder_server_metrics.py :L32-L56](../../../../OSS/sglang/test/registered/observability/test_encoder_server_metrics.py#L32-L56) | .py | doc: Integration test: the EPD encoder server exports sglang:encoder_* metrics. defines: _parse_prometheus_metrics, TestEncoderServerMetrics |
| [test/registered/observability/test_metrics.py :L45-L69](../../../../OSS/sglang/test/registered/observability/test_metrics.py#L45-L69) | .py | defines: TestEnableMetrics, _parse_prometheus_metrics, _get_sample_value_by_labels, _check_metrics_positive, _MarkingSchedulerCollector, _FileRecordingMetric, _FileRecordingMetricBound, _Re… |
| [test/registered/observability/test_priority_metrics.py :L34-L58](../../../../OSS/sglang/test/registered/observability/test_priority_metrics.py#L34-L58) | .py | defines: _parse_prometheus_metrics, _get_samples_by_name, _get_sample_value_by_labels, TestQueueCount, TestPriorityMetrics |
| [test/registered/observability/test_tracing.py :L67-L91](../../../../OSS/sglang/test/registered/observability/test_tracing.py#L67-L91) | .py | doc: Integration tests for tracing with a lightweight in-process OTLP collector. defines: _get_span_names_by_level, Req, _subprocess_worker, TestTracePackage, TestTraceServer, TestTraceEngi… |
| [test/registered/observability/test_tracing_disaggregation.py :L41-L65](../../../../OSS/sglang/test/registered/observability/test_tracing_disaggregation.py#L41-L65) | .py | doc: Test tracing in PD disaggregation mode. defines: TestTraceDisaggregation |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
