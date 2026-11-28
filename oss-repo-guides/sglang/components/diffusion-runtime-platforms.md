# Diffusion runtime: platforms

**Scope:** python/sglang/multimodal_gen/runtime/platforms · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Launcher, loader, pipeline, stages and model components collaborate through runtime contracts. Follow a request from config/model selection through stages to output, including residency/offload and output materialization.

## How the files collaborate

The diffusion request selects a model/config, constructs components and stage executors, runs preprocessing/denoising/decoding stages, and materializes output. Follow component residency and device/stream transitions as well as stage contracts; check how cancellation, offload and model-specific pipelines alter the generic path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/runtime/platforms/__init__.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/__init__.py#L40-L64) | .py | defines: cuda_platform_plugin, mps_platform_plugin, cpu_platform_plugin, rocm_platform_plugin, npu_platform_plugin, musa_platform_plugin, xpu_platform_plugin, _PlatformSelection … |
| [python/sglang/multimodal_gen/runtime/platforms/aiter.py :L1-L8](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/aiter.py#L1-L8) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/multimodal_gen/runtime/platforms/cpu.py :L37-L61](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/cpu.py#L37-L61) | .py | defines: CpuPlatform |
| [python/sglang/multimodal_gen/runtime/platforms/cuda.py :L49-L73](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/cuda.py#L49-L73) | .py | doc: Code inside this file can safely assume cuda platform, e.g. importing defines: _device_is_integrated, device_id_to_physical_device_id, with_nvml_context, _CudaAttentionBackendResolver,… |
| [python/sglang/multimodal_gen/runtime/platforms/interface.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/interface.py#L28-L52) | .py | defines: AttentionBackendEnum, PlatformEnum, CpuArchEnum, DeviceCapability, Platform |
| [python/sglang/multimodal_gen/runtime/platforms/mps.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/mps.py#L21-L45) | .py | defines: MpsPlatform |
| [python/sglang/multimodal_gen/runtime/platforms/musa.py :L36-L60](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/musa.py#L36-L60) | .py | doc: This file is a platform abstraction for MThreads (MUSA) GPUs, defines: device_id_to_physical_device_id, with_mtml_context, MusaPlatformBase, MtmlMusaPlatform, NonMtmlMusaPlatform |
| [python/sglang/multimodal_gen/runtime/platforms/npu.py :L20-L44](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/npu.py#L20-L44) | .py | defines: NPUPlatformBase |
| [python/sglang/multimodal_gen/runtime/platforms/plugins.py :L28-L52](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/plugins.py#L28-L52) | .py | defines: _OnceState, _Once, HookRegistry, plugin_hook, _discard_hooks_from_source, _get_excluded_dists, _discover, _require_hooks_applied … |
| [python/sglang/multimodal_gen/runtime/platforms/rocm.py :L38-L62](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/rocm.py#L38-L62) | .py | doc: This file is a platform abstraction for ROCm GPUs, defines: RocmPlatform |
| [python/sglang/multimodal_gen/runtime/platforms/xpu.py :L18-L42](../../../../OSS/sglang/python/sglang/multimodal_gen/runtime/platforms/xpu.py#L18-L42) | .py | defines: XpuPlatform |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
