# Hardware backend: gpu

**Scope:** python/sglang/srt/hardware_backend/gpu · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Platform adapters implement shared worker, attention, memory, and kernel contracts. Trace capability detection through backend selection and a device-specific test.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/hardware_backend/gpu/quantization/awq_kernels.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/hardware_backend/gpu/quantization/awq_kernels.py#L32-L56) | .py | defines: _unsupported_awq_dequantize, AWQLinearKernel, AWQMarlinLinearKernel, AWQMoEKernel |
| [python/sglang/srt/hardware_backend/gpu/quantization/gptq_kernels.py :L39-L63](../../../../OSS/sglang/python/sglang/srt/hardware_backend/gpu/quantization/gptq_kernels.py#L39-L63) | .py | defines: _unsupported_kernel, MarlinLinearLayerConfig, gptq_marlin_moe_repack, GPTQMarlinLinearKernel, GPTQMarlinMoEKernel |
| [python/sglang/srt/hardware_backend/gpu/quantization/gptq_triton_kernels.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/hardware_backend/gpu/quantization/gptq_triton_kernels.py#L29-L53) | .py | doc: GPTQ int4 dense linear for ROCm (no Marlin). defines: GPTQTritonLinearKernel |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
