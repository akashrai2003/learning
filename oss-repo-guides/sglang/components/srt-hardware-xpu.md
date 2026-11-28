# Hardware backend: xpu

**Scope:** python/sglang/srt/hardware_backend/xpu · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Platform adapters implement shared worker, attention, memory, and kernel contracts. Trace capability detection through backend selection and a device-specific test.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/hardware_backend/xpu/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/xpu/attention/__init__.py](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/attention/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/xpu/graph_runner/__init__.py](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/graph_runner/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/hardware_backend/xpu/graph_runner/xpu_full_graph_backend.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/graph_runner/xpu_full_graph_backend.py#L38-L62) | .py | doc: FullXPUGraphBackend — Intel XPU full-graph capture (torch.xpu.XPUGraph). defines: _allocate_output_buffer, _output_fits_buffer, _copy_output_to_buffer, FullXPUGraphBackend |
| [python/sglang/srt/hardware_backend/xpu/graph_runner/xpu_graph_runner.py :L35-L59](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/graph_runner/xpu_graph_runner.py#L35-L59) | .py | doc: Run the model with xpu graph and torch.compile. defines: register_fake_ops, XPUGraphRunner |
| [python/sglang/srt/hardware_backend/xpu/kernels/fla/chunk_delta_h.py :L34-L58](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/kernels/fla/chunk_delta_h.py#L34-L58) | .py | defines: chunk_gated_delta_rule_fwd_kernel_h_blockdim64_k_loop, chunk_gated_delta_rule_fwd_h |
| [python/sglang/srt/hardware_backend/xpu/kernels/fla/chunk_fwd.py :L31-L55](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/kernels/fla/chunk_fwd.py#L31-L55) | .py | defines: chunk_gated_delta_rule_fwd_kkt_solve_kernel_low_reg, chunk_gated_delta_rule_fwd_intra |
| [python/sglang/srt/hardware_backend/xpu/kernels/fla/fused_sigmoid_gating_recurrent.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/kernels/fla/fused_sigmoid_gating_recurrent.py#L11-L35) | .py | defines: fused_sigmoid_gating_delta_rule_update |
| [python/sglang/srt/hardware_backend/xpu/quantization/__init__.py :L1-L2](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/quantization/__init__.py#L1-L2) | .py | doc: XPU (Intel GPU) quantization kernels. |
| [python/sglang/srt/hardware_backend/xpu/quantization/awq_kernels.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/quantization/awq_kernels.py#L22-L46) | .py | doc: AWQ int4 dense linear for Intel XPU. defines: AWQXPULinearKernel |
| [python/sglang/srt/hardware_backend/xpu/quantization/compressed_tensors_wna16_kernels.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/quantization/compressed_tensors_wna16_kernels.py#L22-L46) | .py | doc: compressed-tensors WNA16 int4 dense linear for Intel XPU. defines: CompressedTensorsWNA16XPULinearKernel |
| [python/sglang/srt/hardware_backend/xpu/quantization/gptq_kernels.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/quantization/gptq_kernels.py#L23-L47) | .py | doc: GPTQ int4 dense linear for Intel XPU. defines: GPTQXPULinearKernel |
| [python/sglang/srt/hardware_backend/xpu/quantization/int4pack_utils.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/hardware_backend/xpu/quantization/int4pack_utils.py#L17-L41) | .py | doc: Helpers for lowering GPTQ/AWQ int4 weights to the torch XPU int4pack layout. defines: pack_int4_to_uint8, unpack_awq_to_codes, _nibble_shifts, unpack_gptq_qweight, unpack_compressed_te… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
