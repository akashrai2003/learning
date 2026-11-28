# Vllm / V1 / Executor

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 9

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/executor` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/executor/__init__.py#L1`](../../../../OSS/vllm/vllm/v1/executor/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/v1/executor/abstract.py#L44`](../../../../OSS/vllm/vllm/v1/executor/abstract.py#L44) | Raise if the worker's `profile` cannot accept the given overrides. **Symbols:** `_check_worker_profile_kwargs` (L44), `Executor` (L56), `get_class` (L67), `__init__` (L109), `_init_executor` (L129), `initialize_from_config` (L132), `compile_or_warm_up_model` (L136), `extensible_kv_cache_unsupported_reason` (L154). |
| [`vllm/v1/executor/cuda_checkpoint_executor.py#L23`](../../../../OSS/vllm/vllm/v1/executor/cuda_checkpoint_executor.py#L23) | Opt-in, single-node sleep executor preserving complete CUDA worker state. **Symbols:** `_serialized` (L23), `call` (L25), `_validate_nccl_checkpoint` (L32), `CUDACheckpointExecutor` (L49), `__init__` (L52), `_record` (L146), `collective_rpc` (L150), `check_health` (L198). |
| [`vllm/v1/executor/multiproc_executor.py#L85`](../../../../OSS/vllm/vllm/v1/executor/multiproc_executor.py#L85) | Carries a worker's KV connector output along with its failure. **Symbols:** `ExceptionWithKVConnectorOutput` (L85), `__init__` (L88), `FutureWrapper` (L93), `__init__` (L94), `result` (L114), `poll` (L124), `wait_briefly` (L133), `_wait_for_response` (L140). |
| [`vllm/v1/executor/ray_env_utils.py#L10`](../../../../OSS/vllm/vllm/v1/executor/ray_env_utils.py#L10) | Return driver env vars to propagate to Ray workers. **Symbols:** `get_driver_env_vars` (L10), `update_runtime_env_for_worker_import` (L23). |
| [`vllm/v1/executor/ray_executor_v2.py#L53`](../../../../OSS/vllm/vllm/v1/executor/ray_executor_v2.py#L53) | Handle for a Ray worker actor, compatible with MultiprocExecutor. **Symbols:** `RayWorkerHandle` (L53), `run` (L74), `RayWorkerProc` (L79), `__init__` (L108), `create_dist_init_method` (L130), `get_node_and_physical_gpu_ids` (L144), `initialize_worker` (L158), `_init_message_queues` (L193). |
| [`vllm/v1/executor/ray_utils.py#L43`](../../../../OSS/vllm/vllm/v1/executor/ray_utils.py#L43) | Returns True if Ray is available. **Symbols:** `ray_is_available` (L43), `assert_ray_available` (L48), `_verify_bundles` (L57), `build_actor_name` (L96), `get_bundles_for_indices` (L114), `get_bundles_sorted_by_node` (L143), `_sort_key` (L194), `_wait_until_pg_ready` (L203). |
| [`vllm/v1/executor/uniproc_executor.py#L32`](../../../../OSS/vllm/vllm/v1/executor/uniproc_executor.py#L32) | An executor that uses external launchers to launch engines, **Symbols:** `AsyncOutputFuture` (L32), `__init__` (L33), `result` (L38), `UniProcExecutor` (L51), `_init_executor` (L52), `_distributed_args` (L77), `collective_rpc` (L90), `execute_model` (L119). |
| [`vllm/v1/executor/vllm_net_devices.py#L26`](../../../../OSS/vllm/vllm/v1/executor/vllm_net_devices.py#L26) | GPU-to-NIC net-device mapping for RDMA transports (UCX, NVSHMEM, ...). **Symbols:** `normalize_pci` (L26), `parse_gpu_nic_mapping` (L67), `rdma_name_for_nic_pci` (L87), `parse_nic_selection_vars` (L120), `set_worker_gpu_nic_mapping` (L139), `set_worker_net_device` (L194). |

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
