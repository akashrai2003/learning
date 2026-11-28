# JIT kernels: csrc/fast-hadamard-transform

**Scope:** python/sglang/kernels/jit/csrc/fast-hadamard-transform · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/fast-hadamard-transform/code_gen.py :L161-L185](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/fast-hadamard-transform/code_gen.py#L161-L185) | .py | defines: string_to_array, array_code_gen, main |
| [python/sglang/kernels/jit/csrc/fast-hadamard-transform/fast_hadamard_transform.h :L10-L24](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/fast-hadamard-transform/fast_hadamard_transform.h#L10-L24) | .h | Native symbols: HadamardParamsBase |
| [python/sglang/kernels/jit/csrc/fast-hadamard-transform/fast_hadamard_transform_common.h :L15-L39](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/fast-hadamard-transform/fast_hadamard_transform_common.h#L15-L39) | .h | Native symbols: uint8, BytesToType, SumOp, Allreduce, operator, hadamard_mult_thread, hadamard_mult_warp |
| [python/sglang/kernels/jit/csrc/fast-hadamard-transform/fast_hadamard_transform_special.h :L11-L35](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/fast-hadamard-transform/fast_hadamard_transform_special.h#L11-L35) | .h | Native symbols: hadamard_mult_thread_12, hadamard_mult_thread_20, hadamard_mult_thread_28, hadamard_mult_thread_40 |
| [python/sglang/kernels/jit/csrc/fast-hadamard-transform/hadamard_jit.cuh :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/fast-hadamard-transform/hadamard_jit.cuh#L27-L51) | .cuh | Native symbols: FastHadamardKernelTraits, FastHadamardMNKernelTraits, HadamardKernel, Hadamard12NKernel, Hadamard20NKernel, Hadamard28NKernel, Hadamard40NKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/fast-hadamard-transform/static_switch.h :L1-L25](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/fast-hadamard-transform/static_switch.h#L1-L25) | .h | Native source/header; connect binding, launcher, build rule, and test. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
