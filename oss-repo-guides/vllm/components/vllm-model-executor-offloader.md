# Vllm / Model Executor / Offloader

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/offloader` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/offloader/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/offloader/__init__.py#L1) | Model parameter offloading infrastructure. |
| [`vllm/model_executor/offloader/base.py#L23`](../../../../OSS/vllm/vllm/model_executor/offloader/base.py#L23) | Base classes for model parameter offloading. **Symbols:** `should_pin_memory` (L23), `relation` (L36), `BaseOffloader` (L47), `wrap_modules` (L64), `post_init` (L84), `sync_prev_onload` (L94), `join_after_forward` (L98), `_wait_for_layer` (L102). |
| [`vllm/model_executor/offloader/prefetch.py#L30`](../../../../OSS/vllm/vllm/model_executor/offloader/prefetch.py#L30) | Prefetch-based CPU offloading with async prefetching. **Symbols:** `ParamInfo` (L30), `key` (L39), `num_bytes` (L52), `StaticBufferPool` (L60), `__init__` (L74), `get_buffer` (L114), `_get_next_prefetch_index` (L127), `PrefetchOffloader` (L142). |
| [`vllm/model_executor/offloader/prefetch_ops.py#L19`](../../../../OSS/vllm/vllm/model_executor/offloader/prefetch_ops.py#L19) | Custom ops for prefetch offloader torch.compile + CUDA graph compatibility. **Symbols:** `_wait_prefetch_impl` (L19), `_start_prefetch_impl` (L40), `register_prefetch_offloader_ops` (L58). |
| [`vllm/model_executor/offloader/uva.py#L23`](../../../../OSS/vllm/vllm/model_executor/offloader/uva.py#L23) | UVA-based CPU offloading using Unified Virtual Addressing. **Symbols:** `UVAOffloader` (L23), `__init__` (L42), `wrap_modules` (L56), `targets` (L74), `_maybe_offload_to_cpu` (L82), `forward` (L137). |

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

**Coverage ledger:** 5 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
