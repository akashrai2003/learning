# Tests / V1 / Distributed

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 9

## Component responsibility

This guide groups the tracked files owned by `tests/v1/distributed` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/v1/distributed/__init__.py`](../../../../OSS/vllm/tests/v1/distributed/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/v1/distributed/test_async_llm_dp.py#L30`](../../../../OSS/vllm/tests/v1/distributed/test_async_llm_dp.py#L30) | Regression/integration test surface: generate, test_load, SimpleStatsLogger, __init__, record. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `generate` (L30), `test_load` (L84), `SimpleStatsLogger` (L96), `__init__` (L100), `record` (L103), `log_engine_initialized` (L113), `test_dp_prefill_schedule_interval` (L210), `_get_dp_pause_engine_args` (L280). |
| [`tests/v1/distributed/test_dbo.py#L59`](../../../../OSS/vllm/tests/v1/distributed/test_dbo.py#L59) | Regression/integration test surface: test_dbo_dp_ep_gsm8k, test_dbo_v2_features_gsm8k, _run_dbo_gsm8k. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_dbo_dp_ep_gsm8k` (L59), `test_dbo_v2_features_gsm8k` (L83), `_run_dbo_gsm8k` (L94). |
| [`tests/v1/distributed/test_dense_dp_world_size.py#L24`](../../../../OSS/vllm/tests/v1/distributed/test_dense_dp_world_size.py#L24) | Regression/integration test surface: NumaBindingWorkerExtension, check_numa_binding, test_dense_dp_world_size, test_dense_dp_ranks_follow_dynamic_sd_schedule, test_pcp_dp_with_auto_numa. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `NumaBindingWorkerExtension` (L24), `check_numa_binding` (L29), `test_dense_dp_world_size` (L80), `test_dense_dp_ranks_follow_dynamic_sd_schedule` (L120), `test_pcp_dp_with_auto_numa` (L162). |
| [`tests/v1/distributed/test_eagle_dp.py#L31`](../../../../OSS/vllm/tests/v1/distributed/test_eagle_dp.py#L31) | Regression/integration test surface: test_run_eagle_dp, generate_with_timeout, engine_create_and_generate. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_run_eagle_dp` (L31), `generate_with_timeout` (L73), `engine_create_and_generate` (L81). |
| [`tests/v1/distributed/test_external_lb_dp.py#L36`](../../../../OSS/vllm/tests/v1/distributed/test_external_lb_dp.py#L36) | Regression/integration test surface: DictStore, __init__, check, get, set. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `DictStore` (L36), `__init__` (L37), `check` (L40), `get` (L43), `set` (L46), `test_external_elastic_ep_visible_epoch_has_bootstrap_and_phase` (L50), `test_external_elastic_ep_calculates_target_expert_redundancy` (L81), `test_validate_expert_capacity_on_every_rank` (L97). |
| [`tests/v1/distributed/test_hybrid_lb_dp.py#L30`](../../../../OSS/vllm/tests/v1/distributed/test_hybrid_lb_dp.py#L30) | Regression/integration test surface: HybridLBServerManager, __init__, __enter__, start_server, __exit__. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `HybridLBServerManager` (L30), `__init__` (L35), `__enter__` (L54), `start_server` (L87), `__exit__` (L135), `default_server_args` (L146), `server_manager` (L160), `servers` (L176). |
| [`tests/v1/distributed/test_internal_lb_dp.py#L30`](../../../../OSS/vllm/tests/v1/distributed/test_internal_lb_dp.py#L30) | Regression/integration test surface: _make_completion_request, _run_request_bursts, MultinodeInternalLBServerManager, __init__, __enter__. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_completion_request` (L30), `_run_request_bursts` (L77), `MultinodeInternalLBServerManager` (L108), `__init__` (L112), `__enter__` (L132), `start_server` (L179), `__exit__` (L231), `APIOnlyServerManager` (L242). |
| [`tests/v1/distributed/test_pp_dp_v2.py#L26`](../../../../OSS/vllm/tests/v1/distributed/test_pp_dp_v2.py#L26) | Regression/integration test surface: _gpu_skip_reason, _engine_args, _generate, test_pp_dp_v2_low_concurrency, test_pp_dp_v2_mid_concurrency. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_gpu_skip_reason` (L26), `_engine_args` (L42), `_generate` (L59), `test_pp_dp_v2_low_concurrency` (L78), `test_pp_dp_v2_mid_concurrency` (L92), `_one` (L99), `test_pp_dp_v2_abort_mid_decode` (L108), `_maybe_cancel` (L115). |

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

**Coverage ledger:** 9 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
