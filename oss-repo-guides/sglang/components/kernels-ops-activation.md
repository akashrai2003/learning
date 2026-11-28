# Kernel operation wrappers: activation

**Scope:** python/sglang/kernels/ops/activation · **Tracked files:** 14 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 14 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/activation/__init__.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/activation/__init__.py#L28-L52) | .py | doc: Activation kernels. defines: SiluAndMulOp, silu_and_mul, situ_and_mul |
| [python/sglang/kernels/ops/activation/activation.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/activation/activation.py#L20-L44) | .py | defines: activation_module, _silu_rounding_table_supported, _silu_rounding_table, _run_activation_inplace, _run_activation_with_rounding_inplace, _run_silu_and_mul_with_rounding_inplace, _r… |
| [python/sglang/kernels/ops/activation/bias_gelu.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/activation/bias_gelu.py#L20-L44) | .py | defines: _jit_bias_gelu_tanh_module, _bias_gelu_tanh, bias_gelu_tanh |
| [python/sglang/kernels/ops/activation/gelu_and_mul_triton.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/ops/activation/gelu_and_mul_triton.py#L12-L36) | .py | defines: gelu_and_mul_kernel, gelu_and_mul_triton |
| [python/sglang/kernels/ops/activation/inkling2_swiglu_quant_lowm_sm120.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/activation/inkling2_swiglu_quant_lowm_sm120.py#L9-L33) | .py | defines: _require_sm12x, _swiglu_quant_module, nvfp4_swiglu_quant_bf16_lowm |
| [python/sglang/kernels/ops/activation/kimi_k3_situ_and_mul.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/activation/kimi_k3_situ_and_mul.py#L19-L43) | .py | defines: _make_name, _jit_situ_and_mul_module, situ_and_mul |
| [python/sglang/kernels/ops/activation/minimax_m3_swiglu.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/activation/minimax_m3_swiglu.py#L18-L42) | .py | doc: Fused SwiGLU-OAI (split layout) Triton kernels for MiniMax-M3. defines: _swiglu_oai_kernel, swiglu_oai_split, _swiglu_oai_mxfp8_quant_kernel, swiglu_oai_mxfp8_quant |
| [python/sglang/kernels/ops/activation/multimax.py :L31-L55](../../../../OSS/sglang/python/sglang/kernels/ops/activation/multimax.py#L31-L55) | .py | doc: The "multimax" logit activation in one pointwise launch. defines: _round_bf16, _relu, _multimax_kernel, multimax_torch, multimax |
| [python/sglang/kernels/ops/activation/silu_and_mul_block_quant.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/activation/silu_and_mul_block_quant.py#L24-L48) | .py | doc: Fused SwiGLU and blockwise FP8 quantization for MoE down projections with 128 < K < 256. defines: _silu_and_mul_block_quant_two_group_kernel, silu_and_mul_block_quant_two_group |
| [python/sglang/kernels/ops/activation/silu_and_mul_clamp.py :L18-L42](../../../../OSS/sglang/python/sglang/kernels/ops/activation/silu_and_mul_clamp.py#L18-L42) | .py | doc: SwiGLU with clamped branches, optionally fused with per-token-group quantization. defines: make_name, _jit_silu_mul_quant_contig_module, _jit_silu_and_mul_clamp_module, silu_and_mul_cl… |
| [python/sglang/kernels/ops/activation/silu_and_mul_clamp_hip.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/activation/silu_and_mul_clamp_hip.py#L20-L44) | .py | doc: ROCm SwiGLU with clamped branches in one launch, optionally quantized onto the fp8 grid. defines: _silu_and_mul_clamp_kernel, silu_and_mul_clamp_fp8_grid_supported, silu_and_mul_clamp_… |
| [python/sglang/kernels/ops/activation/silu_mul_fp8_group_quant.py :L9-L33](../../../../OSS/sglang/python/sglang/kernels/ops/activation/silu_mul_fp8_group_quant.py#L9-L33) | .py | doc: SiLU-and-mul fused with aiter's 1x128 fp8 activation quant (ROCm). defines: _silu_mul_fp8_group_quant_kernel, silu_mul_fp8_group_quant |
| [python/sglang/kernels/ops/activation/softcap.py :L8-L32](../../../../OSS/sglang/python/sglang/kernels/ops/activation/softcap.py#L8-L32) | .py | defines: softcap_inplace_logits_kernel, _softcap_logits, softcap_inplace_logits, softcap_to_float32_logits, cast_to_float32_logits, _gathered_softcap_logits_kernel, gathered_softcap_logits |
| [python/sglang/kernels/ops/activation/swiglu_mxfp8_swizzled.py :L25-L49](../../../../OSS/sglang/python/sglang/kernels/ops/activation/swiglu_mxfp8_swizzled.py#L25-L49) | .py | doc: SwiGLU producers of MXFP8: ``silu(gate) * up`` or the clamped SwiGLU-OAI, defines: _silu_mul_mxfp8_kernel, can_use_silu_mul_mxfp8, _swiglu_mxfp8, silu_mul_mxfp8, swiglu_oai_mxfp8, swig… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
