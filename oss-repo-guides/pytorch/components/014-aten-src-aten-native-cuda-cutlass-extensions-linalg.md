# Component 014: aten/src/ATen/native/cuda / cutlass_extensions, linalg

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 31 · **Common types:** `.h` 23, `.cpp` 6, `.md` 1, `.cu` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/native/cuda/cutlass_extensions`, `aten/src/ATen/native/cuda/cutlass_extensions/arch`, `aten/src/ATen/native/cuda/cutlass_extensions/epilogue/thread`, `aten/src/ATen/native/cuda/cutlass_extensions/gemm/kernel`, `aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock`, `aten/src/ATen/native/cuda/cutlass_extensions/gemm/warp`, `aten/src/ATen/native/cuda/linalg`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** CUTLASS extensions provide CUDA matrix-multiply building blocks and fused epilogue behavior. Read the wrapper/architecture traits, then follow the consuming linalg/native kernel to understand which shapes/dtypes select this path; validate numerical and fallback behavior against component 015 and tests.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/native/cuda/linalg/CUDASolver.h` — class/struct Dtype](<../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/CUDASolver.h#L24>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/native/cuda/linalg/CUDASolver.h#L24)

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
| [`aten/src/ATen/native/cuda/cutlass_extensions/README.md`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/README.md) | Documentation; opening: This directory contains files copied from `src/fastertransformer/cutlass_extensions/include/cutlass_extensions` director… |
| [`aten/src/ATen/native/cuda/cutlass_extensions/arch/mma.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/arch/mma.h) | C/C++ source/header; notable declarations: OpMultiplyAddDequantizeInterleavedBToA |
| [`aten/src/ATen/native/cuda/cutlass_extensions/epilogue/thread/ft_fused_activations.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/epilogue/thread/ft_fused_activations.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/cutlass_extensions/epilogue_helpers.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/epilogue_helpers.h) | C/C++ source/header; notable declarations: EpilogueOpBiasSilu, EpilogueOpBiasReLU, EpilogueOpBiasFtGelu, EpilogueOpBias, EpilogueOpNoBias, Epilogue |
| [`aten/src/ATen/native/cuda/cutlass_extensions/ft_gemm_configs.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/ft_gemm_configs.h) | C/C++ source/header; notable declarations: CutlassTileConfig, SplitKStyle, CutlassGemmConfig |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/kernel/default_fpA_intB_traits.h) | C/C++ source/header; notable declarations: MixedGemmArchTraits |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/kernel/fpA_intB_gemm.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/kernel/fpA_intB_gemm.h) | C/C++ source/header; notable declarations: GemmFpAIntB, Arguments, Params, KernelRunner |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/kernel/mixed_gemm_B_layout.h) | C/C++ source/header; notable declarations: LayoutDetailsB |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_dq_mma.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_dq_mma.h) | C/C++ source/header; notable declarations: SetConverters, DqMma |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_dq_mma_multistage.h) | C/C++ source/header; notable declarations: DqMma |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_dq_mma_pipelined.h) | C/C++ source/header; notable declarations: DqMma |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_mma.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_mma.h) | C/C++ source/header; notable declarations: DefaultMma |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_mma_bf16.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/default_mma_bf16.h) | C/C++ source/header; notable declarations: DefaultMma |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/dq_mma_base.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/dq_mma_base.h) | C/C++ source/header; notable declarations: DqMmaBase, SharedStorage |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/dq_mma_multistage.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/dq_mma_multistage.h) | C/C++ source/header; notable declarations: DqMmaMultistage, Detail |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/dq_mma_pipelined.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/threadblock/dq_mma_pipelined.h) | C/C++ source/header; notable declarations: DqMmaPipelined |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/warp/default_mma_tensor_op.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/warp/default_mma_tensor_op.h) | C/C++ source/header; notable declarations: DefaultMmaTensorOp |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/warp/mma_tensorop_compute_B_with_f16.h) | C/C++ source/header; notable declarations: MmaTensorOpComputeBWithF16 |
| [`aten/src/ATen/native/cuda/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/gemm/warp/mma_tensorop_dequantizer.h) | C/C++ source/header; notable declarations: MmaTensorOpDequantizer |
| [`aten/src/ATen/native/cuda/cutlass_extensions/interleaved_numeric_conversion.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/interleaved_numeric_conversion.h) | C/C++ source/header; notable declarations: FastInterleavedAndBiasedNumericArrayConverter |
| [`aten/src/ATen/native/cuda/cutlass_extensions/tile_interleaved_layout.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/cutlass_extensions/tile_interleaved_layout.h) | C/C++ source/header; notable declarations: ColumnMajorTileInterleave, IsColumnMajorTileInterleave |
| [`aten/src/ATen/native/cuda/linalg/BatchLinearAlgebra.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/BatchLinearAlgebra.cpp) | C/C++ source/header; notable declarations: MagmaInitializer, SolverBackend, DispatchInitializer |
| [`aten/src/ATen/native/cuda/linalg/BatchLinearAlgebraLib.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/BatchLinearAlgebraLib.cpp) | C/C++ source/header; notable declarations: _linalg_svd_out |
| [`aten/src/ATen/native/cuda/linalg/BatchLinearAlgebraLib.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/BatchLinearAlgebraLib.h) | C/C++ source/header; notable declarations: LinalgDispatch |
| [`aten/src/ATen/native/cuda/linalg/BatchLinearAlgebraLibBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/BatchLinearAlgebraLibBlas.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/linalg/CUDASolver.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/CUDASolver.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/linalg/CUDASolver.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/CUDASolver.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/linalg/CudssHandlePool.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/CudssHandlePool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/linalg/CusolverDnHandlePool.cpp`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/CusolverDnHandlePool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/native/cuda/linalg/LinAlgBlas3Kernels.cu`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/LinAlgBlas3Kernels.cu) | CUDA source/header; notable declarations: LURecnbRegisterResidentConfig, LUNbConfig, LUTuning, LUWorkspace |
| [`aten/src/ATen/native/cuda/linalg/MagmaUtils.h`](../../../../OSS/pytorch/aten/src/ATen/native/cuda/linalg/MagmaUtils.h) | C/C++ source/header; notable declarations: MAGMAQueue, MagmaStreamSyncGuard |

</details>
