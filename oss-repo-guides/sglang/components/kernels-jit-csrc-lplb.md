# JIT kernels: csrc/lplb

**Scope:** python/sglang/kernels/jit/csrc/lplb · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/lplb/dispatch_probability.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/lplb/dispatch_probability.cuh#L34-L58) | .cuh | Native symbols: dispatch_probability_kernel, dispatch_probability |
| [python/sglang/kernels/jit/csrc/lplb/ipm.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/lplb/ipm.cuh#L34-L58) | .cuh | Native symbols: ipm_smem, cholesky_factor, cholesky_apply, cholesky_solve, matmul_NT, matmul_NN, ipm_solve_kernel, ipm_solve |
| [python/sglang/kernels/jit/csrc/lplb/lp_post.cuh :L31-L55](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/lplb/lp_post.cuh#L31-L55) | .cuh | Native symbols: lp_post_kernel, lp_post |
| [python/sglang/kernels/jit/csrc/lplb/lp_prep.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/lplb/lp_prep.cuh#L34-L58) | .cuh | Native symbols: lp_prep_kernel, lp_prep |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
