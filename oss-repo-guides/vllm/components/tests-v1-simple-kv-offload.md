# Tests / V1 / Simple Kv Offload

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `tests/v1/simple_kv_offload` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/v1/simple_kv_offload/__init__.py`](../../../../OSS/vllm/tests/v1/simple_kv_offload/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/v1/simple_kv_offload/conftest.py#L6`](../../../../OSS/vllm/tests/v1/simple_kv_offload/conftest.py#L6) | Regression/integration test surface: _free_hugepages, free_hugepages, hugepage_with_free, pick. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_free_hugepages` (L6), `free_hugepages` (L16), `hugepage_with_free` (L22), `pick` (L25). |
| [`tests/v1/simple_kv_offload/test_hip_mem_ops.py#L45`](../../../../OSS/vllm/tests/v1/simple_kv_offload/test_hip_mem_ops.py#L45) | Regression/integration test surface: test_num_attrs_for_hip_version, test_copy_flags_for_hip_version, test_load_hip_runtime_falls_back_to_versioned_soname, fake_cdll, test_load_hip_runtime_reports_every_candidate_when_all_fail. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_num_attrs_for_hip_version` (L45), `test_copy_flags_for_hip_version` (L60), `test_load_hip_runtime_falls_back_to_versioned_soname` (L74), `fake_cdll` (L79), `test_load_hip_runtime_reports_every_candidate_when_all_fail` (L90), `fake_cdll` (L91), `_fake_params` (L101), `_record_counts` (L120). |
| [`tests/v1/simple_kv_offload/test_host_buffer.py#L21`](../../../../OSS/vllm/tests/v1/simple_kv_offload/test_host_buffer.py#L21) | Regression/integration test surface: test_parse_hugepage_size, test_parse_hugepage_size_rejects_unknown, test_buffer_rounds_up_to_whole_pages, test_buffer_is_left_out_of_core_dumps, test_hugepage_buffer_takes_pages_from_the_pool. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_parse_hugepage_size` (L21), `test_parse_hugepage_size_rejects_unknown` (L25), `test_buffer_rounds_up_to_whole_pages` (L30), `test_buffer_is_left_out_of_core_dumps` (L36), `test_hugepage_buffer_takes_pages_from_the_pool` (L43), `test_hugepage_buffer_fails_closed_when_pool_is_short` (L52). |
| [`tests/v1/simple_kv_offload/test_integration.py#L40`](../../../../OSS/vllm/tests/v1/simple_kv_offload/test_integration.py#L40) | Regression/integration test surface: test_chunked_local_partial_gpu_hit, reset_gpu_cache, test_hybrid_cpu_hit_is_requeued_after_it_finishes, prompt, params. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_chunked_local_partial_gpu_hit` (L40), `reset_gpu_cache` (L96), `test_hybrid_cpu_hit_is_requeued_after_it_finishes` (L124), `prompt` (L144), `params` (L148), `cached_tokens` (L178), `_make_llm` (L198), `_flush_gpu_cache` (L222). |
| [`tests/v1/simple_kv_offload/test_kv_events.py#L67`](../../../../OSS/vllm/tests/v1/simple_kv_offload/test_kv_events.py#L67) | Regression/integration test surface: _make_mixed_kv_cache_config, make_events_scheduler, _do_eager_store, test_events_disabled_no_events, test_block_stored_per_group_metadata_full_attention. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_mixed_kv_cache_config` (L67), `make_events_scheduler` (L155), `_do_eager_store` (L205), `test_events_disabled_no_events` (L252), `test_block_stored_per_group_metadata_full_attention` (L267), `test_eager_store_lora_metadata` (L307), `test_disk_mode_medium_storage_on_block_stored` (L340), `test_finished_eager_store_emits_all_storage_events` (L356). |
| [`tests/v1/simple_kv_offload/test_scheduler.py#L94`](../../../../OSS/vllm/tests/v1/simple_kv_offload/test_scheduler.py#L94) | Regression/integration test surface: _make_kv_cache_config, _make_scratch_kv_cache_config, _make_vllm_config, SchedulerFixture, _make_lookahead_config. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_kv_cache_config` (L94), `_make_scratch_kv_cache_config` (L138), `_make_vllm_config` (L177), `SchedulerFixture` (L206), `_make_lookahead_config` (L216), `test_lookahead_store_retries_block_when_hash_becomes_available` (L226), `test_lookahead_mamba_partial_tail_survives_finish` (L285), `test_connector_reports_configured_cache_source` (L380). |
| [`tests/v1/simple_kv_offload/test_worker.py#L82`](../../../../OSS/vllm/tests/v1/simple_kv_offload/test_worker.py#L82) | Regression/integration test surface: _make_empty_scheduler_output, _make_worker, _make_backend, active_cpu_offload_connector, _wait_for_store. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_empty_scheduler_output` (L82), `_make_worker` (L95), `_make_backend` (L101), `active_cpu_offload_connector` (L121), `_wait_for_store` (L158), `test_no_forward_step_completes_cpu_store` (L168), `test_deferred_store_waits_for_draft_forward` (L189), `_launch_and_wait` (L212). |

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

**Coverage ledger:** 8 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
