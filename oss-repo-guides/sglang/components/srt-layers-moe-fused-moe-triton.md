# SRT layers: moe / fused moe triton

**Scope:** python/sglang/srt/layers/moe/fused_moe_triton · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Walk router output and expert indices into runner selection, workspace/dispatch, grouped expert GEMM, and output combine. Runner choice depends on platform, dtype, shape, parallelism and available extensions; compare fallback and optimized paths, then trace a correctness test and a benchmark for the same dispatch branch.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/moe/fused_moe_triton/__init__.py :L1-L23](../../../../OSS/sglang/python/sglang/srt/layers/moe/fused_moe_triton/__init__.py#L1-L23) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/srt/layers/moe/fused_moe_triton/aiter_mxfp4_w4a8_moe.py :L66-L90](../../../../OSS/sglang/python/sglang/srt/layers/moe/fused_moe_triton/aiter_mxfp4_w4a8_moe.py#L66-L90) | .py | defines: _gather_pad_static_fp8_kernel, _gather_pad_static_fp8, _import_aiter_w4a8, build_ep_expert_map, _ep_routing, _interleave_gate_up, prepare_w4a8_gfx1250_weights, aiter_w4a8_gfx1250_f… |
| [python/sglang/srt/layers/moe/fused_moe_triton/fused_marlin_moe.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/moe/fused_moe_triton/fused_marlin_moe.py#L30-L54) | .py | defines: _tl_tanh, _situ_and_mul_kernel, situ_and_mul, get_scalar_type, swiglu_limit_func, fused_marlin_moe |
| [python/sglang/srt/layers/moe/fused_moe_triton/layer.py :L108-L132](../../../../OSS/sglang/python/sglang/srt/layers/moe/fused_moe_triton/layer.py#L108-L132) | .py | defines: _fuses_routed_scaling_factor_in_topk, _validate_gluon_quant_method, _copy_weight_view_before_h2d, _maybe_copy_weight_view_before_h2d, _weight_layout_method, _get_deepep_comm_group,… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
