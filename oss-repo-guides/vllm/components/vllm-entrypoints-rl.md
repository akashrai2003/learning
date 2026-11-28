# Vllm / Entrypoints / Rl

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 6

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/rl` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/rl/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/rl/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/rl/factories.py#L8`](../../../../OSS/vllm/vllm/entrypoints/rl/factories.py#L8) | Python implementation module: register_rl_api_routers. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `register_rl_api_routers` (L8). |
| [`vllm/entrypoints/rl/offline.py#L11`](../../../../OSS/vllm/vllm/entrypoints/rl/offline.py#L11) | Python implementation module: RLOfflineMixin, init_weight_transfer_engine, shutdown_weight_transfer_engine, start_weight_update, start_draft_weight_update, update_weights. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `RLOfflineMixin` (L11), `init_weight_transfer_engine` (L12), `shutdown_weight_transfer_engine` (L29), `start_weight_update` (L33), `start_draft_weight_update` (L37), `update_weights` (L41), `finish_weight_update` (L56), `update_weight_version` (L62). |
| [`vllm/entrypoints/rl/online/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/rl/online/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/rl/online/api_router.py#L24`](../../../../OSS/vllm/vllm/entrypoints/rl/online/api_router.py#L24) | Pause generation requests to allow weight updates. **Symbols:** `engine_client` (L24), `pause_generation` (L32), `resume_generation` (L79), `abort_requests` (L98), `is_paused` (L146), `init_weight_transfer_engine` (L163), `shutdown_weight_transfer_engine` (L175), `start_weight_update` (L182). |
| [`vllm/entrypoints/rl/online/metrics.py#L16`](../../../../OSS/vllm/vllm/entrypoints/rl/online/metrics.py#L16) | Duration and in-flight metrics for RL weight-transfer operations. **Symbols:** `WeightOperationMetrics` (L16), `__init__` (L17), `record` (L34), `weight_operation_metrics` (L49). |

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

**Coverage ledger:** 6 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
