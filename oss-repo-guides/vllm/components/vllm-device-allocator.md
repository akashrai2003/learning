# Vllm / Device Allocator

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `vllm/device_allocator` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/device_allocator/__init__.py#L22`](../../../../OSS/vllm/vllm/device_allocator/__init__.py#L22) | Weights allocations whose live tensors all start at these addresses. **Symbols:** `AllocationData` (L22), `discardable_allocations` (L29), `MemAllocator` (L47), `use_memory_pool` (L48), `sleep` (L50), `discard` (L56), `wake_up` (L58), `get_current_usage` (L60). |
| [`vllm/device_allocator/alloc_conf.py#L36`](../../../../OSS/vllm/vllm/device_allocator/alloc_conf.py#L36) | Helpers for reading and editing PyTorch's allocator configuration. **Symbols:** `alloc_conf_from_env` (L36), `live_alloc_conf` (L48), `current_alloc_conf` (L66), `conf_flag_enabled` (L72), `with_conf_flag` (L81), `expandable_segments_enabled_from_env` (L93), `expandable_segments_enabled` (L99), `set_alloc_conf` (L115). |
| [`vllm/device_allocator/cumem.py#L62`](../../../../OSS/vllm/vllm/device_allocator/cumem.py#L62) | A singleton class that manages a memory pool for CUDA tensors. **Symbols:** `CuMemAllocator` (L62), `get_instance` (L97), `_shutdown_singleton` (L111), `__init__` (L120), `_create_and_map` (L131), `_unmap_and_release` (L135), `_create_cpu_backup` (L139), `_release_cpu_backup` (L155). |
| [`vllm/device_allocator/sleep_mode_backend.py#L36`](../../../../OSS/vllm/vllm/device_allocator/sleep_mode_backend.py#L36) | Pluggable sleep-mode backends (RFC #34303). **Symbols:** `SleepModeBackend` (L36), `suspend` (L45), `resume` (L57), `discard` (L65), `is_supported` (L73), `CuMemBackend` (L78), `_get_allocator` (L86), `suspend` (L96). |
| [`vllm/device_allocator/xpumem.py#L39`](../../../../OSS/vllm/vllm/device_allocator/xpumem.py#L39) | A singleton pluggable allocator helper for XPU. **Symbols:** `_xpu_memory_module` (L39), `_supports_xpu_mem_pool` (L46), `_xpu_memcpy_sync` (L50), `_to_i64_ptr` (L57), `get_pluggable_allocator` (L71), `create_and_allocate` (L88), `unmap_and_release` (L94), `use_memory_pool_with_allocator` (L101). |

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
