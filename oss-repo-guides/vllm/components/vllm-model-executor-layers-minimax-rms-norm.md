# Vllm / Model Executor / Layers / Minimax Rms Norm

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 3

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/minimax_rms_norm` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/minimax_rms_norm/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/minimax_rms_norm/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/layers/minimax_rms_norm/lamport_workspace.py#L29`](../../../../OSS/vllm/vllm/model_executor/layers/minimax_rms_norm/lamport_workspace.py#L29) | Raise on CUDA runtime error. **Symbols:** `_check` (L29), `_ipc_handle_to_bytes` (L39), `_ipc_handle_from_bytes` (L43), `_cuda_malloc` (L50), `_cuda_free` (L57), `_cuda_memset_zero` (L62), `_cuda_memcpy_d2d` (L66), `IpcBuffer` (L79). |
| [`vllm/model_executor/layers/minimax_rms_norm/rms_norm_tp.py#L30`](../../../../OSS/vllm/vllm/model_executor/layers/minimax_rms_norm/rms_norm_tp.py#L30) | All-reduce a per-token variance tensor across the TP group. **Symbols:** `_all_reduce_variance` (L30), `_minimax_qk_var_kernel` (L45), `_minimax_rms_apply_kernel` (L82), `_minimax_qk_norm_tp_eager` (L128), `_minimax_qk_norm_tp_fallback` (L153), `_minimax_qk_norm_fusion` (L209), `_minimax_qk_norm_fusion_fake` (L255), `MiniMaxText01RMSNormTP` (L283). |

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

**Coverage ledger:** 3 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
