# Component 016: aten/src/ATen/native/cuda / direct files (file batch 2 of 2)

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 15 · **Common types:** `.cu` 11, `.cuh` 2, `.h` 2

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native/cuda`. This is file batch 2 of 2 from a larger flat family. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** This second file shard is the remainder of the direct CUDA native operator family, including special-function kernels. Trace wrapper-to-launch parameters and device math details for the target function, then compare common CPU behavior and numerical edge tests; the split is not a separate subsystem.

This page is one ledger shard of the larger family named in its title; the batch boundary is for path inventory only, not a claim of a separate architectural subsystem. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/cuda/vol2col.cuh` — vol2col_kernel()](<../../../../OSS/pytorch/aten/src/ATen/native/cuda/vol2col.cuh#L17>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/cuda/vol2col.cuh#L17)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`aten/src/ATen/native/cuda/modified_bessel_i0.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/modified_bessel_i0.cu) | CUDA source/header; notable declarations: special_modified_bessel_i0_stub |
| [`aten/src/ATen/native/cuda/modified_bessel_i1.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/modified_bessel_i1.cu) | CUDA source/header; notable declarations: special_modified_bessel_i1_stub |
| [`aten/src/ATen/native/cuda/modified_bessel_k0.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/modified_bessel_k0.cu) | CUDA source/header; notable declarations: special_modified_bessel_k0_stub |
| [`aten/src/ATen/native/cuda/modified_bessel_k1.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/modified_bessel_k1.cu) | CUDA source/header; notable declarations: special_modified_bessel_k1_stub |
| [`aten/src/ATen/native/cuda/reduction_template.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/reduction_template.cuh) | CUDA source/header; notable declarations: alignas, ReduceConfig, ReduceJitOp |
| [`aten/src/ATen/native/cuda/scaled_modified_bessel_k0.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/scaled_modified_bessel_k0.cu) | CUDA source/header; notable declarations: special_scaled_modified_bessel_k0_stub |
| [`aten/src/ATen/native/cuda/scaled_modified_bessel_k1.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/scaled_modified_bessel_k1.cu) | CUDA source/header; notable declarations: special_scaled_modified_bessel_k1_stub |
| [`aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_t.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_t.cu) | CUDA source/header; notable declarations: shifted_chebyshev_polynomial_t_stub |
| [`aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_u.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_u.cu) | CUDA source/header; notable declarations: shifted_chebyshev_polynomial_u_stub |
| [`aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_v.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_v.cu) | CUDA source/header; notable declarations: shifted_chebyshev_polynomial_v_stub |
| [`aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_w.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/shifted_chebyshev_polynomial_w.cu) | CUDA source/header; notable declarations: shifted_chebyshev_polynomial_w_stub |
| [`aten/src/ATen/native/cuda/spherical_bessel_j0.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/spherical_bessel_j0.cu) | CUDA source/header; notable declarations: special_spherical_bessel_j0_stub |
| [`aten/src/ATen/native/cuda/thread_constants.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/thread_constants.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/thrust_compat.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/thrust_compat.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/vol2col.cuh`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/vol2col.cuh) | CUDA source/header; follow included declarations and callers |

</details>
