# Tests / V1 / Metrics

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `tests/v1/metrics` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/v1/metrics/test_engine_logger_apis.py#L20`](../../../../OSS/vllm/tests/v1/metrics/test_engine_logger_apis.py#L20) | Regression/integration test surface: _required_utilization, log_stats_enabled_engine_args, test_async_llm_replace_default_loggers, test_async_llm_add_to_default_loggers, test_iteration_workload_reaches_custom_stat_loggers. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_required_utilization` (L20), `log_stats_enabled_engine_args` (L29), `test_async_llm_replace_default_loggers` (L42), `test_async_llm_add_to_default_loggers` (L60), `test_iteration_workload_reaches_custom_stat_loggers` (L95), `RecordingStatLogger` (L105), `record` (L106). |
| [`tests/v1/metrics/test_histogram_buckets.py#L175`](../../../../OSS/vllm/tests/v1/metrics/test_histogram_buckets.py#L175) | Regression/integration test surface: test_default_bucket_snapshots, test_request_tokens_bucket_snapshot, test_request_tokens_requires_max_model_len, test_buckets_return_fresh_copies, test_bucket_family_keys. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_default_bucket_snapshots` (L175), `test_request_tokens_bucket_snapshot` (L180), `test_request_tokens_requires_max_model_len` (L201), `test_buckets_return_fresh_copies` (L206), `test_bucket_family_keys` (L215), `collect_histogram_buckets` (L230), `build_logger_config` (L245), `test_prometheus_logger_default_buckets` (L254). |
| [`tests/v1/metrics/test_logging_stat_logger.py#L24`](../../../../OSS/vllm/tests/v1/metrics/test_logging_stat_logger.py#L24) | Regression/integration test surface: _StubPrometheusStatLogger, __init__, record, log, _mock_prometheus. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_StubPrometheusStatLogger` (L24), `__init__` (L27), `record` (L30), `log` (L33), `_mock_prometheus` (L38), `manager` (L45), `aggregated_manager` (L50), `_iteration` (L57). |
| [`tests/v1/metrics/test_metrics_reader.py#L19`](../../../../OSS/vllm/tests/v1/metrics/test_metrics_reader.py#L19) | Regression/integration test surface: test_registry, test_gauge_metric, test_counter_metric, test_histogram_metric, test_vector_metric. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_registry` (L19), `test_gauge_metric` (L27), `test_counter_metric` (L50), `test_histogram_metric` (L73), `test_vector_metric` (L106). |
| [`tests/v1/metrics/test_perf_metrics.py#L38`](../../../../OSS/vllm/tests/v1/metrics/test_perf_metrics.py#L38) | Regression/integration test surface: MockModelConfig, __init__, __getattr__, create_mock_vllm_config, test_base_config_parser. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `MockModelConfig` (L38), `__init__` (L41), `__getattr__` (L55), `create_mock_vllm_config` (L83), `test_base_config_parser` (L117), `test_base_config_parser_activation_byte_size_follows_dtype` (L143), `test_attention_read_bytes_scale_with_activation_dtype` (L165), `test_base_attention_config_parser_with_gqa` (L188). |
| [`tests/v1/metrics/test_ray_metrics.py#L43`](../../../../OSS/vllm/tests/v1/metrics/test_ray_metrics.py#L43) | Regression/integration test surface: test_engine_log_metrics_ray, EngineTestActor, run, test_sanitized_opentelemetry_name, _install_mock_metric. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_engine_log_metrics_ray` (L43), `EngineTestActor` (L56), `run` (L57), `test_sanitized_opentelemetry_name` (L92), `_install_mock_metric` (L135), `test_ray_counter_labels_returns_independent_children` (L146), `test_ray_counter_inc_forwards_per_child_tags` (L166), `test_ray_gauge_labels_returns_independent_children_and_forwards_tags` (L189). |
| [`tests/v1/metrics/test_stats.py#L35`](../../../../OSS/vllm/tests/v1/metrics/test_stats.py#L35) | Regression/integration test surface: test_verified_counters_differ_from_proposals, test_adaptive_verified_budget_logging, test_iteration_stats_repr, test_scheduler_iteration_details_serialization, test_prefix_cache_stats_hits_by_source_accumulate. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_verified_counters_differ_from_proposals` (L35), `test_adaptive_verified_budget_logging` (L76), `test_iteration_stats_repr` (L91), `test_scheduler_iteration_details_serialization` (L96), `test_prefix_cache_stats_hits_by_source_accumulate` (L128), `test_prefix_cache_stats_record_hits_by_source` (L158), `test_prefix_cache_stats_hits_by_source_serialization` (L193), `test_prefill_kv_computed_with_cache` (L218). |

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

**Coverage ledger:** 7 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
