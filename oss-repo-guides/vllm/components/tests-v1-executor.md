# Tests / V1 / Executor

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `tests/v1/executor` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/v1/executor/__init__.py`](../../../../OSS/vllm/tests/v1/executor/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/v1/executor/test_cuda_checkpoint_executor.py#L20`](../../../../OSS/vllm/tests/v1/executor/test_cuda_checkpoint_executor.py#L20) | Regression/integration test surface: executor, sleep, wake, test_sleep_then_restore_precedes_worker_wake, test_repeated_sleep_does_not_checkpoint_twice. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `executor` (L20), `sleep` (L37), `wake` (L43), `test_sleep_then_restore_precedes_worker_wake` (L58), `test_repeated_sleep_does_not_checkpoint_twice` (L70), `test_partial_wake_restores_process_only_once` (L77), `test_invalid_tag_does_not_restore` (L86), `test_failed_checkpoint_stops_workers_and_blocks_wake` (L94). |
| [`tests/v1/executor/test_cuda_process_checkpoint.py#L17`](../../../../OSS/vllm/tests/v1/executor/test_cuda_process_checkpoint.py#L17) | Regression/integration test surface: test_all_ranks_restore_before_any_unlock, test_partial_failure_prevents_further_rank_operations, invoke, test_helper_initialization_failure_reaps_process, test_helper_read_timeout_kills_process. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_all_ranks_restore_before_any_unlock` (L17), `test_partial_failure_prevents_further_rank_operations` (L34), `invoke` (L37), `test_helper_initialization_failure_reaps_process` (L58), `test_helper_read_timeout_kills_process` (L71), `test_helper_close_reaps_real_process` (L85), `test_driver_stage_runs_ranks_concurrently` (L104), `invoke` (L112). |
| [`tests/v1/executor/test_executor.py#L33`](../../../../OSS/vllm/tests/v1/executor/test_executor.py#L33) | Regression/integration test surface: Mock, test_supports_async_scheduling_base_executor, test_supports_async_scheduling_uniproc_executor, test_supports_async_scheduling_executor_with_external_launcher, test_supports_async_scheduling_multiproc_executor. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `Mock` (L33), `test_supports_async_scheduling_base_executor` (L36), `test_supports_async_scheduling_uniproc_executor` (L40), `test_supports_async_scheduling_executor_with_external_launcher` (L44), `test_supports_async_scheduling_multiproc_executor` (L50), `_FakeClock` (L54), `__init__` (L55), `time` (L58). |
| [`tests/v1/executor/test_future_wrapper_poll.py#L12`](../../../../OSS/vllm/tests/v1/executor/test_future_wrapper_poll.py#L12) | Regression/integration test surface: Response, __init__, ready, get, test_poll_collects_arrived_responses_in_order. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `Response` (L12), `__init__` (L15), `ready` (L20), `get` (L23), `test_poll_collects_arrived_responses_in_order` (L29), `test_poll_stops_at_first_response_not_yet_arrived` (L52), `test_poll_without_readiness_check_collects_response` (L69), `test_poll_sets_exception_from_response` (L76). |
| [`tests/v1/executor/test_multiproc_executor.py#L16`](../../../../OSS/vllm/tests/v1/executor/test_multiproc_executor.py#L16) | Regression/integration test surface: _ExitWorkerLoop, _RpcPayload, _PayloadLifetimeCheckingQueue, __init__, dequeue. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_ExitWorkerLoop` (L16), `_RpcPayload` (L20), `_PayloadLifetimeCheckingQueue` (L24), `__init__` (L25), `dequeue` (L29), `test_worker_rpc_payload_released_before_next_dequeue` (L42), `test_execute_worker_rpc_returns_worker_exception` (L55), `fail` (L56). |
| [`tests/v1/executor/test_multiproc_executor_timeout.py#L12`](../../../../OSS/vllm/tests/v1/executor/test_multiproc_executor_timeout.py#L12) | Regression/integration test surface: _dequeue_timeout, FutureWrapper, __init__, result, _wait_for_response. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_dequeue_timeout` (L12), `FutureWrapper` (L16), `__init__` (L17), `result` (L29), `_wait_for_response` (L38), `FakeClock` (L48), `__init__` (L49), `monotonic` (L52). |
| [`tests/v1/executor/test_vllm_net_devices.py#L24`](../../../../OSS/vllm/tests/v1/executor/test_vllm_net_devices.py#L24) | Regression/integration test surface: test_normalize_pci_full_domain, test_normalize_pci_short_form, test_normalize_pci_case_insensitive, test_normalize_pci_strips_whitespace, test_normalize_pci_strips_0x_prefix. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_normalize_pci_full_domain` (L24), `test_normalize_pci_short_form` (L37), `test_normalize_pci_case_insensitive` (L41), `test_normalize_pci_strips_whitespace` (L45), `test_normalize_pci_strips_0x_prefix` (L49), `test_normalize_pci_missing_function_raises` (L53), `test_normalize_pci_invalid_function_char_raises` (L58), `test_normalize_pci_too_many_segments_raises` (L63). |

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
