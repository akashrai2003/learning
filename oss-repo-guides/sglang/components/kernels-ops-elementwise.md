# Kernel operation wrappers: elementwise

**Scope:** python/sglang/kernels/ops/elementwise · **Tracked files:** 15 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 15 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/elementwise/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/__init__.py#L1-L25) | .py | doc: Generic elementwise / fused-pointwise kernels. |
| [python/sglang/kernels/ops/elementwise/add3.py :L27-L51](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/add3.py#L27-L51) | .py | doc: CUDA JIT elementwise 3-way add: out = bf16(bf16(a + b) + c). defines: _jit_add3_module, covered, add3 |
| [python/sglang/kernels/ops/elementwise/add_constant.py :L14-L28](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/add_constant.py#L14-L28) | .py | defines: _jit_add_constant_module, add_constant |
| [python/sglang/kernels/ops/elementwise/beam_fused.py :L17-L41](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/beam_fused.py#L17-L41) | .py | doc: Beam attention gate with activation-dtype bias and sigmoid rounding. defines: _fused_attention_gate_kernel, _fake_attention_gate, _eager_sigmoid, fused_attention_gate, BeamAttentionGat… |
| [python/sglang/kernels/ops/elementwise/elementwise.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/elementwise.py#L14-L38) | .py | defines: _fused_sigmoid_mul_kernel, fused_sigmoid_mul, _sigmoid_gate_mul_broadcast_kernel, sigmoid_gate_mul_broadcast, _fused_gate_sigmoid_mul_add_kernel, _launch_fused_gate_sigmoid_mul, fu… |
| [python/sglang/kernels/ops/elementwise/hc_combine.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/hc_combine.py#L19-L43) | .py | defines: _jit_hc_combine_module, hc_combine, _get_partials, hc_combine_split |
| [python/sglang/kernels/ops/elementwise/hc_combine_decode.py :L13-L37](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/hc_combine_decode.py#L13-L37) | .py | doc: Separate HC gate preparation and combine, with optional next-branch norm. defines: _jit_module, hc_combine_gate, hc_combine_apply, hc_combine_apply_norm |
| [python/sglang/kernels/ops/elementwise/inkling2_loop.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/inkling2_loop.py#L12-L36) | .py | defines: _controller_norm, _controller_down, _controller_mix, _sm_count, _max_shared_mem, _stacked, message_controllers |
| [python/sglang/kernels/ops/elementwise/inkling2_residual_add.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/inkling2_residual_add.py#L9-L33) | .py | defines: _residual_add_kernel, residual_add |
| [python/sglang/kernels/ops/elementwise/mla_output_gate.py :L25-L49](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/mla_output_gate.py#L25-L49) | .py | doc: CUDA JIT K3 MLA output gate: out = x * sigmoid(gate) in one kernel. defines: _jit_mla_output_gate_module, covered, kimi_k3_mla_output_gate |
| [python/sglang/kernels/ops/elementwise/qwen4_gate.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/qwen4_gate.py#L14-L38) | .py | defines: _qwen4_gate_value_kernel, can_fuse_qwen4_gate_value, fused_qwen4_gate_value, _qwen4_gate_reduce_kernel, can_fuse_qwen4_gate_reduce, fused_qwen4_gate_reduce |
| [python/sglang/kernels/ops/elementwise/row_scale.py :L25-L49](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/row_scale.py#L25-L49) | .py | doc: Per-row scale ``out[row, :] = bf16(fp32(x[row, :]) * tau[row])``: the CUDA-JIT defines: _jit_row_scale_module, row_scale_bf16, _apply_log_scaling_tau_kernel, apply_log_scaling_tau |
| [python/sglang/kernels/ops/elementwise/row_sum.py :L29-L53](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/row_sum.py#L29-L53) | .py | doc: Row sum over [N, K] fp32, bitwise-identical to ``sglang.test.kernels.triton_sum``. defines: _jit_module, row_sum |
| [python/sglang/kernels/ops/elementwise/sam_rel_pos_bias.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/sam_rel_pos_bias.py#L21-L45) | .py | doc: SAM relative-position bias kernel wrapper. defines: _jit_sam_rel_pos_bias_module, _platform_supported, can_use_sam_rel_pos_bias, sam_rel_pos_bias |
| [python/sglang/kernels/ops/elementwise/window_unpartition_add.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/elementwise/window_unpartition_add.py#L21-L45) | .py | doc: Fused SAM window-unpartition and residual-add kernel wrapper. defines: _jit_window_unpartition_add_module, _platform_supported, can_use_window_unpartition_add, window_unpartition_add |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
