# Registered tests: kernels/ops/elementwise

**Scope:** test/registered/kernels/ops/elementwise · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/elementwise/test_add3.py :L15-L27](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_add3.py#L15-L27) | .py | doc: Bit-exact three-input addition. defines: TestAdd3 |
| [test/registered/kernels/ops/elementwise/test_add_constant.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_add_constant.py#L15-L39) | .py | defines: test_add_constant, test_add_constant_unaligned_input, test_add_constant_large_aligned_input, test_add_constant_large_unaligned_input |
| [test/registered/kernels/ops/elementwise/test_hc_combine.py :L15-L39](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_hc_combine.py#L15-L39) | .py | defines: _reference_hc_combine, _make_inputs, test_hc_combine_correctness, test_hc_combine_out_param, test_hc_combine_3d_input |
| [test/registered/kernels/ops/elementwise/test_inkling2_loop.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_inkling2_loop.py#L19-L43) | .py | doc: The fused loop message controllers must match the unfused op chain they replace defines: _reference, test_message_controllers_match_unfused_chain, test_message_controllers_any_rank, _c… |
| [test/registered/kernels/ops/elementwise/test_mla_output_gate.py :L16-L38](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_mla_output_gate.py#L16-L38) | .py | defines: TestMlaOutputGate |
| [test/registered/kernels/ops/elementwise/test_row_scale.py :L19-L43](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_row_scale.py#L19-L43) | .py | doc: The vectorized row-scale kernel must be BIT-identical to the triton defines: _triton_ref, test_row_scale_bitexact, test_dispatch_through_apply_log_scaling_tau |
| [test/registered/kernels/ops/elementwise/test_row_sum.py :L21-L32](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_row_sum.py#L21-L32) | .py | doc: row_sum must stay bit-identical to the tl.sum reference it replaces. defines: test_row_sum_matches_triton_sum_bitwise |
| [test/registered/kernels/ops/elementwise/test_sam_rel_pos_bias.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_sam_rel_pos_bias.py#L18-L42) | .py | doc: sam_rel_pos_bias must stay bit-identical to the eager decomposed-bias sum. defines: _inputs, test_sam_rel_pos_bias_bit_identity, test_query_chunks_stay_on_the_kernel, _strided_rel_w, _… |
| [test/registered/kernels/ops/elementwise/test_sigmoid_gate_mul.py :L14-L38](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_sigmoid_gate_mul.py#L14-L38) | .py | defines: reference_sigmoid_gate_mul, test_sigmoid_gate_mul_correctness, test_sigmoid_gate_mul_does_not_modify_inputs, test_sigmoid_gate_mul_output_dtype, test_sigmoid_gate_mul_contiguous_ou… |
| [test/registered/kernels/ops/elementwise/test_sigmoid_gate_mul_broadcast.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_sigmoid_gate_mul_broadcast.py#L25-L49) | .py | defines: test_sigmoid_gate_mul_broadcast_correctness, test_sigmoid_gate_mul_broadcast_does_not_modify_inputs, test_sigmoid_gate_mul_broadcast_output_dtype, test_sigmoid_gate_mul_broadcast_c… |
| [test/registered/kernels/ops/elementwise/test_window_unpartition_add.py :L20-L44](../../../../OSS/sglang/test/registered/kernels/ops/elementwise/test_window_unpartition_add.py#L20-L44) | .py | doc: window_unpartition_add must stay bit-identical to unpartition + residual add, defines: test_window_unpartition_add_bit_identity, _inputs, test_unsupported_inputs_take_the_eager_path |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
