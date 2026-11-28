# Component 007: aten/src/ATen / direct files, accelerator, benchmarks

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 159 · **Common types:** `.h` 97, `.cpp` 56, `.in` 4, `[no extension]` 1, `.txt` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen`, `aten/src/ATen/accelerator`, `aten/src/ATen/benchmarks`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** This direct ATen layer contains public includes/configuration and support types alongside accelerator/benchmark directories. Follow the public include surface into core declarations (component 005), then use its build/config contract to understand which backend/runtime pieces are exposed.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/PadNd.h` — class/struct padding_mode](<../../../../OSS/pytorch/aten/src/ATen/PadNd.h#L5>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/PadNd.h#L5)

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
| [`aten/src/ATen/.gitignore`](../../../../OSS/pytorch/aten/src/ATen/.gitignore) | extensionless text/data; first record: Config.h |
| [`aten/src/ATen/ATen.h`](../../../../OSS/pytorch/aten/src/ATen/ATen.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ATenConfig.cmake.in`](../../../../OSS/pytorch/aten/src/ATen/ATenConfig.cmake.in) | .in text/data; first record: set(ATEN_FOUND 1) |
| [`aten/src/ATen/AccumulateType.cpp`](../../../../OSS/pytorch/aten/src/ATen/AccumulateType.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/AccumulateType.h`](../../../../OSS/pytorch/aten/src/ATen/AccumulateType.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ArrayRef.h`](../../../../OSS/pytorch/aten/src/ATen/ArrayRef.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Backend.h`](../../../../OSS/pytorch/aten/src/ATen/Backend.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Backtrace.h`](../../../../OSS/pytorch/aten/src/ATen/Backtrace.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/BlasBackend.h`](../../../../OSS/pytorch/aten/src/ATen/BlasBackend.h) | C/C++ source/header; notable declarations: BlasBackend, ScalingType, SwizzleType |
| [`aten/src/ATen/CMakeLists.txt`](../../../../OSS/pytorch/aten/src/ATen/CMakeLists.txt) | Documentation: Can be compiled standalone; These flag are used in Config but set externally. We must normalize them to; 0/1 otherwise `#if ON` will be evaluated to false.; The architectures CK SDPA kernels are … |
| [`aten/src/ATen/CPUApplyUtils.h`](../../../../OSS/pytorch/aten/src/ATen/CPUApplyUtils.h) | C/C++ source/header; notable declarations: strided_tensor_iter_fixed, strided_tensor_iter |
| [`aten/src/ATen/CPUGeneratorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/CPUGeneratorImpl.cpp) | C/C++ source/header; notable declarations: CPUGeneratorImplStateLegacy, CPUGeneratorImplState |
| [`aten/src/ATen/CPUGeneratorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/CPUGeneratorImpl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/CachedTensorUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/CachedTensorUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/CachedTensorUtils.h`](../../../../OSS/pytorch/aten/src/ATen/CachedTensorUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/CollapseDims.h`](../../../../OSS/pytorch/aten/src/ATen/CollapseDims.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Config.h.in`](../../../../OSS/pytorch/aten/src/ATen/Config.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`aten/src/ATen/ConjugateFallback.cpp`](../../../../OSS/pytorch/aten/src/ATen/ConjugateFallback.cpp) | C/C++ source/header; notable declarations: ConjFallback, _, aten |
| [`aten/src/ATen/Context.cpp`](../../../../OSS/pytorch/aten/src/ATen/Context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Context.h`](../../../../OSS/pytorch/aten/src/ATen/Context.h) | C/C++ source/header; notable declarations: Tensor, TORCH_API, CuBLASReductionOption |
| [`aten/src/ATen/DLConvertor.cpp`](../../../../OSS/pytorch/aten/src/ATen/DLConvertor.cpp) | C/C++ source/header; notable declarations: ATenDLMTensor |
| [`aten/src/ATen/DLConvertor.h`](../../../../OSS/pytorch/aten/src/ATen/DLConvertor.h) | C/C++ source/header; notable declarations: DLPackTraits |
| [`aten/src/ATen/DTensorState.cpp`](../../../../OSS/pytorch/aten/src/ATen/DTensorState.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/DTensorState.h`](../../../../OSS/pytorch/aten/src/ATen/DTensorState.h) | C/C++ source/header; notable declarations: DTensorAllowImplicitReplication |
| [`aten/src/ATen/Device.h`](../../../../OSS/pytorch/aten/src/ATen/Device.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/DeviceAccelerator.cpp`](../../../../OSS/pytorch/aten/src/ATen/DeviceAccelerator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/DeviceAccelerator.h`](../../../../OSS/pytorch/aten/src/ATen/DeviceAccelerator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/DeviceGuard.h`](../../../../OSS/pytorch/aten/src/ATen/DeviceGuard.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/DimVector.h`](../../../../OSS/pytorch/aten/src/ATen/DimVector.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Dispatch.cpp`](../../../../OSS/pytorch/aten/src/ATen/Dispatch.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Dispatch.h`](../../../../OSS/pytorch/aten/src/ATen/Dispatch.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Dispatch_v2.h`](../../../../OSS/pytorch/aten/src/ATen/Dispatch_v2.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/DynamicLibrary.cpp`](../../../../OSS/pytorch/aten/src/ATen/DynamicLibrary.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/DynamicLibrary.h`](../../../../OSS/pytorch/aten/src/ATen/DynamicLibrary.h) | C/C++ source/header; notable declarations: DynamicLibraryError, DynamicLibrary |
| [`aten/src/ATen/EmptyTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/EmptyTensor.cpp) | C/C++ source/header; notable declarations: MetaAllocator |
| [`aten/src/ATen/EmptyTensor.h`](../../../../OSS/pytorch/aten/src/ATen/EmptyTensor.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ExpandBase.h`](../../../../OSS/pytorch/aten/src/ATen/ExpandBase.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ExpandUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/ExpandUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ExpandUtils.h`](../../../../OSS/pytorch/aten/src/ATen/ExpandUtils.h) | C/C++ source/header; notable declarations: InferExpandGeometryResult |
| [`aten/src/ATen/FakeTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/FakeTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/FakeTensor.h`](../../../../OSS/pytorch/aten/src/ATen/FakeTensor.h) | C/C++ source/header; notable declarations: FakeTensorMode, TensorImpl, VariableVersion, Tensor |
| [`aten/src/ATen/FakeTensorDispatchTables.cpp`](../../../../OSS/pytorch/aten/src/ATen/FakeTensorDispatchTables.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/FakeTensorDispatchTables.h`](../../../../OSS/pytorch/aten/src/ATen/FakeTensorDispatchTables.h) | C/C++ source/header; notable declarations: OperatorHandle, FakeDispatchCategory |
| [`aten/src/ATen/Formatting.h`](../../../../OSS/pytorch/aten/src/ATen/Formatting.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/FuncTorchTLS.cpp`](../../../../OSS/pytorch/aten/src/ATen/FuncTorchTLS.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/FuncTorchTLS.h`](../../../../OSS/pytorch/aten/src/ATen/FuncTorchTLS.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/FunctionalInverses.cpp`](../../../../OSS/pytorch/aten/src/ATen/FunctionalInverses.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/FunctionalStorageImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/FunctionalStorageImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/FunctionalStorageImpl.h`](../../../../OSS/pytorch/aten/src/ATen/FunctionalStorageImpl.h) | C/C++ source/header; notable declarations: InverseReturnMode, tuple_elements_are_owning, ViewMeta, TORCH_API, Update |
| [`aten/src/ATen/FunctionalTensorWrapper.cpp`](../../../../OSS/pytorch/aten/src/ATen/FunctionalTensorWrapper.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/FunctionalTensorWrapper.h`](../../../../OSS/pytorch/aten/src/ATen/FunctionalTensorWrapper.h) | C/C++ source/header; notable declarations: TORCH_API, _functionalize_aten_op |
| [`aten/src/ATen/FunctionalizeFallbackKernel.cpp`](../../../../OSS/pytorch/aten/src/ATen/FunctionalizeFallbackKernel.cpp) | C/C++ source/header; notable declarations: _, aten |
| [`aten/src/ATen/FunctionalizeFallbackKernel.h`](../../../../OSS/pytorch/aten/src/ATen/FunctionalizeFallbackKernel.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/Generator.h`](../../../../OSS/pytorch/aten/src/ATen/Generator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/InferSize.h`](../../../../OSS/pytorch/aten/src/ATen/InferSize.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/InitialTensorOptions.h`](../../../../OSS/pytorch/aten/src/ATen/InitialTensorOptions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Layout.h`](../../../../OSS/pytorch/aten/src/ATen/Layout.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/LegacyBatchedFallback.cpp`](../../../../OSS/pytorch/aten/src/ATen/LegacyBatchedFallback.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/LegacyBatchedFallback.h`](../../../../OSS/pytorch/aten/src/ATen/LegacyBatchedFallback.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/LegacyBatchedTensorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/LegacyBatchedTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/LegacyBatchedTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/LegacyBatchedTensorImpl.h) | C/C++ source/header; notable declarations: BatchDim, TORCH_API |
| [`aten/src/ATen/LegacyBatchingRegistrations.cpp`](../../../../OSS/pytorch/aten/src/ATen/LegacyBatchingRegistrations.cpp) | C/C++ source/header; notable declarations: _, aten |
| [`aten/src/ATen/LegacyVmapMode.cpp`](../../../../OSS/pytorch/aten/src/ATen/LegacyVmapMode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/LegacyVmapMode.h`](../../../../OSS/pytorch/aten/src/ATen/LegacyVmapMode.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/LegacyVmapTransforms.cpp`](../../../../OSS/pytorch/aten/src/ATen/LegacyVmapTransforms.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/LegacyVmapTransforms.h`](../../../../OSS/pytorch/aten/src/ATen/LegacyVmapTransforms.h) | C/C++ source/header; notable declarations: VmapPhysicalView, TORCH_API, VmapPhysicalToLogicalMap |
| [`aten/src/ATen/LinalgBackend.h`](../../../../OSS/pytorch/aten/src/ATen/LinalgBackend.h) | C/C++ source/header; notable declarations: LinalgBackend |
| [`aten/src/ATen/MapAllocator.cpp`](../../../../OSS/pytorch/aten/src/ATen/MapAllocator.cpp) | C/C++ source/header; notable declarations: MapInfo, stat, ReleaseContext |
| [`aten/src/ATen/MapAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/MapAllocator.h) | C/C++ source/header; notable declarations: MappedAllocatorModes, WithFd, TORCH_API |
| [`aten/src/ATen/MatrixRef.h`](../../../../OSS/pytorch/aten/src/ATen/MatrixRef.h) | C/C++ source/header; notable declarations: MatrixRef |
| [`aten/src/ATen/MemoryOverlap.cpp`](../../../../OSS/pytorch/aten/src/ATen/MemoryOverlap.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/MemoryOverlap.h`](../../../../OSS/pytorch/aten/src/ATen/MemoryOverlap.h) | C/C++ source/header; notable declarations: TensorImpl, TensorBase, MemOverlap, MemOverlapStatus |
| [`aten/src/ATen/NestedTensorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/NestedTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/NestedTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/NestedTensorImpl.h) | C/C++ source/header; notable declarations: NestedTensorImpl, TORCH_API |
| [`aten/src/ATen/NodeCreationHooks.cpp`](../../../../OSS/pytorch/aten/src/ATen/NodeCreationHooks.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/NodeCreationHooks.h`](../../../../OSS/pytorch/aten/src/ATen/NodeCreationHooks.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/NumericUtils.h`](../../../../OSS/pytorch/aten/src/ATen/NumericUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/OpMathType.h`](../../../../OSS/pytorch/aten/src/ATen/OpMathType.h) | C/C++ source/header; notable declarations: OpMathType |
| [`aten/src/ATen/OpaqueTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/OpaqueTensorImpl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/PTThreadPool.h`](../../../../OSS/pytorch/aten/src/ATen/PTThreadPool.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/PadNd.h`](../../../../OSS/pytorch/aten/src/ATen/PadNd.h) | C/C++ source/header; notable declarations: padding_mode |
| [`aten/src/ATen/Parallel-inl.h`](../../../../OSS/pytorch/aten/src/ATen/Parallel-inl.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Parallel.h`](../../../../OSS/pytorch/aten/src/ATen/Parallel.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/ParallelCommon.cpp`](../../../../OSS/pytorch/aten/src/ATen/ParallelCommon.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ParallelFuture.h`](../../../../OSS/pytorch/aten/src/ATen/ParallelFuture.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ParallelNative.cpp`](../../../../OSS/pytorch/aten/src/ATen/ParallelNative.cpp) | C/C++ source/header; notable declarations: ParallelRegionGuard |
| [`aten/src/ATen/ParallelNative.h`](../../../../OSS/pytorch/aten/src/ATen/ParallelNative.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ParallelOpenMP.cpp`](../../../../OSS/pytorch/aten/src/ATen/ParallelOpenMP.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ParallelOpenMP.h`](../../../../OSS/pytorch/aten/src/ATen/ParallelOpenMP.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ParallelThreadPoolNative.cpp`](../../../../OSS/pytorch/aten/src/ATen/ParallelThreadPoolNative.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/PythonTorchFunctionTLS.cpp`](../../../../OSS/pytorch/aten/src/ATen/PythonTorchFunctionTLS.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/PythonTorchFunctionTLS.h`](../../../../OSS/pytorch/aten/src/ATen/PythonTorchFunctionTLS.h) | C/C++ source/header; notable declarations: TorchFunctionDisabledState, TORCH_API |
| [`aten/src/ATen/ROCmCKGEMMConfig.h.in`](../../../../OSS/pytorch/aten/src/ATen/ROCmCKGEMMConfig.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`aten/src/ATen/ROCmCKSDPAConfig.h.in`](../../../../OSS/pytorch/aten/src/ATen/ROCmCKSDPAConfig.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`aten/src/ATen/ROCmFABackend.h`](../../../../OSS/pytorch/aten/src/ATen/ROCmFABackend.h) | C/C++ source/header; notable declarations: ROCmFABackend |
| [`aten/src/ATen/SDPBackend.h`](../../../../OSS/pytorch/aten/src/ATen/SDPBackend.h) | C/C++ source/header; notable declarations: SDPBackend |
| [`aten/src/ATen/SavedTensorHooks.cpp`](../../../../OSS/pytorch/aten/src/ATen/SavedTensorHooks.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/SavedTensorHooks.h`](../../../../OSS/pytorch/aten/src/ATen/SavedTensorHooks.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/Scalar.h`](../../../../OSS/pytorch/aten/src/ATen/Scalar.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ScalarOps.cpp`](../../../../OSS/pytorch/aten/src/ATen/ScalarOps.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ScalarOps.h`](../../../../OSS/pytorch/aten/src/ATen/ScalarOps.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ScalarType.h`](../../../../OSS/pytorch/aten/src/ATen/ScalarType.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/SequenceNumber.cpp`](../../../../OSS/pytorch/aten/src/ATen/SequenceNumber.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/SequenceNumber.h`](../../../../OSS/pytorch/aten/src/ATen/SequenceNumber.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/SmallVector.h`](../../../../OSS/pytorch/aten/src/ATen/SmallVector.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/SparseCsrTensorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/SparseCsrTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/SparseCsrTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/SparseCsrTensorImpl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/SparseCsrTensorUtils.h`](../../../../OSS/pytorch/aten/src/ATen/SparseCsrTensorUtils.h) | C/C++ source/header; notable declarations: CheckSparseTensorInvariants |
| [`aten/src/ATen/SparseTensorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/SparseTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/SparseTensorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/SparseTensorImpl.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/Storage.h`](../../../../OSS/pytorch/aten/src/ATen/Storage.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/StorageUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/StorageUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/StorageUtils.h`](../../../../OSS/pytorch/aten/src/ATen/StorageUtils.h) | C/C++ source/header; notable declarations: TensorBase |
| [`aten/src/ATen/Tensor.h`](../../../../OSS/pytorch/aten/src/ATen/Tensor.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorAccessor.h`](../../../../OSS/pytorch/aten/src/ATen/TensorAccessor.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorGeometry.cpp`](../../../../OSS/pytorch/aten/src/ATen/TensorGeometry.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorGeometry.h`](../../../../OSS/pytorch/aten/src/ATen/TensorGeometry.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/TensorIndexing.cpp`](../../../../OSS/pytorch/aten/src/ATen/TensorIndexing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorIndexing.h`](../../../../OSS/pytorch/aten/src/ATen/TensorIndexing.h) | C/C++ source/header; notable declarations: TensorIndexType, TORCH_API |
| [`aten/src/ATen/TensorIterator.cpp`](../../../../OSS/pytorch/aten/src/ATen/TensorIterator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorIterator.h`](../../../../OSS/pytorch/aten/src/ATen/TensorIterator.h) | C/C++ source/header; notable declarations: Tensor, OptionalTensorRef, TORCH_API, SplitUntil32Bit, FastSetupType, TensorIteratorConfig, TensorIterator |
| [`aten/src/ATen/TensorIteratorInternal.h`](../../../../OSS/pytorch/aten/src/ATen/TensorIteratorInternal.h) | C/C++ source/header; notable declarations: DimCounter |
| [`aten/src/ATen/TensorMeta.cpp`](../../../../OSS/pytorch/aten/src/ATen/TensorMeta.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorMeta.h`](../../../../OSS/pytorch/aten/src/ATen/TensorMeta.h) | C/C++ source/header; notable declarations: Tensor, TORCH_API, add_cpu, name |
| [`aten/src/ATen/TensorOperators.h`](../../../../OSS/pytorch/aten/src/ATen/TensorOperators.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorOptions.h`](../../../../OSS/pytorch/aten/src/ATen/TensorOptions.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorSubclassLikeUtils.h`](../../../../OSS/pytorch/aten/src/ATen/TensorSubclassLikeUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorUtils.cpp`](../../../../OSS/pytorch/aten/src/ATen/TensorUtils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/TensorUtils.h`](../../../../OSS/pytorch/aten/src/ATen/TensorUtils.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/ThreadLocalPythonObjects.cpp`](../../../../OSS/pytorch/aten/src/ATen/ThreadLocalPythonObjects.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ThreadLocalPythonObjects.h`](../../../../OSS/pytorch/aten/src/ATen/ThreadLocalPythonObjects.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/ThreadLocalState.cpp`](../../../../OSS/pytorch/aten/src/ATen/ThreadLocalState.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ThreadLocalState.h`](../../../../OSS/pytorch/aten/src/ATen/ThreadLocalState.h) | C/C++ source/header; notable declarations: FakeTensorMode, TORCH_API |
| [`aten/src/ATen/TracerMode.h`](../../../../OSS/pytorch/aten/src/ATen/TracerMode.h) | C/C++ source/header; notable declarations: NoTracerDispatchMode |
| [`aten/src/ATen/TypeDefault.h`](../../../../OSS/pytorch/aten/src/ATen/TypeDefault.h) | C/C++ source/header; notable declarations: Storage, Tensor, Context, Generator, Quantizer |
| [`aten/src/ATen/Utils.cpp`](../../../../OSS/pytorch/aten/src/ATen/Utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Utils.h`](../../../../OSS/pytorch/aten/src/ATen/Utils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Version.cpp`](../../../../OSS/pytorch/aten/src/ATen/Version.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/Version.h`](../../../../OSS/pytorch/aten/src/ATen/Version.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/VmapModeRegistrations.cpp`](../../../../OSS/pytorch/aten/src/ATen/VmapModeRegistrations.cpp) | C/C++ source/header; notable declarations: _, aten |
| [`aten/src/ATen/WrapDimUtils.h`](../../../../OSS/pytorch/aten/src/ATen/WrapDimUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/WrapDimUtilsMulti.h`](../../../../OSS/pytorch/aten/src/ATen/WrapDimUtilsMulti.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ZeroTensorFallback.cpp`](../../../../OSS/pytorch/aten/src/ATen/ZeroTensorFallback.cpp) | C/C++ source/header; notable declarations: _, aten |
| [`aten/src/ATen/accelerator/Graph.cpp`](../../../../OSS/pytorch/aten/src/ATen/accelerator/Graph.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/accelerator/Graph.h`](../../../../OSS/pytorch/aten/src/ATen/accelerator/Graph.h) | C/C++ source/header; notable declarations: TORCH_API |
| [`aten/src/ATen/autocast_mode.cpp`](../../../../OSS/pytorch/aten/src/ATen/autocast_mode.cpp) | C/C++ source/header; notable declarations: _, aten |
| [`aten/src/ATen/autocast_mode.h`](../../../../OSS/pytorch/aten/src/ATen/autocast_mode.h) | C/C++ source/header; notable declarations: CastPolicy, Redispatch, Ret, ArgList, WrapFunction_, Registered, WrapFunction |
| [`aten/src/ATen/benchmarks/quantize_per_channel.cpp`](../../../../OSS/pytorch/aten/src/ATen/benchmarks/quantize_per_channel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/benchmarks/stateful_conv1d.cpp`](../../../../OSS/pytorch/aten/src/ATen/benchmarks/stateful_conv1d.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/benchmarks/tensor_add.cpp`](../../../../OSS/pytorch/aten/src/ATen/benchmarks/tensor_add.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/ceil_div.h`](../../../../OSS/pytorch/aten/src/ATen/ceil_div.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/code_template.h`](../../../../OSS/pytorch/aten/src/ATen/code_template.h) | C/C++ source/header; notable declarations: TemplateEnv, CodeTemplate |
| [`aten/src/ATen/cpp_custom_type_hack.h`](../../../../OSS/pytorch/aten/src/ATen/cpp_custom_type_hack.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/div_rtn.h`](../../../../OSS/pytorch/aten/src/ATen/div_rtn.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/dlpack.h`](../../../../OSS/pytorch/aten/src/ATen/dlpack.h) | C/C++ source/header; notable declarations: DLPackExchangeAPIHeader |
| [`aten/src/ATen/jit_macros.h`](../../../../OSS/pytorch/aten/src/ATen/jit_macros.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/jiterator_macros.h`](../../../../OSS/pytorch/aten/src/ATen/jiterator_macros.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/record_function.cpp`](../../../../OSS/pytorch/aten/src/ATen/record_function.cpp) | C/C++ source/header; notable declarations: GlobalCallbackManager, CacheEntry, CallbackAndCounter, LocalCallbackManager |
| [`aten/src/ATen/record_function.h`](../../../../OSS/pytorch/aten/src/ATen/record_function.h) | C/C++ source/header; notable declarations: TORCH_API, C10_API_ENUM, hash, ObserverContext, RecordFunction, RecordFunctionCallbacksEntry, StepCallbacks, StartEndPair |

</details>
