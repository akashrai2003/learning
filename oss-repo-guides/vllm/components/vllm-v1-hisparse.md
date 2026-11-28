# Vllm / V1 / Hisparse

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/hisparse` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/hisparse/__init__.py#L1`](../../../../OSS/vllm/vllm/v1/hisparse/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/v1/hisparse/backend.py#L20`](../../../../OSS/vllm/vllm/v1/hisparse/backend.py#L20) | Device operations used by the common HiSparse runtime and connector. **Symbols:** `HiSparseBackend` (L20), `check_available` (L24), `pin_tensor` (L27), `unpin_tensor` (L30), `create_cache_ops` (L33), `validate_kv_cache_config` (L36), `prepare_kv_cache_views` (L39), `create_ipc_event` (L51). |
| [`vllm/v1/hisparse/binding.py#L55`](../../../../OSS/vllm/vllm/v1/hisparse/binding.py#L55) | Worker-side wiring of HiSparse caches to attention layers. **Symbols:** `resolve_hisparse_specs` (L55), `_largest_exact_kernel_block_size` (L103), `fit_mamba_blocks_to_attention` (L122), `allocate_hisparse_kv_caches` (L173), `init_hisparse_kv_cache` (L212), `_get_hisparse_cache` (L254), `get_kv_sharing_readers` (L263), `unbind_hisparse_caches` (L277). |
| [`vllm/v1/hisparse/block_pool.py#L8`](../../../../OSS/vllm/vllm/v1/hisparse/block_pool.py#L8) | A pool that publishes into another pool's live KV event queue. **Symbols:** `SharedEventQueueBlockPool` (L8), `__init__` (L15), `kv_event_queue` (L20), `kv_event_queue` (L24). |
| [`vllm/v1/hisparse/coordinator.py#L39`](../../../../OSS/vllm/vllm/v1/hisparse/coordinator.py#L39) | Residency bookkeeping for one request. **Symbols:** `_PendingPublication` (L39), `_HiSparseRequestState` (L50), `_PendingSpill` (L76), `HiSparseCoordinator` (L88), `__init__` (L100), `gpu_pool` (L195), `_num_resident_pages` (L198), `_get_request_state` (L204). |
| [`vllm/v1/hisparse/layout.py#L49`](../../../../OSS/vllm/vllm/v1/hisparse/layout.py#L49) | The layers participating in HiSparse as a sparse source or indexer. **Symbols:** `HiSparseLayout` (L49), `_is_sparse_spec` (L57), `get_hisparse_source_layers` (L61), `get_hisparse_kv_cache_groups` (L77), `_lay_out_hisparse_groups` (L105), `get_hisparse_host_pool_bytes` (L151), `_partition_hisparse_specs` (L158), `get_hisparse_page_layer_configs` (L180). |
| [`vllm/v1/hisparse/runtime.py#L45`](../../../../OSS/vllm/vllm/v1/hisparse/runtime.py#L45) | HiSparse resident, host, and hot-cache data plane. **Symbols:** `is_hisparse_decode_batch` (L45), `is_hisparse_group_prefetch_batch` (L54), `_get_max_swap_rows` (L65), `PagedCacheView` (L75), `bind` (L82), `ResolvedHiSparseConfig` (L113), `from_vllm_config` (L122), `_check_residency_shared_memory` (L179). |
| [`vllm/v1/hisparse/types.py#L12`](../../../../OSS/vllm/vllm/v1/hisparse/types.py#L12) | Copy one logical KV page between cache-manager and worker-owned tiers. **Symbols:** `SparseKVPageTransfer` (L12), `SparseKVRowMirror` (L22), `SparseKVResidencyUpdate` (L31), `SparseKVOffloadCommand` (L40). |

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
