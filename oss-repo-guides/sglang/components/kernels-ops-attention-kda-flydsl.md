# Kernel operation wrappers: attention/kda flydsl

**Scope:** python/sglang/kernels/ops/attention/kda_flydsl · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/kda_flydsl/__init__.py :L1-L15](../../../../OSS/sglang/python/sglang/kernels/ops/attention/kda_flydsl/__init__.py#L1-L15) | .py | doc: SGLang-maintained Kimi-K3 FlyDSL specializations. |
| [python/sglang/kernels/ops/attention/kda_flydsl/kernels/__init__.py](../../../../OSS/sglang/python/sglang/kernels/ops/attention/kda_flydsl/kernels/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/ops/attention/kda_flydsl/kernels/kimi_k3_kda_decode_fb.py :L39-L63](../../../../OSS/sglang/python/sglang/kernels/ops/attention/kda_flydsl/kernels/kimi_k3_kda_decode_fb.py#L39-L63) | .py | doc: FlyDSL Kimi-K3 KDA decode with a fused head-local f_b projection. defines: _fdot2_f32_bf16, create_kimi_k3_kda_decode_fb_kernel |
| [python/sglang/kernels/ops/attention/kda_flydsl/kimi_k3_kda_decode.py :L24-L48](../../../../OSS/sglang/python/sglang/kernels/ops/attention/kda_flydsl/kimi_k3_kda_decode.py#L24-L48) | .py | doc: High-level API for the fused Kimi-K3 KDA decode specialization. defines: _fb_build_options, _rocm_arch, is_flydsl_kimi_k3_kda_decode_supported, _check_tensor, _check_same_device, _vali… |
| [python/sglang/kernels/ops/attention/kda_flydsl/source.py :L6-L10](../../../../OSS/sglang/python/sglang/kernels/ops/attention/kda_flydsl/source.py#L6-L10) | .py | doc: Import SGLang-vendored or upstream AITER Kimi-K3 FlyDSL operators. defines: load_module |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
