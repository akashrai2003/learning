# benchmark: agentic rollout

**Scope:** benchmark/agentic-rollout · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/agentic-rollout/README.md :L1-L25](../../../../OSS/sglang/benchmark/agentic-rollout/README.md#L1-L25) | .md | Headings: Rollout Simulator and Explorer; Quick start; Compare features; Read results; Offline Explorer |
| [benchmark/agentic-rollout/explore.py :L25-L49](../../../../OSS/sglang/benchmark/agentic-rollout/explore.py#L25-L49) | .py | doc: Build an offline Rollout Simulator and Explorer HTML from a recording. defines: read_rows, panels_for, load_run, build |
| [benchmark/agentic-rollout/metrics.py :L8-L32](../../../../OSS/sglang/benchmark/agentic-rollout/metrics.py#L8-L32) | .py | doc: Prometheus parsing and label-aware cache measurements. defines: metric_values, counter_rate, values, gauge, percent, occupancy, hit_percentages |
| [benchmark/agentic-rollout/plot.py :L18-L42](../../../../OSS/sglang/benchmark/agentic-rollout/plot.py#L18-L42) | .py | doc: Plot one or more synthetic-session result directories; no running server needed. defines: read_rows, percentile, cache_hit, summarize, export_csv, analyze, plot |
| [benchmark/agentic-rollout/simulate.py :L21-L45](../../../../OSS/sglang/benchmark/agentic-rollout/simulate.py#L21-L45) | .py | doc: Synthetic multi-turn HTTP workload. See README.md for examples. defines: write_json, record, synthetic_tokens, sse_events, check_response, json_request, generate, scrape_metrics … |
| [benchmark/agentic-rollout/spec/README.md :L3-L12](../../../../OSS/sglang/benchmark/agentic-rollout/spec/README.md#L3-L12) | .md | Headings: Rollout Simulator and Explorer; Boundaries |
| [benchmark/agentic-rollout/spec/evidence/feature-00-session-hicache-latency.md :L3-L27](../../../../OSS/sglang/benchmark/agentic-rollout/spec/evidence/feature-00-session-hicache-latency.md#L3-L27) | .md | Headings: Validation evidence; Packaging checks — 2026-09-17; Saved Qwen comparison — 2026-09-17 |
| [benchmark/agentic-rollout/spec/feature-00-session-hicache-latency.md :L3-L27](../../../../OSS/sglang/benchmark/agentic-rollout/spec/feature-00-session-hicache-latency.md#L3-L27) | .md | Headings: Synthetic session workload; Boundaries; Explorer packaging (2026-09-17) |
| [benchmark/agentic-rollout/tests/test_explore.py :L14-L38](../../../../OSS/sglang/benchmark/agentic-rollout/tests/test_explore.py#L14-L38) | .py | doc: Explorer checks use small recordings, without GPUs or external services. defines: counters, MetricTests, RecordingTests |
| [benchmark/agentic-rollout/tests/test_simulate.py :L16-L40](../../../../OSS/sglang/benchmark/agentic-rollout/tests/test_simulate.py#L16-L40) | .py | doc: CPU protocol tests using a local HTTP server; no model downloads. defines: Tokenizer, ProtocolTests, MeasurementTests |
| [benchmark/agentic-rollout/viewer.css :L1-L25](../../../../OSS/sglang/benchmark/agentic-rollout/viewer.css#L1-L25) | .css | .css file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [benchmark/agentic-rollout/viewer.html :L1-L25](../../../../OSS/sglang/benchmark/agentic-rollout/viewer.html#L1-L25) | .html | .html file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [benchmark/agentic-rollout/viewer.js :L1-L25](../../../../OSS/sglang/benchmark/agentic-rollout/viewer.js#L1-L25) | .js | .js file; use component purpose and neighboring imports/build rules/tests to assign exact role. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
