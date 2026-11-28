# JIT kernels: csrc/qprep bf16 fp8 sm90

**Scope:** python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90 · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90/entry.cuh :L30-L54](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90/entry.cuh#L30-L54) | .cuh | Native symbols: qprep_bf16_fp8_dispatch |
| [python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90/kernel.cuh :L85-L109](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90/kernel.cuh#L85-L109) | .cuh | Native symbols: QprepBf16Fp8Kernel, SharedStorage, ceil_div_i, createpolicy_evict_last, createpolicy_evict_first, cp_async_16_zfill, cp_async_16, f32x2_to_e4m3x2_rn_satfinite |
| [python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90/params.h :L26-L50](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90/params.h#L26-L50) | .h | Native symbols: QprepBf16Fp8Sm90Params |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
