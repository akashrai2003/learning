# Tests / V1 / Fault Tolerance

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 4

## Component responsibility

This guide groups the tracked files owned by `tests/v1/fault_tolerance` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/v1/fault_tolerance/__init__.py#L1`](../../../../OSS/vllm/tests/v1/fault_tolerance/__init__.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/v1/fault_tolerance/test_engine_core_sentinel.py#L16`](../../../../OSS/vllm/tests/v1/fault_tolerance/test_engine_core_sentinel.py#L16) | Regression/integration test surface: _model_output, _done_future, _make_sentinel, test_drain_batch_queue_surfaces_kv_connector_output, test_drain_batch_queue_drops_failures_and_empty_outputs. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_model_output` (L16), `_done_future` (L22), `_make_sentinel` (L31), `test_drain_batch_queue_surfaces_kv_connector_output` (L40), `test_drain_batch_queue_drops_failures_and_empty_outputs` (L56), `test_drain_batch_queue_clears_deferred_step` (L73). |
| [`tests/v1/fault_tolerance/test_expert_reload.py#L9`](../../../../OSS/vllm/tests/v1/fault_tolerance/test_expert_reload.py#L9) | Regression/integration test surface: test_reload_every_local_replica_before_deferred_processing, buffer, test_preserve_global_activation_scales_for_nonlocal_experts, load_scale. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_reload_every_local_replica_before_deferred_processing` (L9), `buffer` (L14), `test_preserve_global_activation_scales_for_nonlocal_experts` (L29), `load_scale` (L33). |
| [`tests/v1/fault_tolerance/test_fault_tolerance_e2e.py#L60`](../../../../OSS/vllm/tests/v1/fault_tolerance/test_fault_tolerance_e2e.py#L60) | Regression/integration test surface: _arm, _patch, _wrapped, _hook, _install_fault_injection. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_arm` (L60), `_patch` (L63), `_wrapped` (L67), `_hook` (L84), `_install_fault_injection` (L111), `_ft_server_args` (L129), `_ft_manager` (L150), `_server_for_rank` (L163). |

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

**Coverage ledger:** 4 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
