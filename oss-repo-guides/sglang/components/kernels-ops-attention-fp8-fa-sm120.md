# Kernel operation wrappers: attention/fp8 fa sm120

**Scope:** python/sglang/kernels/ops/attention/fp8_fa_sm120 · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/fp8_fa_sm120/__init__.py :L1-L6](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fp8_fa_sm120/__init__.py#L1-L6) | .py | doc: SM120 FP8 attention: CuTe-DSL kernel, fused Triton prep and the per-call entry point. |
| [python/sglang/kernels/ops/attention/fp8_fa_sm120/fused_prep.py :L28-L52](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fp8_fa_sm120/fused_prep.py#L28-L52) | .py | doc: Fused FP8 preparation for the SM120 kernel: two Triton passes into the workspace. defines: _divide_rn, _load_tile, _quantize, _head_amax_qkv, _head_scales, _pack_qkv, fused_prepare |
| [python/sglang/kernels/ops/attention/fp8_fa_sm120/kernel.py :L42-L66](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fp8_fa_sm120/kernel.py#L42-L66) | .py | doc: FP8 flash-attention forward for SM120 in CuTe-DSL: E4M3 QK and PV, FP32 softmax. defines: _make_gmem_tiled_copy, _block_scaled_mma_supported, _make_unit_scale_fragment_A, _make_unit_sc… |
| [python/sglang/kernels/ops/attention/fp8_fa_sm120/plan.py :L36-L60](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fp8_fa_sm120/plan.py#L36-L60) | .py | doc: FP8 attention on SGLang's [S, H, 128] strided BF16 views. defines: validate_inputs, kernel_key, Workspace, _allocate_workspace, _kernel_views, fp8_attention, _fp8_attention |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
