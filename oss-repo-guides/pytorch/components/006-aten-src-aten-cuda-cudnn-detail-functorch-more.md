# Component 006: aten/src/ATen / cuda, cudnn, detail, functorch, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 289 · **Common types:** `.h` 133, `.cpp` 99, `.cuh` 21, `.cu` 19, `.mm` 9, `.md` 3, `.txt` 2, `.in` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/cuda`, `aten/src/ATen/cuda/detail`, `aten/src/ATen/cuda/nvrtc_stub`, `aten/src/ATen/cuda/tunable`, `aten/src/ATen/cudnn`, `aten/src/ATen/detail`, `aten/src/ATen/functorch`, `aten/src/ATen/hip/impl`, `aten/src/ATen/metal`, `aten/src/ATen/miopen`, `aten/src/ATen/mkl`, `aten/src/ATen/mps`, `aten/src/ATen/nnapi`, `aten/src/ATen/ops`, `aten/src/ATen/quantized`, `aten/src/ATen/templates`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** This family covers CUDA/HIP runtime utilities and backend-facing support (streams, device guards, launch helpers and library boundaries). Trace device state/guard acquisition before a kernel launch, then follow the native kernels in components 009 and 015–016; distinguish runtime support from an operator implementation.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/cuda/cub.h` — get_num_bits()](<../../../../OSS/pytorch/aten/src/ATen/cuda/cub.h#L15>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/cuda/cub.h#L15)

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
| [`aten/src/ATen/cuda/ATenCUDAGeneral.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/ATenCUDAGeneral.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/ApplyGridUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/ApplyGridUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/AsmUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/AsmUtils.cuh) | CUDA source/header; notable declarations: Bitfield |
| [`aten/src/ATen/cuda/Atomic.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/Atomic.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAApplyUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAApplyUtils.cuh) | CUDA source/header; notable declarations: TensorArgType, ApplyOp2 |
| [`aten/src/ATen/cuda/CUDABlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDABlas.cpp) | C/C++ source/header; notable declarations: CuBlasSMCarveoutGuard |
| [`aten/src/ATen/cuda/CUDABlas.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDABlas.h) | C/C++ source/header; notable declarations: PointerModeGuard, GEMMAndBiasActivationEpilogue, CublasGroupedScaleLayout, GroupedGemmScaleOptions |
| [`aten/src/ATen/cuda/CUDAConfig.h.in`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAConfig.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`aten/src/ATen/cuda/CUDAContext.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAContext.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAContext.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAContext.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAContextLight.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAContextLight.h) | C/C++ source/header; notable declarations: Allocator, TORCH_CUDA_CPP_API, WorkspaceMapWithMutex |
| [`aten/src/ATen/cuda/CUDADataType.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDADataType.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDADevice.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDADevice.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAEvent.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAEvent.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAGeneratorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAGeneratorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAGeneratorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAGeneratorImpl.h) | C/C++ source/header; notable declarations: CUDAGraph, CUDAGeneratorCaptureState, CUDAGeneratorState, TORCH_CUDA_CPP_API |
| [`aten/src/ATen/cuda/CUDAGraph.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAGraph.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAGraph.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAGraph.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAGraph.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAGraph.h) | C/C++ source/header; notable declarations: Generator, CUDAGeneratorCaptureState, CUDAGeneratorImpl, CUDAGeneratorState, CUDAGraph, TORCH_CUDA_CPP_API, CapturedGeneratorState, OwnedCUDAStream |
| [`aten/src/ATen/cuda/CUDAGraphsUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAGraphsUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDASparse.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDASparse.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDASparseBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDASparseBlas.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDASparseBlas.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDASparseBlas.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDASparseDescriptors.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDASparseDescriptors.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDASparseDescriptors.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDASparseDescriptors.h) | C/C++ source/header; notable declarations: CuSparseDescriptorDeleter, CuSparseDescriptor, ConstCuSparseDescriptorDeleter, ConstCuSparseDescriptor, TORCH_CUDA_CPP_API |
| [`aten/src/ATen/cuda/CUDATensorMethods.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDATensorMethods.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CUDAUtils.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CUDAUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CachingHostAllocator.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CachingHostAllocator.cpp) | C/C++ source/header; notable declarations: CUDACachingHostAllocatorImpl |
| [`aten/src/ATen/cuda/CachingHostAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/CachingHostAllocator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CuSparseHandlePool.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CuSparseHandlePool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/CublasHandlePool.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/CublasHandlePool.cpp) | C/C++ source/header; notable declarations: PublicWorkspaces, CaptureWorkspace, CaptureWorkspaces, WorkspaceMode |
| [`aten/src/ATen/cuda/DeviceUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/DeviceUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/EmptyTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/EmptyTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/EmptyTensor.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/EmptyTensor.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/Exceptions.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/Exceptions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/Exceptions.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/Exceptions.h) | C/C++ source/header; notable declarations: CuDNNError |
| [`aten/src/ATen/cuda/MemPool.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/MemPool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/MemPool.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/MemPool.h) | C/C++ source/header; notable declarations: TORCH_CUDA_CPP_API |
| [`aten/src/ATen/cuda/NumericLimits.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/NumericLimits.cuh) | CUDA source/header; notable declarations: numeric_limits |
| [`aten/src/ATen/cuda/PeerToPeerAccess.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/PeerToPeerAccess.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/PeerToPeerAccess.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/PeerToPeerAccess.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/PhiloxCudaState.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/PhiloxCudaState.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/PhiloxUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/PhiloxUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/PinnedMemoryAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/PinnedMemoryAllocator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/ScanUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/ScanUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/Sleep.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/Sleep.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/Sleep.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/Sleep.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/StatelessPhilox4x32.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/StatelessPhilox4x32.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/ThrustAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/ThrustAllocator.h) | C/C++ source/header; notable declarations: ThrustAllocator |
| [`aten/src/ATen/cuda/cub-RadixSortKeys.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortKeys.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-f16-8.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-f16-8.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-int32-1.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-int32-1.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-int32-2.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-int32-2.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-int32-4.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-int32-4.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-int64-1.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-int64-1.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-int64-2.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-int64-2.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-int64-4.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-int64-4.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-scalars.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-scalars.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-uint16-8.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-uint16-8.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-uint32-8.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-uint32-8.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs-uint64-8.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs-uint64-8.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub-RadixSortPairs.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub-RadixSortPairs.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub.cu) | CUDA source/header; notable declarations: SumOp, CountMaskOp |
| [`aten/src/ATen/cuda/cub.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub.cuh) | CUDA source/header; notable declarations: ROCM_HIPCUB, cuda_type, BlockPrefixCallbackOp, TransformFunctor, NonZeroOp |
| [`aten/src/ATen/cuda/cub.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/cub_definitions.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/cub_definitions.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/BLASConstants.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/BLASConstants.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/BLASConstants.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/BLASConstants.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/CUDAHooks.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/CUDAHooks.cpp) | C/C++ source/header; notable declarations: _Initializer |
| [`aten/src/ATen/cuda/detail/CUDAHooks.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/CUDAHooks.h) | C/C++ source/header; notable declarations: CUDAHooks |
| [`aten/src/ATen/cuda/detail/CublasLtUtils.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/CublasLtUtils.h) | C/C++ source/header; notable declarations: CuBlasLtDeleter, CuBlasLtDescriptor, CuBlasLtMatmulDescriptor, CuBlasLtMatrixLayout, CuBlasLtGroupedMatrixLayout, CuBlasLtMatmulPreference, CublasLtWorkspace, CublasLt… |
| [`aten/src/ATen/cuda/detail/DeviceThreadHandles.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/DeviceThreadHandles.h) | C/C++ source/header; notable declarations: DeviceThreadHandlePool, Handle, PoolWindow |
| [`aten/src/ATen/cuda/detail/IndexUtils.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/IndexUtils.cu) | CUDA source/header; notable declarations: SizeAndStride |
| [`aten/src/ATen/cuda/detail/IndexUtils.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/IndexUtils.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/IntegerDivider.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/IntegerDivider.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/KernelUtils.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/KernelUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/LazyNVRTC.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/LazyNVRTC.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/LazyNVRTC.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/LazyNVRTC.h) | C/C++ source/header; notable declarations: NVRTC |
| [`aten/src/ATen/cuda/detail/OffsetCalculator.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/OffsetCalculator.cuh) | CUDA source/header; notable declarations: OffsetCalculator, TrivialOffsetCalculator |
| [`aten/src/ATen/cuda/detail/PhiloxCudaStateRaw.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/PhiloxCudaStateRaw.cuh) | CUDA source/header; notable declarations: PhiloxCudaState |
| [`aten/src/ATen/cuda/detail/ROCmMacros.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/ROCmMacros.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/detail/TensorInfo.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/TensorInfo.cuh) | CUDA source/header; notable declarations: TensorInfo, IndexToOffset |
| [`aten/src/ATen/cuda/detail/UnpackRaw.cuh`](../../../../OSS/pytorch/aten/src/ATen/cuda/detail/UnpackRaw.cuh) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/jiterator.cu`](../../../../OSS/pytorch/aten/src/ATen/cuda/jiterator.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/jiterator.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/jiterator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/jiterator_impl.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/jiterator_impl.h) | C/C++ source/header; notable declarations: OffsetCalculatorVariant, ArrayVariant, TrivialOffsetCalculatorVariant, LoadWithCastVariant, StoreWithCastVariant |
| [`aten/src/ATen/cuda/llvm_basic.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/llvm_basic.cpp) | C/C++ source/header; notable declarations: integral_constant, __numeric_type, __promote_imp, __promote |
| [`aten/src/ATen/cuda/llvm_complex.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/llvm_complex.cpp) | C/C++ source/header; notable declarations: complex, __libcpp_complex_overload_traits, alignas |
| [`aten/src/ATen/cuda/llvm_jit_strings.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/llvm_jit_strings.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/nvrtc_stub/ATenNVRTC.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/nvrtc_stub/ATenNVRTC.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/nvrtc_stub/ATenNVRTC.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/nvrtc_stub/ATenNVRTC.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/tunable/GemmCommon.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/GemmCommon.h) | C/C++ source/header; notable declarations: BlasOp, GemmParams, GemmAndBiasParams, GemmStridedBatchedParams, ScaledGemmParams |
| [`aten/src/ATen/cuda/tunable/GemmCublaslt.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/GemmCublaslt.h) | C/C++ source/header; notable declarations: CublasltGemmProblemBase, CublasltStandardGemmProblem, CublasltScaledGemmProblem, CublasltAlgoConfig, CublasltStandardGemmProblemFactory, CublasltScaledGemmProblemFacto… |
| [`aten/src/ATen/cuda/tunable/GemmHipblaslt.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/GemmHipblaslt.h) | C/C++ source/header; notable declarations: HipBlasLtDeleter, HipBlasLtDescriptor, HipBlasLtMatmulDescriptor, HipblasltGemmOp, HipBlasLtUnavailableDevices |
| [`aten/src/ATen/cuda/tunable/GemmRocblas.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/GemmRocblas.h) | C/C++ source/header; notable declarations: RocblasGemmOp, RocblasGemmStridedBatchedOp |
| [`aten/src/ATen/cuda/tunable/README.md`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/README.md) | Documentation: TunableOp; Enabling TunableOp and Tuning Separately; File Input and Output; A Note on Tuning Behavior, Warmup, and Cache Effects; opening: This directory implements a TunableOp interface. |
| [`aten/src/ATen/cuda/tunable/StreamTimer.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/StreamTimer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cuda/tunable/StreamTimer.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/StreamTimer.h) | C/C++ source/header; notable declarations: StreamTimer, StreamTimerNoSync |
| [`aten/src/ATen/cuda/tunable/Tunable.cpp`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/Tunable.cpp) | C/C++ source/header; notable declarations: MaybeDelete |
| [`aten/src/ATen/cuda/tunable/Tunable.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/Tunable.h) | C/C++ source/header; notable declarations: TORCH_CUDA_CPP_API, NumericalCheckConfig, ITimer |
| [`aten/src/ATen/cuda/tunable/TunableGemm.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/TunableGemm.h) | C/C++ source/header; notable declarations: DefaultGemmOp, DefaultGemmAndBiasOp, DefaultGemmStridedBatchedOp, DefaultScaledGemmOp, GemmTunableOp, GemmAndBiasTunableOp, GemmStridedBatchedTunableOp, ScaledGemmTuna… |
| [`aten/src/ATen/cuda/tunable/TunableOp.h`](../../../../OSS/pytorch/aten/src/ATen/cuda/tunable/TunableOp.h) | C/C++ source/header; notable declarations: Callable, TunableOp, OpParams |
| [`aten/src/ATen/cudnn/AutocastRNN.cpp`](../../../../OSS/pytorch/aten/src/ATen/cudnn/AutocastRNN.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/cudnn/Descriptors.cpp`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Descriptors.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cudnn/Descriptors.h`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Descriptors.h) | C/C++ source/header; notable declarations: DescriptorDeleter, TORCH_CUDA_CPP_API |
| [`aten/src/ATen/cudnn/Handle.cpp`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Handle.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cudnn/Handle.h`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Handle.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cudnn/Handles.h`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Handles.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cudnn/README.md`](../../../../OSS/pytorch/aten/src/ATen/cudnn/README.md) | Documentation; opening: All files living in this directory are written with the assumption that cuDNN is available, which means that these code … |
| [`aten/src/ATen/cudnn/Types.cpp`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Types.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cudnn/Types.h`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Types.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cudnn/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/cudnn/Utils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/cudnn/cudnn-wrapper.h`](../../../../OSS/pytorch/aten/src/ATen/cudnn/cudnn-wrapper.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/AcceleratorHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/AcceleratorHooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/CPUGuardImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/CPUGuardImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/CUDAHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/CUDAHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/CUDAHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/CUDAHooksInterface.h) | C/C++ source/header; notable declarations: NVRTC, TORCH_API |
| [`aten/src/ATen/detail/FunctionTraits.h`](../../../../OSS/pytorch/aten/src/ATen/detail/FunctionTraits.h) | C/C++ source/header; notable declarations: function_traits, arg, nullary_function_traits, unary_function_traits, binary_function_traits, invoke_traits |
| [`aten/src/ATen/detail/HIPHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/HIPHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/HIPHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/HIPHooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/HPUHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/HPUHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/HPUHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/HPUHooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/IPUHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/IPUHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/IPUHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/IPUHooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/MAIAHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/MAIAHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/MAIAHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/MAIAHooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/MPSHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/MPSHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/MPSHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/MPSHooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/MTIAHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/MTIAHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/MTIAHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/MTIAHooksInterface.h) | C/C++ source/header; notable declarations: Context, TORCH_API |
| [`aten/src/ATen/detail/MetaGuardImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/MetaGuardImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/PrivateUse1HooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/PrivateUse1HooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/PrivateUse1HooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/PrivateUse1HooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/XLAHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/XLAHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/XLAHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/XLAHooksInterface.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/detail/XPUHooksInterface.cpp`](../../../../OSS/pytorch/aten/src/ATen/detail/XPUHooksInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/detail/XPUHooksInterface.h`](../../../../OSS/pytorch/aten/src/ATen/detail/XPUHooksInterface.h) | C/C++ source/header; notable declarations: LevelZero, TORCH_API |
| [`aten/src/ATen/functorch/ADInterpreters.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/ADInterpreters.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/ADInterpreters.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/ADInterpreters.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/functorch/BatchRulesActivation.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesActivation.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesBinaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesBinaryOps.cpp) | C/C++ source/header; notable declarations: BinaryPointwiseBatchRuleHelper, BinaryRandomPointwiseBatchRuleHelper, aten |
| [`aten/src/ATen/functorch/BatchRulesConvolution.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesConvolution.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesDecompositions.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesDecompositions.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesDynamic.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesDynamic.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesFactory.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesFactory.cpp) | C/C++ source/header; notable declarations: NewBlahBatchRuleHelperSymInt, NewBlahBatchRuleHelper, aten |
| [`aten/src/ATen/functorch/BatchRulesHelper.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesHelper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/BatchRulesHelper.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesHelper.h) | C/C++ source/header; notable declarations: BasicUnaryBatchRuleHelper, VariadicBdimsBatchRuleHelper, ExistingBdimBatchRuleHelper |
| [`aten/src/ATen/functorch/BatchRulesIndexing.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesIndexing.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesLinearAlgebra.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesLinearAlgebra.cpp) | C/C++ source/header; notable declarations: LinalgCheckMatrixUnaryRuleHelper, LinalgCheckMatrixBinaryRuleHelper, aten |
| [`aten/src/ATen/functorch/BatchRulesLoss.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesLoss.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesModules.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesModules.cpp) | C/C++ source/header; notable declarations: UpsampleBackwardBatchRuleHelper, GridSampleBatchRuleHelper, GridSampleBackwardBatchRuleHelper, CudnnGridSampleBackwardBatchRuleHelper, aten |
| [`aten/src/ATen/functorch/BatchRulesNorm.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesNorm.cpp) | C/C++ source/header; notable declarations: NativeBatchNormBatchRuleHelper, CudnnBatchNormBatchRuleHelper, MiopenBatchNormBatchRuleHelper, NativeBatchNormBackwardBatchRuleHelper, CudnnBatchNormBackwardBatchRuleH… |
| [`aten/src/ATen/functorch/BatchRulesPooling.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesPooling.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesRandomness.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesRandomness.cpp) | C/C++ source/header; notable declarations: RandomBatchRuleHelper, RandomInplaceBatchRuleHelper, RandIntBatchRuleHelper, RandTwoLeadingScalarsBatchRuleHelper, RandpermBatchRuleHelper, UnaryPointwiseRandomBatchRu… |
| [`aten/src/ATen/functorch/BatchRulesReduceOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesReduceOps.cpp) | C/C++ source/header; notable declarations: ReductionCase, aten |
| [`aten/src/ATen/functorch/BatchRulesScatterOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesScatterOps.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesUnaryOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesUnaryOps.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchRulesViews.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchRulesViews.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/BatchedFallback.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchedFallback.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/BatchedFallback.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchedFallback.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/BatchedTensorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchedTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/BatchedTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchedTensorImpl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/functorch/BatchingMetaprogramming.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/BatchingMetaprogramming.h) | C/C++ source/header; notable declarations: tail, IfFirstIsTensorAndSecondisBatchDimThenTailElseNext, BuildFunction |
| [`aten/src/ATen/functorch/DynamicLayer.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/DynamicLayer.cpp) | C/C++ source/header; notable declarations: FuncTorchTLS, SaveLocalDispatchKeySet, WithoutTop, _, aten |
| [`aten/src/ATen/functorch/DynamicLayer.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/DynamicLayer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/functorch/FunctionalizeInterpreter.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/FunctionalizeInterpreter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/FunctionalizeInterpreter.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/FunctionalizeInterpreter.h) | C/C++ source/header; notable declarations: FunctionalizeInterpreterPtr |
| [`aten/src/ATen/functorch/Interpreter.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/Interpreter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/Interpreter.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/Interpreter.h) | C/C++ source/header; notable declarations: RandomnessType, TransformType, VmapInterpreterMeta, GradInterpreterMeta, JvpInterpreterMeta, FunctionalizeInterpreterMeta, Interpreter |
| [`aten/src/ATen/functorch/LegacyBatchingRegistrations.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/LegacyBatchingRegistrations.cpp) | C/C++ source/header; notable declarations: _, aten |
| [`aten/src/ATen/functorch/LegacyVmapTransforms.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/LegacyVmapTransforms.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/LegacyVmapTransforms.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/LegacyVmapTransforms.h) | C/C++ source/header; notable declarations: VmapPhysicalView, TORCH_API, VmapPhysicalToLogicalMap |
| [`aten/src/ATen/functorch/Macros.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/Macros.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/PlumbingHelper.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/PlumbingHelper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/PlumbingHelper.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/PlumbingHelper.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/PyTorchOperatorHacks.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/PyTorchOperatorHacks.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/functorch/TensorWrapper.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/TensorWrapper.cpp) | C/C++ source/header; notable declarations: _ |
| [`aten/src/ATen/functorch/TensorWrapper.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/TensorWrapper.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/functorch/VmapInterpreter.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/VmapInterpreter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/functorch/VmapInterpreter.h`](../../../../OSS/pytorch/aten/src/ATen/functorch/VmapInterpreter.h) | C/C++ source/header; notable declarations: VmapInterpreterPtr |
| [`aten/src/ATen/functorch/VmapModeRegistrations.cpp`](../../../../OSS/pytorch/aten/src/ATen/functorch/VmapModeRegistrations.cpp) | C/C++ source/header; notable declarations: _, aten |
| [`aten/src/ATen/hip/impl/HIPAllocatorMasqueradingAsCUDA.h`](../../../../OSS/pytorch/aten/src/ATen/hip/impl/HIPAllocatorMasqueradingAsCUDA.h) | C/C++ source/header; notable declarations: HIPAllocatorMasqueradingAsCUDA |
| [`aten/src/ATen/hip/impl/HIPCachingAllocatorMasqueradingAsCUDA.cpp`](../../../../OSS/pytorch/aten/src/ATen/hip/impl/HIPCachingAllocatorMasqueradingAsCUDA.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/hip/impl/HIPCachingAllocatorMasqueradingAsCUDA.h`](../../../../OSS/pytorch/aten/src/ATen/hip/impl/HIPCachingAllocatorMasqueradingAsCUDA.h) | C/C++ source/header; notable declarations: DataPtr |
| [`aten/src/ATen/hip/impl/HIPGuardImplMasqueradingAsCUDA.h`](../../../../OSS/pytorch/aten/src/ATen/hip/impl/HIPGuardImplMasqueradingAsCUDA.h) | C/C++ source/header; notable declarations: HIPGuardMasqueradingAsCUDA, OptionalHIPGuardMasqueradingAsCUDA, HIPStreamGuardMasqueradingAsCUDA, OptionalHIPStreamGuardMasqueradingAsCUDA, HIPMultiStreamGuardMasquera… |
| [`aten/src/ATen/hip/impl/HIPStreamMasqueradingAsCUDA.h`](../../../../OSS/pytorch/aten/src/ATen/hip/impl/HIPStreamMasqueradingAsCUDA.h) | C/C++ source/header; notable declarations: HIPStreamMasqueradingAsCUDA, hash |
| [`aten/src/ATen/metal/Context.cpp`](../../../../OSS/pytorch/aten/src/ATen/metal/Context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/metal/Context.h`](../../../../OSS/pytorch/aten/src/ATen/metal/Context.h) | C/C++ source/header; notable declarations: MetalInterface, MetalImplRegistrar |
| [`aten/src/ATen/miopen/AutocastRNN.cpp`](../../../../OSS/pytorch/aten/src/ATen/miopen/AutocastRNN.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/miopen/Descriptors.cpp`](../../../../OSS/pytorch/aten/src/ATen/miopen/Descriptors.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/miopen/Descriptors.h`](../../../../OSS/pytorch/aten/src/ATen/miopen/Descriptors.h) | C/C++ source/header; notable declarations: DescriptorDeleter, TORCH_CUDA_CPP_API |
| [`aten/src/ATen/miopen/Exceptions.h`](../../../../OSS/pytorch/aten/src/ATen/miopen/Exceptions.h) | C/C++ source/header; notable declarations: miopen_exception |
| [`aten/src/ATen/miopen/Handle.cpp`](../../../../OSS/pytorch/aten/src/ATen/miopen/Handle.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/miopen/Handle.h`](../../../../OSS/pytorch/aten/src/ATen/miopen/Handle.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/miopen/Types.cpp`](../../../../OSS/pytorch/aten/src/ATen/miopen/Types.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/miopen/Types.h`](../../../../OSS/pytorch/aten/src/ATen/miopen/Types.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/miopen/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/miopen/Utils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/miopen/miopen-wrapper.h`](../../../../OSS/pytorch/aten/src/ATen/miopen/miopen-wrapper.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mkl/Descriptors.h`](../../../../OSS/pytorch/aten/src/ATen/mkl/Descriptors.h) | C/C++ source/header; notable declarations: DftiDescriptorDeleter, DftiDescriptor |
| [`aten/src/ATen/mkl/Exceptions.h`](../../../../OSS/pytorch/aten/src/ATen/mkl/Exceptions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mkl/Limits.h`](../../../../OSS/pytorch/aten/src/ATen/mkl/Limits.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mkl/README.md`](../../../../OSS/pytorch/aten/src/ATen/mkl/README.md) | Documentation; opening: All files living in this directory are written with the assumption that MKL is available, which means that these code ar… |
| [`aten/src/ATen/mkl/Sparse.h`](../../../../OSS/pytorch/aten/src/ATen/mkl/Sparse.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mkl/SparseBlas.cpp`](../../../../OSS/pytorch/aten/src/ATen/mkl/SparseBlas.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mkl/SparseBlas.h`](../../../../OSS/pytorch/aten/src/ATen/mkl/SparseBlas.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mkl/SparseDescriptors.h`](../../../../OSS/pytorch/aten/src/ATen/mkl/SparseDescriptors.h) | C/C++ source/header; notable declarations: MklSparseDescriptorDeleter, MklSparseDescriptor, MklSparseCsrDescriptor |
| [`aten/src/ATen/mkl/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/mkl/Utils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/EmptyTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/mps/EmptyTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/EmptyTensor.h`](../../../../OSS/pytorch/aten/src/ATen/mps/EmptyTensor.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/MPSAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSAllocator.h) | C/C++ source/header; notable declarations: HeapTier, UsageFlags, DebugVerbosity, HeapBlock, BufferBlock, BufferComparison, BufferPool, AllocParams |
| [`aten/src/ATen/mps/MPSAllocator.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSAllocator.mm) | Objective-C++/Metal source/header; notable declarations: MPSAllocatorConfig, TORCH_API, MPSAllocatorRegisterer, MPSPinnedAllocator, PinnedCtx |
| [`aten/src/ATen/mps/MPSAllocatorInterface.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSAllocatorInterface.h) | C/C++ source/header; notable declarations: IMPSAllocator, IMpsAllocatorCallback, EventType |
| [`aten/src/ATen/mps/MPSDevice.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSDevice.h) | C/C++ source/header; notable declarations: MacOSVersion, MetalLanguageVersion, AppleGPUFamily, TORCH_API |
| [`aten/src/ATen/mps/MPSDevice.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSDevice.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/MPSEvent.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSEvent.h) | C/C++ source/header; notable declarations: MPSEvent, MPSEventPool, MPSEventPtrTarget |
| [`aten/src/ATen/mps/MPSEvent.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSEvent.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/MPSFallback.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSFallback.mm) | Objective-C++/Metal source/header; notable declarations: _, aten |
| [`aten/src/ATen/mps/MPSGeneratorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSGeneratorImpl.h) | C/C++ source/header; notable declarations: rng_data_pod, TORCH_API |
| [`aten/src/ATen/mps/MPSGeneratorImpl.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSGeneratorImpl.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/MPSGuardImpl.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSGuardImpl.h) | C/C++ source/header; notable declarations: TORCH_API, OptionalMPSGuard |
| [`aten/src/ATen/mps/MPSGuardImpl.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSGuardImpl.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/MPSHooks.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSHooks.h) | C/C++ source/header; notable declarations: MPSHooks |
| [`aten/src/ATen/mps/MPSHooks.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSHooks.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/MPSProfiler.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSProfiler.h) | C/C++ source/header; notable declarations: BaseInfo, Type, OperationInfo, CpuFbInfo, CopyInfo, Kind, CopyStat, MPSProfiler |
| [`aten/src/ATen/mps/MPSProfiler.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSProfiler.mm) | Objective-C++/Metal source/header; notable declarations: sigaction |
| [`aten/src/ATen/mps/MPSSleep.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSSleep.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/mps/MPSStream.h`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSStream.h) | C/C++ source/header; notable declarations: SyncType, TORCH_API, Unchecked, CommandBufferError |
| [`aten/src/ATen/mps/MPSStream.mm`](../../../../OSS/pytorch/aten/src/ATen/mps/MPSStream.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/nnapi/CMakeLists.txt`](../../../../OSS/pytorch/aten/src/ATen/nnapi/CMakeLists.txt) | Documentation: Define this to build the NNAPI binding out of tree.; opening: set(CMAKE_CXX_STANDARD 20 CACHE STRING "The C++ standard whose features are requested to build this target.") find_packa… |
| [`aten/src/ATen/nnapi/NeuralNetworks.h`](../../../../OSS/pytorch/aten/src/ATen/nnapi/NeuralNetworks.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/nnapi/codegen.py`](../../../../OSS/pytorch/aten/src/ATen/nnapi/codegen.py) | Python module; top-level: PREFIX, NNAPI_FUNCTIONS, main; Code generator for NNAPI wrapper. |
| [`aten/src/ATen/nnapi/nnapi_bind.cpp`](../../../../OSS/pytorch/aten/src/ATen/nnapi/nnapi_bind.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/nnapi/nnapi_bind.h`](../../../../OSS/pytorch/aten/src/ATen/nnapi/nnapi_bind.h) | C/C++ source/header; notable declarations: type, NnapiCompilation |
| [`aten/src/ATen/nnapi/nnapi_model_loader.cpp`](../../../../OSS/pytorch/aten/src/ATen/nnapi/nnapi_model_loader.cpp) | C/C++ source/header; notable declarations: nnapi_wrapper |
| [`aten/src/ATen/nnapi/nnapi_model_loader.h`](../../../../OSS/pytorch/aten/src/ATen/nnapi/nnapi_model_loader.h) | C/C++ source/header; notable declarations: nnapi_wrapper |
| [`aten/src/ATen/nnapi/nnapi_register.cpp`](../../../../OSS/pytorch/aten/src/ATen/nnapi/nnapi_register.cpp) | C/C++ source/header; notable declarations: _nnapi |
| [`aten/src/ATen/nnapi/nnapi_wrapper.cpp`](../../../../OSS/pytorch/aten/src/ATen/nnapi/nnapi_wrapper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/nnapi/nnapi_wrapper.h`](../../../../OSS/pytorch/aten/src/ATen/nnapi/nnapi_wrapper.h) | C/C++ source/header; notable declarations: nnapi_wrapper |
| [`aten/src/ATen/ops/from_blob.h`](../../../../OSS/pytorch/aten/src/ATen/ops/from_blob.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/ops/tensor.h`](../../../../OSS/pytorch/aten/src/ATen/ops/tensor.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/quantized/CMakeLists.txt`](../../../../OSS/pytorch/aten/src/ATen/quantized/CMakeLists.txt) | Documentation: Pass to parent; opening: file(GLOB_RECURSE ATen_QUANTIZED_HEADERS CONFIGURE_DEPENDS "*.h") file(GLOB_RECURSE ATen_QUANTIZED_SRCS CONFIGURE_DEPEND… |
| [`aten/src/ATen/quantized/QTensorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/quantized/QTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/quantized/QTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/quantized/QTensorImpl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/quantized/Quantizer.cpp`](../../../../OSS/pytorch/aten/src/ATen/quantized/Quantizer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/quantized/Quantizer.h`](../../../../OSS/pytorch/aten/src/ATen/quantized/Quantizer.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/templates/ATenOpList.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/ATenOpList.cpp) | C/C++ source/header; notable declarations: OpNameEquals, OpNameHash |
| [`aten/src/ATen/templates/CompositeViewCopyKernels.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/CompositeViewCopyKernels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/DispatchKeyFunction.h`](../../../../OSS/pytorch/aten/src/ATen/templates/DispatchKeyFunction.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/DispatchKeyFunctions.h`](../../../../OSS/pytorch/aten/src/ATen/templates/DispatchKeyFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/DispatchKeyFunctions_inl.h`](../../../../OSS/pytorch/aten/src/ATen/templates/DispatchKeyFunctions_inl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/DispatchKeyNativeFunctions.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/DispatchKeyNativeFunctions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/DispatchKeyNativeFunctions.h`](../../../../OSS/pytorch/aten/src/ATen/templates/DispatchKeyNativeFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/Function.h`](../../../../OSS/pytorch/aten/src/ATen/templates/Function.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/FunctionalInverses.h`](../../../../OSS/pytorch/aten/src/ATen/templates/FunctionalInverses.h) | C/C++ source/header; notable declarations: FunctionalInverses |
| [`aten/src/ATen/templates/Functions.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/Functions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/Functions.h`](../../../../OSS/pytorch/aten/src/ATen/templates/Functions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/LazyIr.h`](../../../../OSS/pytorch/aten/src/ATen/templates/LazyIr.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/LazyNonNativeIr.h`](../../../../OSS/pytorch/aten/src/ATen/templates/LazyNonNativeIr.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/MethodOperators.h`](../../../../OSS/pytorch/aten/src/ATen/templates/MethodOperators.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/NativeAotStubs.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/NativeAotStubs.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/NativeAotStubs.h`](../../../../OSS/pytorch/aten/src/ATen/templates/NativeAotStubs.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/NativeFunction.h`](../../../../OSS/pytorch/aten/src/ATen/templates/NativeFunction.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/NativeFunctions.h`](../../../../OSS/pytorch/aten/src/ATen/templates/NativeFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/NativeMetaFunction.h`](../../../../OSS/pytorch/aten/src/ATen/templates/NativeMetaFunction.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/NativeMetaFunctions.h`](../../../../OSS/pytorch/aten/src/ATen/templates/NativeMetaFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/Operator.h`](../../../../OSS/pytorch/aten/src/ATen/templates/Operator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/Operators.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/Operators.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/Operators.h`](../../../../OSS/pytorch/aten/src/ATen/templates/Operators.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/RedispatchFunctions.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/RedispatchFunctions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/RedispatchFunctions.h`](../../../../OSS/pytorch/aten/src/ATen/templates/RedispatchFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/RegisterBackendSelect.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/RegisterBackendSelect.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/templates/RegisterCodegenUnboxedKernels.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/RegisterCodegenUnboxedKernels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/RegisterDispatchDefinitions.ini`](../../../../OSS/pytorch/aten/src/ATen/templates/RegisterDispatchDefinitions.ini) | .ini text/data; first record: ${ns_prologue} |
| [`aten/src/ATen/templates/RegisterDispatchKey.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/RegisterDispatchKey.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/RegisterFunctionalization.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/RegisterFunctionalization.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/templates/RegisterSchema.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/RegisterSchema.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/templates/RegistrationDeclarations.h`](../../../../OSS/pytorch/aten/src/ATen/templates/RegistrationDeclarations.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/TensorBody.h`](../../../../OSS/pytorch/aten/src/ATen/templates/TensorBody.h) | C/C++ source/header; notable declarations: Generator, Type, DeprecatedTypeProperties, Tensor, TensorIndex, Node, OptionalTensorRef, TensorRef |
| [`aten/src/ATen/templates/TensorMethods.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/TensorMethods.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/UfuncCPU.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/UfuncCPU.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/UfuncCPUKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/UfuncCPUKernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/UfuncCUDA.cu`](../../../../OSS/pytorch/aten/src/ATen/templates/UfuncCUDA.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/UnboxingFunctions.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/UnboxingFunctions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/UnboxingFunctions.h`](../../../../OSS/pytorch/aten/src/ATen/templates/UnboxingFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/ViewMetaClasses.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/ViewMetaClasses.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/ViewMetaClasses.h`](../../../../OSS/pytorch/aten/src/ATen/templates/ViewMetaClasses.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/ViewMetaClassesPythonBinding.cpp`](../../../../OSS/pytorch/aten/src/ATen/templates/ViewMetaClassesPythonBinding.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/aten_interned_strings.h`](../../../../OSS/pytorch/aten/src/ATen/templates/aten_interned_strings.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/templates/enum_tag.h`](../../../../OSS/pytorch/aten/src/ATen/templates/enum_tag.h) | C/C++ source/header; notable declarations: Tag |

</details>
