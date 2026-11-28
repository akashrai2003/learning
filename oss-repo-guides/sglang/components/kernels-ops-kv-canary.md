# Kernel operation wrappers: kv canary

**Scope:** python/sglang/kernels/ops/kv_canary · **Tracked files:** 16 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 16 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/kv_canary/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/__init__.py#L1-L25) | .py | doc: KV-cache canary kernels: plan, write and verify canary slots, and scatter |
| [python/sglang/kernels/ops/kv_canary/_dispatch.py :L6-L12](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/_dispatch.py#L6-L12) | .py | defines: use_torch_reference |
| [python/sglang/kernels/ops/kv_canary/canary_info.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/canary_info.py#L14-L38) | .py | defines: launch_canary_info_kernel, _jit_canary_info_module |
| [python/sglang/kernels/ops/kv_canary/canary_info_ref.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/canary_info_ref.py#L15-L39) | .py | defines: launch_canary_info_kernel_torch_reference |
| [python/sglang/kernels/ops/kv_canary/consts.py :L37-L61](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/consts.py#L37-L61) | .py | defines: FailReason, RealKvHashMode, splitmix64, splitmix64_mix3, to_signed_int64, canary_chain_initial_hash, canary_chain_extend_hash, float_to_u32_bits … |
| [python/sglang/kernels/ops/kv_canary/plan/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/plan/__init__.py#L1-L1) | .py | Python implementation/support module; follow imports and callers. |
| [python/sglang/kernels/ops/kv_canary/plan/api.py :L19-L43](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/plan/api.py#L19-L43) | .py | defines: launch_canary_plan_kernels |
| [python/sglang/kernels/ops/kv_canary/plan/entries_kernel.py :L14-L38](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/plan/entries_kernel.py#L14-L38) | .py | defines: _jit_plan_entries_module, launch_plan_entries_kernel |
| [python/sglang/kernels/ops/kv_canary/plan/offsets_kernel.py :L32-L56](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/plan/offsets_kernel.py#L32-L56) | .py | defines: launch_plan_offsets_kernel, _validate_offsets_kernel_inputs, _plan_offsets_kernel, _exclusive_offsets_and_total, _plan_verify_offsets, _plan_write_offsets |
| [python/sglang/kernels/ops/kv_canary/plan/utils.py :L10-L34](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/plan/utils.py#L10-L34) | .py | defines: _resolve_swa_lut, _require_dtype, _require_1d, _require_2d, _require_len, _require_min_len, _require_same_device, _compute_window_start … |
| [python/sglang/kernels/ops/kv_canary/plan_ref.py :L12-L36](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/plan_ref.py#L12-L36) | .py | defines: launch_canary_plan_kernels_torch_reference, _write_num_valid_and_enable, _swa_translate_slot, _materialize_verify_entries, _materialize_write_metadata |
| [python/sglang/kernels/ops/kv_canary/scatter_req_token_ids.py :L15-L39](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/scatter_req_token_ids.py#L15-L39) | .py | defines: launch_scatter_req_token_ids_kernel, _scatter_req_token_ids_kernel |
| [python/sglang/kernels/ops/kv_canary/verify.py :L20-L44](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/verify.py#L20-L44) | .py | defines: CanaryLaunchTag, _assert_contiguous, RealKvSource, VerifyOrWriteContext, VerifyPlan, launch_canary_verify_kernel, _jit_canary_verify_module, _build_real_kv_source_abi |
| [python/sglang/kernels/ops/kv_canary/verify_ref.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/verify_ref.py#L22-L46) | .py | defines: launch_canary_verify_kernel_torch_reference, compute_slot_hash, _MaterializedRealKvSource, materialize_real_kv_sources, _compute_real_kv_hash_scalar, _splitmix64_fold_bytes_scalar |
| [python/sglang/kernels/ops/kv_canary/write.py :L22-L46](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/write.py#L22-L46) | .py | defines: WritePlan, launch_canary_write_kernel, _jit_canary_write_module |
| [python/sglang/kernels/ops/kv_canary/write_ref.py :L21-L45](../../../../OSS/sglang/python/sglang/kernels/ops/kv_canary/write_ref.py#L21-L45) | .py | defines: launch_canary_write_kernel_torch_reference |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
