# Vllm / Platforms

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 9

## Component responsibility

This guide groups the tracked files owned by `vllm/platforms` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/platforms/__init__.py#L18`](../../../../OSS/vllm/vllm/platforms/__init__.py#L18) | Check to see if the vLLM version matches a substring. **Symbols:** `vllm_version_matches_substr` (L18), `tpu_platform_plugin` (L33), `cuda_platform_plugin` (L57), `cuda_is_jetson` (L94), `rocm_platform_plugin` (L108), `xpu_platform_plugin` (L143), `_is_amd_zen_cpu` (L165), `cpu_platform_plugin` (L174). |
| [`vllm/platforms/cpu.py#L44`](../../../../OSS/vllm/vllm/platforms/cpu.py#L44) | Return the CPU state backend selected by the model configuration. **Symbols:** `_cpu_mamba_backend` (L44), `get_max_threads` (L99), `CpuPlatform` (L108), `supported_dtypes` (L117), `check_runner_kv_caches_multi_layer` (L140), `get_device_name` (L144), `get_attn_backend_cls` (L148), `get_mla_prefill_backend_cls` (L202). |
| [`vllm/platforms/cuda.py#L56`](../../../../OSS/vllm/vllm/platforms/cuda.py#L56) | Code inside this file can safely assume cuda platform, e.g. importing **Symbols:** `_cuda_device_count_stateless` (L56), `_get_backend_priorities` (L82), `_backend_cls_path` (L182), `_get_attn_backend_class` (L187), `_BackendCandidate` (L191), `with_nvml_context` (L197), `wrapper` (L199), `_nvml_confidential_compute_enabled` (L210). |
| [`vllm/platforms/interface.py#L42`](../../../../OSS/vllm/vllm/platforms/interface.py#L42) | Set the physical GPU IDs assigned to this worker process. **Symbols:** `set_assigned_physical_gpu_ids` (L42), `get_assigned_physical_gpu_ids` (L63), `in_wsl` (L68), `PlatformEnum` (L73), `CpuArchEnum` (L85), `DeviceCapability` (L95), `__lt__` (L99), `__le__` (L104). |
| [`vllm/platforms/rocm.py#L99`](../../../../OSS/vllm/vllm/platforms/rocm.py#L99) | Get number of ROCm devices, caching based on the value of CUDA_VISIBLE_DEVICES **Symbols:** `_rocm_device_count_stateless` (L99), `_get_wsl_kernel_version` (L131), `_sync_hip_cuda_env_vars` (L140), `with_amdsmi_context` (L168), `wrapper` (L170), `_query_gcn_arch_from_amdsmi` (L181), `_query_total_memory_from_amdsmi` (L195), `_get_gcn_arch` (L202). |
| [`vllm/platforms/rocm_device_memory.py#L24`](../../../../OSS/vllm/vllm/platforms/rocm_device_memory.py#L24) | Free device memory corrected by amdgpu's exact VRAM count. **Symbols:** `_kfd_gpu_nodes` (L24), `_pci` (L41), `_unique_id` (L47), `find_vram_used_file` (L55), `_vram_used_file` (L108), `_read_used` (L130), `exact_free_memory` (L138). |
| [`vllm/platforms/tpu.py#L1`](../../../../OSS/vllm/vllm/platforms/tpu.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/platforms/xpu.py#L44`](../../../../OSS/vllm/vllm/platforms/xpu.py#L44) | Get memory info for a device, matching `torch.accelerator.get_memory_info`. **Symbols:** `get_mem_info_wrapper` (L44), `XPUPlatform` (L116), `import_kernels` (L148), `check_runner_kv_caches_multi_layer` (L154), `_get_flash_attn_path` (L158), `get_attn_backend_cls` (L179), `get_supported_vit_attn_backends` (L307), `get_vit_attn_backend` (L315). |
| [`vllm/platforms/zen_cpu.py#L12`](../../../../OSS/vllm/vllm/platforms/zen_cpu.py#L12) | CPU platform with AMD Zen (ZenDNN/zentorch) optimizations. **Symbols:** `ZenCpuPlatform` (L12), `is_zen_cpu` (L24), `supported_dtypes` (L31). |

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
