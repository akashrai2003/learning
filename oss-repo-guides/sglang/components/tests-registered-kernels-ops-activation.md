# Registered tests: kernels/ops/activation

**Scope:** test/registered/kernels/ops/activation · **Tracked files:** 6 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/ops/activation/test_activation.py :L44-L68](../../../../OSS/sglang/test/registered/kernels/ops/activation/test_activation.py#L44-L68) | .py | defines: _reference, _tolerances, test_activation_correctness, test_activation_out_param, test_activation_filter_expert, test_activation_filter_expert_all_skipped, test_activation_filter_ex… |
| [test/registered/kernels/ops/activation/test_bias_gelu.py :L16-L32](../../../../OSS/sglang/test/registered/kernels/ops/activation/test_bias_gelu.py#L16-L32) | .py | defines: test_bias_gelu_tanh_is_bit_exact |
| [test/registered/kernels/ops/activation/test_fused_op_gpu_parity.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/ops/activation/test_fused_op_gpu_parity.py#L28-L52) | .py | doc: Every-backend-vs-native parity for BaseFusedOp ops on real GPU (RFC #29630). defines: _eligible, _close, test_silu_and_mul, _exact, test_beam_attention_gate, _bf16_ulps, test_beam_sand… |
| [test/registered/kernels/ops/activation/test_multimax.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/ops/activation/test_multimax.py#L26-L50) | .py | defines: _reference, test_multimax_matches_eager_bit_for_bit, test_multimax_keeps_non_finite_logits |
| [test/registered/kernels/ops/activation/test_situ_and_mul.py :L18-L42](../../../../OSS/sglang/test/registered/kernels/ops/activation/test_situ_and_mul.py#L18-L42) | .py | defines: _situ_reference, TestSituAndMul, TestSituAndMulCast |
| [test/registered/kernels/ops/activation/test_swiglu_mxfp8_swizzled.py :L29-L53](../../../../OSS/sglang/test/registered/kernels/ops/activation/test_swiglu_mxfp8_swizzled.py#L29-L53) | .py | doc: SwiGLU MXFP8 producers against ``flashinfer.mxfp8_quantize`` (or the DeepGEMM defines: test_silu_mul_mxfp8_is_byte_exact, _poison_scale_alloc, test_swiglu_oai_mxfp8_matches_eager_chain… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
