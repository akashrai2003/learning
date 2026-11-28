# Vllm / V1 / Metrics

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 11

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/metrics` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/metrics/__init__.py`](../../../../OSS/vllm/vllm/v1/metrics/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/v1/metrics/buckets.py#L172`](../../../../OSS/vllm/vllm/v1/metrics/buckets.py#L172) | Default bucket boundaries for the Prometheus histograms emitted by vLLM. **Symbols:** `build_buckets` (L172), `build_1_2_5_buckets` (L195), `histogram_buckets` (L206). |
| [`vllm/v1/metrics/cache_hit_source.py#L10`](../../../../OSS/vllm/vllm/v1/metrics/cache_hit_source.py#L10) | Where cached prompt tokens' KV came from. **Symbols:** `CacheHitSource` (L10), `outermost` (L27). |
| [`vllm/v1/metrics/iteration_workload.py#L17`](../../../../OSS/vllm/vllm/v1/metrics/iteration_workload.py#L17) | Workload snapshots that accompany iteration records. **Symbols:** `ScheduledWorkload` (L17), `QueuedWorkload` (L36), `_variance` (L57), `_variance_of` (L64), `make_scheduled_workload` (L68), `QueuedWorkloadTally` (L99), `__init__` (L108), `add` (L121). |
| [`vllm/v1/metrics/loggers.py#L55`](../../../../OSS/vllm/vllm/v1/metrics/loggers.py#L55) | Interface for logging metrics. **Symbols:** `StatLoggerBase` (L55), `__init__` (L64), `record` (L67), `log_engine_initialized` (L76), `log` (L78), `record_sleep_state` (L81), `load_stat_logger_plugin_factories` (L85), `AggregateStatLoggerBase` (L102). |
| [`vllm/v1/metrics/perf.py#L33`](../../../../OSS/vllm/vllm/v1/metrics/perf.py#L33) | Analytic flops/memory estimation module for transformer components, **Symbols:** `InvalidComponent` (L33), `DebugPerfStats` (L78), `PerfStats` (L90), `ExecutionContext` (L98), `add` (L126), `total_num_tokens` (L140), `total_token_context_product` (L144), `prefill_context_len_for_window` (L159). |
| [`vllm/v1/metrics/prometheus.py#L17`](../../../../OSS/vllm/vllm/v1/metrics/prometheus.py#L17) | Set up prometheus multiprocessing directory if not already configured. **Symbols:** `setup_multiprocess_prometheus` (L17), `get_prometheus_registry` (L39), `unregister_vllm_metrics` (L56), `shutdown_prometheus` (L72). |
| [`vllm/v1/metrics/ray_wrappers.py#L25`](../../../../OSS/vllm/vllm/v1/metrics/ray_wrappers.py#L25) | Get the current Ray Serve replica ID, or None if not in a Serve context. **Symbols:** `_get_replica_id` (L25), `RayPrometheusMetric` (L35), `__init__` (L38), `_get_tag_keys` (L45), `_build_tags` (L50), `labels` (L65), `_get_sanitized_opentelemetry_name` (L74), `RayGaugeWrapper` (L87). |
| [`vllm/v1/metrics/reader.py#L12`](../../../../OSS/vllm/vllm/v1/metrics/reader.py#L12) | A base class for prometheus metrics. **Symbols:** `Metric` (L12), `Counter` (L25), `Vector` (L32), `Gauge` (L43), `Histogram` (L50), `get_metrics_snapshot` (L70), `_get_samples` (L147), `_strip_label` (L152). |
| [`vllm/v1/metrics/stats.py#L24`](../../../../OSS/vllm/vllm/v1/metrics/stats.py#L24) | Stores cache hit statistics. **Symbols:** `BaseCacheStats` (L24), `CachingMetrics` (L40), `__init__` (L48), `observe` (L60), `reset` (L101), `empty` (L109), `hit_rate` (L114), `PrefixCacheStats` (L122). |
| [`vllm/v1/metrics/utils.py#L11`](../../../../OSS/vllm/vllm/v1/metrics/utils.py#L11) | Create a labeled metric child for each engine index. **Symbols:** `create_metric_per_engine` (L11). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 11 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
