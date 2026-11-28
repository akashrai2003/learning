# Kernel operation wrappers: lplb

**Scope:** python/sglang/kernels/ops/lplb · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Python wrappers establish operation inputs, layouts, dtype and dispatch into JIT/AOT implementations; connect each family to a correctness oracle and benchmark. Nested directories are independent specialization families.

## How the files collaborate

Treat each wrapper as the semantic boundary: establish shape/stride/dtype/device constraints, locate dispatch and capability checks, follow JIT/AOT implementation, compare against an independent reference test, then benchmark the same selected branch. Do not infer kernel coverage from the operation filename alone.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/ops/lplb/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/kernels/ops/lplb/__init__.py#L1-L25) | .py | doc: LPLB (LP-based Load Balancer) JIT kernels for expert parallelism. |
| [python/sglang/kernels/ops/lplb/cuda_solver.py :L33-L57](../../../../OSS/sglang/python/sglang/kernels/ops/lplb/cuda_solver.py#L33-L57) | .py | doc: JIT-compiled CUDA Interior Point Method LP solver. defines: _sm_ver, _ipm_module, warmup, solve_ipm, _prep_module, prep_lp_inputs, _post_module, extract_log2phy_prob … |
| [python/sglang/kernels/ops/lplb/shmem_budget.py :L36-L50](../../../../OSS/sglang/python/sglang/kernels/ops/lplb/shmem_budget.py#L36-L50) | .py | doc: Shared-memory budget accounting for the fused IPM kernel. defines: shmem_bytes, assert_fits |
| [python/sglang/kernels/ops/lplb/torch_solver.py :L29-L53](../../../../OSS/sglang/python/sglang/kernels/ops/lplb/torch_solver.py#L29-L53) | .py | doc: IPM LP Solver entry point — dispatches to the fused JIT CUDA kernel. defines: _init_fused_backend, _unavailable_reason, warmup |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
