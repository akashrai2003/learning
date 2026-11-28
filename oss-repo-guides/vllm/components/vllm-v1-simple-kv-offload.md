# Vllm / V1 / Simple Kv Offload

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 10

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/simple_kv_offload` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/simple_kv_offload/__init__.py`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/v1/simple_kv_offload/copy_backend.py#L25`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/copy_backend.py#L25) | DMA copy backend for GPU<->CPU block transfers. **Symbols:** `DmaCopyBackend` (L25), `__init__` (L28), `init` (L37), `launch_copy` (L71), `shutdown` (L94), `_copy_loop` (L104). |
| [`vllm/v1/simple_kv_offload/cuda_mem_ops.py#L24`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/cuda_mem_ops.py#L24) | Low-level CUDA/HIP batch DMA transfers. **Symbols:** `_CUmemLocation` (L24), `_CUmemcpyAttributes` (L28), `_resolve_max_batch_descriptors` (L68), `_resolve_batch_memcpy` (L88), `_load_hip_runtime` (L129), `_hip_runtime_version` (L147), `_num_attrs_for_hip_version` (L158), `_copy_flags_for_hip_version` (L170). |
| [`vllm/v1/simple_kv_offload/disk_backend.py#L36`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/disk_backend.py#L36) | Disk I/O backend for GPU<->NVMe block transfers via pinned staging buffers. **Symbols:** `_alloc_aligned` (L36), `DiskBackend` (L49), `__init__` (L61), `init` (L81), `launch_copy` (L189), `shutdown` (L201), `_store_loop` (L236), `_writev_slot` (L254). |
| [`vllm/v1/simple_kv_offload/host_buffer.py#L26`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/host_buffer.py#L26) | One host mapping backing a rank's CPU KV caches. **Symbols:** `parse_hugepage_size` (L26), `alloc_host_buffer` (L39). |
| [`vllm/v1/simple_kv_offload/manager.py#L69`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/manager.py#L69) | Scheduler-side manager for SimpleCPUOffloadConnector. **Symbols:** `BlockStoreMeta` (L69), `TransferMeta` (L86), `LoadRequestState` (L93), `StoreRequestState` (L102), `_StoreAdmission` (L112), `BoundaryStoreStats` (L121), `SimpleCPUOffloadScheduler` (L143), `__init__` (L146). |
| [`vllm/v1/simple_kv_offload/metadata.py#L16`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/metadata.py#L16) | Metadata for SimpleCPUOffloadConnector. **Symbols:** `SimpleCPUOffloadMetadata` (L16), `SimpleCPUOffloadWorkerMetadata` (L41), `aggregate` (L52). |
| [`vllm/v1/simple_kv_offload/metrics.py#L22`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/metrics.py#L22) | Prometheus metrics for SimpleCPUOffloadConnector. **Symbols:** `MetricName` (L22), `_MetricType` (L47), `_StatsKey` (L54), `SimpleCPUOffloadStats` (L64), `__post_init__` (L79), `reset` (L83), `_types` (L90), `_values` (L94). |
| [`vllm/v1/simple_kv_offload/sizing.py#L13`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/sizing.py#L13) | Shared sizing helpers for SimpleCPUOffloadConnector. **Symbols:** `num_offload_blocks` (L13), `gpu_total_bytes` (L25). |
| [`vllm/v1/simple_kv_offload/worker.py#L33`](../../../../OSS/vllm/vllm/v1/simple_kv_offload/worker.py#L33) | Worker-side handler for SimpleCPUOffloadConnector. **Symbols:** `SimpleCPUOffloadWorker` (L33), `__init__` (L36), `register_kv_caches` (L93), `_resolve_num_cpu_blocks` (L191), `_init_disk_mode` (L206), `_init_cpu_mode` (L234), `_alloc_cpu_caches` (L264), `shutdown` (L299). |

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

**Coverage ledger:** 10 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
