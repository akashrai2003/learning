# SRT platforms

**Scope:** python/sglang/srt/platforms · **Tracked files:** 12 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/platforms/__init__.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/platforms/__init__.py#L38-L62) | .py | doc: SGLang Platform Discovery and Lazy Initialization. defines: _is_cuda_available, _is_rocm_available, _is_cpu_available, _is_npu_available, _is_xpu_available, _is_musa_available, _is_mps… |
| [python/sglang/srt/platforms/cpu.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/platforms/cpu.py#L19-L43) | .py | doc: CPU device operations for the SRT platform layer. defines: CpuDeviceMixin, CpuSRTPlatform |
| [python/sglang/srt/platforms/cuda.py :L20-L44](../../../../OSS/sglang/python/sglang/srt/platforms/cuda.py#L20-L44) | .py | doc: CUDA device operations for the SRT platform layer. defines: CudaDeviceMixin, CudaSRTPlatform |
| [python/sglang/srt/platforms/device_mixin.py :L40-L64](../../../../OSS/sglang/python/sglang/srt/platforms/device_mixin.py#L40-L64) | .py | doc: Shared device abstraction for SGLang platforms. defines: PlatformEnum, CpuArchEnum, DeviceCapability, DeviceMixin |
| [python/sglang/srt/platforms/interface.py :L54-L78](../../../../OSS/sglang/python/sglang/srt/platforms/interface.py#L54-L78) | .py | doc: SGLang SRT Hardware Platform Abstraction. defines: PlatformCapabilities, SRTPlatform, require_out_of_tree_impl, reject_out_of_tree_path |
| [python/sglang/srt/platforms/mlu.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/platforms/mlu.py#L18-L42) | .py | doc: Cambricon MLU device operations for the SRT platform layer. defines: MluDeviceMixin, MluSRTPlatform |
| [python/sglang/srt/platforms/mps.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/platforms/mps.py#L16-L40) | .py | doc: Apple MPS support for SRT's in-tree platform layer. defines: _recommended_working_set_size, MpsDeviceMixin, MpsSRTPlatform |
| [python/sglang/srt/platforms/musa.py :L13-L27](../../../../OSS/sglang/python/sglang/srt/platforms/musa.py#L13-L27) | .py | doc: MUSA identity and capabilities for the SRT platform layer. defines: MusaDeviceMixin, MusaSRTPlatform |
| [python/sglang/srt/platforms/npu.py :L15-L39](../../../../OSS/sglang/python/sglang/srt/platforms/npu.py#L15-L39) | .py | doc: NPU device operations for the SRT platform layer. defines: NPUDeviceMixin, NPUSRTPlatform |
| [python/sglang/srt/platforms/rocm.py :L14-L32](../../../../OSS/sglang/python/sglang/srt/platforms/rocm.py#L14-L32) | .py | doc: ROCm device operations for the SRT platform layer. defines: RocmDeviceMixin, RocmSRTPlatform |
| [python/sglang/srt/platforms/sail.py :L20-L42](../../../../OSS/sglang/python/sglang/srt/platforms/sail.py#L20-L42) | .py | doc: SAIL device operations for the SRT platform layer. defines: is_sail_available, SailDeviceMixin, SailSRTPlatform |
| [python/sglang/srt/platforms/xpu.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/platforms/xpu.py#L18-L42) | .py | doc: XPU device operations for the SRT platform layer. defines: XpuDeviceMixin, XpuSRTPlatform |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
