# JIT kernels: csrc/kv canary

**Scope:** python/sglang/kernels/jit/csrc/kv_canary · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/kv_canary/canary_common.cuh :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kv_canary/canary_common.cuh#L13-L37) | .cuh | Native symbols: RealKvSourceHandle, ViolationSink, ViolationRow |
| [python/sglang/kernels/jit/csrc/kv_canary/canary_info.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kv_canary/canary_info.cuh#L19-L43) | .cuh | Native symbols: CanaryInfoKernelParams, canary_info_kernel |
| [python/sglang/kernels/jit/csrc/kv_canary/canary_plan_entries.cuh :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kv_canary/canary_plan_entries.cuh#L15-L39) | .cuh | Native symbols: PlanEntriesParams, PlanEntriesKernel, plan_entries_persistent_kernel |
| [python/sglang/kernels/jit/csrc/kv_canary/canary_verify.cuh :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kv_canary/canary_verify.cuh#L21-L45) | .cuh | Native symbols: VerifyKernelParams, CanaryVerifyKernel, canary_verify_kernel |
| [python/sglang/kernels/jit/csrc/kv_canary/canary_write.cuh :L20-L44](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kv_canary/canary_write.cuh#L20-L44) | .cuh | Native symbols: WriteKernelParams, canary_write_kernel |
| [python/sglang/kernels/jit/csrc/kv_canary/consts.cuh :L35-L59](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/kv_canary/consts.cuh#L35-L59) | .cuh | Native symbols: class |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
