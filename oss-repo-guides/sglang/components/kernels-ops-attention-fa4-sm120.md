# Kernel operation wrappers: attention/fa4 sm120

**Scope:** python/sglang/kernels/ops/attention/fa4_sm120 · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/attention/fa4_sm120/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/__init__.py#L1-L1) | .py | doc: SGLang-owned FlashAttention-4 kernels and launch policy for SM120. |
| [python/sglang/kernels/ops/attention/fa4_sm120/dispatch.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/dispatch.py#L14-L38) | .py | doc: Lightweight dispatch bridge for SGLang-owned SM120 FA4 kernels. defines: get_forward_host, resolve_runtime_policy, get_forward_arch, try_cached_paged, try_cached_varlen |
| [python/sglang/kernels/ops/attention/fa4_sm120/flash_fwd.py :L71-L95](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/flash_fwd.py#L71-L95) | .py | defines: FlashAttentionForwardSm120 |
| [python/sglang/kernels/ops/attention/fa4_sm120/flash_fwd_decode.py :L35-L59](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/flash_fwd_decode.py#L35-L59) | .py | doc: End-to-end transposed SM120 paged-decode specialization. defines: FlashAttentionForwardSm120DecodeTranspose |
| [python/sglang/kernels/ops/attention/fa4_sm120/paged_kv.py :L16-L40](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/paged_kv.py#L16-L40) | .py | defines: Sm120PagedKVManager |
| [python/sglang/kernels/ops/attention/fa4_sm120/policy.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/policy.py#L15-L39) | .py | doc: Pure workload qualification shared by the SM120 FA4 host and kernel. defines: visible_decode_seqlen_k, low_hd_paged_decode_tile_m, is_low_hd_paged_decode_tile |
| [python/sglang/kernels/ops/attention/fa4_sm120/runtime.py :L61-L85](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/runtime.py#L61-L85) | .py | doc: Host-side policy and launch state for the SM120 forward kernel. defines: Sm120ForwardConfig, Sm120ForwardPlan, _VarlenLaunchPlan, _PagedLaunchPlan, _DecodeHardware, _get_decode_hardwar… |
| [python/sglang/kernels/ops/attention/fa4_sm120/scheduler.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/attention/fa4_sm120/scheduler.py#L19-L43) | .py | doc: Schedulers owned by the SGLang SM120 FA4 implementation. defines: Sm120UniformBatchScheduler |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
