# Component 024: c10 / direct files, benchmark, core, cuda, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 262 · **Common types:** `.cpp` 122, `.h` 112, `.bzl` 9, `.cu` 8, `.txt` 6, `.md` 3, `.oss` 1, `.in` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `c10`, `c10/benchmark`, `c10/core`, `c10/core/impl`, `c10/cuda`, `c10/cuda/impl`, `c10/cuda/test`, `c10/cuda/test/impl`, `c10/cuda/test/util`, `c10/hip`, `c10/macros`, `c10/metal`, `c10/mobile`, `c10/test`, `c10/test/core`, `c10/test/core/impl`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**c10 runtime foundation flow:** Read low-level value, device, dispatch-key, allocator, guard, error and utility contracts before their ATen consumers. A frontend chooses an operation; c10 owns fundamental runtime types and platform abstractions used to represent it; ATen consumes those contracts for tensor/operator behavior. When changing a low-level primitive, test lifetime, error and backend/guard behavior at its c10 tests and an ATen-facing test.

**Scope-specific walk:** `c10/core` defines dispatch keys, devices, scalar values, intrusive ownership and core runtime contracts; CUDA/HIP/MPS/mobile pieces add backend-specific guards or support. Follow one primitive from declaration to implementation and test, then see how ATen consumes it (component 005).

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [005](../components/005-aten-src-aten-core-cpu.md), [025](../components/025-c10-util-xpu.md), [034](../components/034-test-cpp.md) and the matching phase in [repo traversal Phase 3](../README.md#phase-3). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`c10/core/Event.h` — if()](<../../../../OSS/pytorch/c10/core/Event.h#L18>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/core/Event.h#L18)
- [`c10/test/util/Half_test.cpp` — halfbits2float()](<../../../../OSS/pytorch/c10/test/util/Half_test.cpp#L12>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/c10/test/util/Half_test.cpp#L12)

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
| [`c10/BUCK.oss`](../../../../OSS/pytorch/c10/BUCK.oss) | .oss text/data; first record: load("//tools/build_defs:glob_defs.bzl", "subdir_glob") |
| [`c10/CMakeLists.txt`](../../../../OSS/pytorch/c10/CMakeLists.txt) | Documentation: Main build file for the C10 library.; # Note that the C10 library should maintain minimal dependencies - especially,; it should not depend on any library that is implementation specific or; backe… |
| [`c10/benchmark/CMakeLists.txt`](../../../../OSS/pytorch/c10/benchmark/CMakeLists.txt) | Documentation: ---[ Benchmark binaries.; opening: file(GLOB_RECURSE C10_ALL_BENCH_FILES CONFIGURE_DEPENDS *.cpp) if(BUILD_TEST) foreach(bench_src ${C10_ALL_BENCH_FILES}) … |
| [`c10/benchmark/build.bzl`](../../../../OSS/pytorch/c10/benchmark/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/benchmark/intrusive_ptr_benchmark.cpp`](../../../../OSS/pytorch/c10/benchmark/intrusive_ptr_benchmark.cpp) | C/C++ source/header; notable declarations: Foo, Bar |
| [`c10/build.bzl`](../../../../OSS/pytorch/c10/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/core/Allocator.cpp`](../../../../OSS/pytorch/c10/core/Allocator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/Allocator.h`](../../../../OSS/pytorch/c10/core/Allocator.h) | C/C++ source/header; notable declarations: AllocationStreamInfo, MempoolIdHash, C10_API, AllocatorRegisterer, GatheredContext, Stat, struct, DurationStat |
| [`c10/core/AllocatorConfig.cpp`](../../../../OSS/pytorch/c10/core/AllocatorConfig.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/AllocatorConfig.h`](../../../../OSS/pytorch/c10/core/AllocatorConfig.h) | C/C++ source/header; notable declarations: ConfigTokenizer, C10_API, DeviceConfigParserHookRegistry |
| [`c10/core/AutogradState.cpp`](../../../../OSS/pytorch/c10/core/AutogradState.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/AutogradState.h`](../../../../OSS/pytorch/c10/core/AutogradState.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/Backend.h`](../../../../OSS/pytorch/c10/core/Backend.h) | C/C++ source/header; notable declarations: Backend |
| [`c10/core/CPUAllocator.cpp`](../../../../OSS/pytorch/c10/core/CPUAllocator.cpp) | C/C++ source/header; notable declarations: C10_API, DefaultMobileCPUAllocator |
| [`c10/core/CPUAllocator.h`](../../../../OSS/pytorch/c10/core/CPUAllocator.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/CachingDeviceAllocator.cpp`](../../../../OSS/pytorch/c10/core/CachingDeviceAllocator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/CachingDeviceAllocator.h`](../../../../OSS/pytorch/c10/core/CachingDeviceAllocator.h) | C/C++ source/header; notable declarations: DeviceStats, struct, BlockInfo, SegmentInfo, HostSegmentInfo, TraceEntry, Action, AnnotationEntry |
| [`c10/core/CompileTimeFunctionPointer.h`](../../../../OSS/pytorch/c10/core/CompileTimeFunctionPointer.h) | C/C++ source/header; notable declarations: CompileTimeFunctionPointer, is_compile_time_function_pointer |
| [`c10/core/ConstantSymNodeImpl.cpp`](../../../../OSS/pytorch/c10/core/ConstantSymNodeImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/ConstantSymNodeImpl.h`](../../../../OSS/pytorch/c10/core/ConstantSymNodeImpl.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/Contiguity.h`](../../../../OSS/pytorch/c10/core/Contiguity.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/CopyBytes.cpp`](../../../../OSS/pytorch/c10/core/CopyBytes.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/CopyBytes.h`](../../../../OSS/pytorch/c10/core/CopyBytes.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/DefaultDtype.cpp`](../../../../OSS/pytorch/c10/core/DefaultDtype.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/DefaultDtype.h`](../../../../OSS/pytorch/c10/core/DefaultDtype.h) | C/C++ source/header; notable declarations: TypeMeta |
| [`c10/core/DefaultTensorOptions.h`](../../../../OSS/pytorch/c10/core/DefaultTensorOptions.h) | C/C++ source/header; notable declarations: TensorOptions, DefaultTensorOptions |
| [`c10/core/Device.cpp`](../../../../OSS/pytorch/c10/core/Device.cpp) | C/C++ source/header; notable declarations: DeviceStringParsingState |
| [`c10/core/Device.h`](../../../../OSS/pytorch/c10/core/Device.h) | C/C++ source/header; notable declarations: C10_API, hash |
| [`c10/core/DeviceArray.h`](../../../../OSS/pytorch/c10/core/DeviceArray.h) | C/C++ source/header; notable declarations: DeviceArray |
| [`c10/core/DeviceCapability.h`](../../../../OSS/pytorch/c10/core/DeviceCapability.h) | C/C++ source/header; notable declarations: ScalarTypeIndex, C10_API |
| [`c10/core/DeviceGuard.h`](../../../../OSS/pytorch/c10/core/DeviceGuard.h) | C/C++ source/header; notable declarations: DeviceGuard, OptionalDeviceGuard |
| [`c10/core/DeviceType.cpp`](../../../../OSS/pytorch/c10/core/DeviceType.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/DeviceType.h`](../../../../OSS/pytorch/c10/core/DeviceType.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/DispatchKey.cpp`](../../../../OSS/pytorch/c10/core/DispatchKey.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/DispatchKey.h`](../../../../OSS/pytorch/c10/core/DispatchKey.h) | C/C++ source/header; notable declarations: BackendComponent, DispatchKey, hash |
| [`c10/core/DispatchKeySet.cpp`](../../../../OSS/pytorch/c10/core/DispatchKeySet.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/DispatchKeySet.h`](../../../../OSS/pytorch/c10/core/DispatchKeySet.h) | C/C++ source/header; notable declarations: FunctionalityOffsetAndMask, DispatchKeySet, Full, FullAfter, Raw, iterator, OpTableOffsetAndMask |
| [`c10/core/DynamicCast.h`](../../../../OSS/pytorch/c10/core/DynamicCast.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/Event.h`](../../../../OSS/pytorch/c10/core/Event.h) | C/C++ source/header; notable declarations: Event |
| [`c10/core/FakeTensorMode.h`](../../../../OSS/pytorch/c10/core/FakeTensorMode.h) | C/C++ source/header; notable declarations: TensorImpl, C10_API, ConstantAliases |
| [`c10/core/GeneratorImpl.cpp`](../../../../OSS/pytorch/c10/core/GeneratorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/GeneratorImpl.h`](../../../../OSS/pytorch/c10/core/GeneratorImpl.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/GradMode.cpp`](../../../../OSS/pytorch/c10/core/GradMode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/GradMode.h`](../../../../OSS/pytorch/c10/core/GradMode.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/GraphExecGroupState.cpp`](../../../../OSS/pytorch/c10/core/GraphExecGroupState.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/GraphExecGroupState.h`](../../../../OSS/pytorch/c10/core/GraphExecGroupState.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/InferenceMode.cpp`](../../../../OSS/pytorch/c10/core/InferenceMode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/InferenceMode.h`](../../../../OSS/pytorch/c10/core/InferenceMode.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/Layout.h`](../../../../OSS/pytorch/c10/core/Layout.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/MemoryFormat.h`](../../../../OSS/pytorch/c10/core/MemoryFormat.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/OptionalRef.h`](../../../../OSS/pytorch/c10/core/OptionalRef.h) | C/C++ source/header; notable declarations: OptionalRef |
| [`c10/core/PyHandleCache.h`](../../../../OSS/pytorch/c10/core/PyHandleCache.h) | C/C++ source/header; notable declarations: PyHandleCache |
| [`c10/core/QEngine.h`](../../../../OSS/pytorch/c10/core/QEngine.h) | C/C++ source/header; notable declarations: QEngine |
| [`c10/core/QScheme.h`](../../../../OSS/pytorch/c10/core/QScheme.h) | C/C++ source/header; notable declarations: QScheme |
| [`c10/core/RefcountedDeleter.cpp`](../../../../OSS/pytorch/c10/core/RefcountedDeleter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/RefcountedDeleter.h`](../../../../OSS/pytorch/c10/core/RefcountedDeleter.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/RingBuffer.h`](../../../../OSS/pytorch/c10/core/RingBuffer.h) | C/C++ source/header; notable declarations: RingBuffer |
| [`c10/core/SafePyObject.cpp`](../../../../OSS/pytorch/c10/core/SafePyObject.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/SafePyObject.h`](../../../../OSS/pytorch/c10/core/SafePyObject.h) | C/C++ source/header; notable declarations: C10_API, SafePyObjectT |
| [`c10/core/Scalar.cpp`](../../../../OSS/pytorch/c10/core/Scalar.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/Scalar.h`](../../../../OSS/pytorch/c10/core/Scalar.h) | C/C++ source/header; notable declarations: C10_API, Tag |
| [`c10/core/ScalarType.cpp`](../../../../OSS/pytorch/c10/core/ScalarType.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/ScalarType.h`](../../../../OSS/pytorch/c10/core/ScalarType.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/ScalarTypeToTypeMeta.h`](../../../../OSS/pytorch/c10/core/ScalarTypeToTypeMeta.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/Storage.cpp`](../../../../OSS/pytorch/c10/core/Storage.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/Storage.h`](../../../../OSS/pytorch/c10/core/Storage.h) | C/C++ source/header; notable declarations: Storage, C10_API, use_byte_size_t, unsafe_borrow_t, MaybeOwnedTraits, ExclusivelyOwnedTraits |
| [`c10/core/StorageImpl.cpp`](../../../../OSS/pytorch/c10/core/StorageImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/StorageImpl.h`](../../../../OSS/pytorch/c10/core/StorageImpl.h) | C/C++ source/header; notable declarations: C10_API, use_byte_size_t, TargetTraits |
| [`c10/core/StorageMaterializer.h`](../../../../OSS/pytorch/c10/core/StorageMaterializer.h) | C/C++ source/header; notable declarations: StorageImpl |
| [`c10/core/Stream.cpp`](../../../../OSS/pytorch/c10/core/Stream.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/Stream.h`](../../../../OSS/pytorch/c10/core/Stream.h) | C/C++ source/header; notable declarations: C10_API, Unsafe, Default, StreamData3, hash |
| [`c10/core/StreamGuard.h`](../../../../OSS/pytorch/c10/core/StreamGuard.h) | C/C++ source/header; notable declarations: StreamGuard, OptionalStreamGuard, MultiStreamGuard |
| [`c10/core/SymBool.cpp`](../../../../OSS/pytorch/c10/core/SymBool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/SymBool.h`](../../../../OSS/pytorch/c10/core/SymBool.h) | C/C++ source/header; notable declarations: SymInt, C10_API |
| [`c10/core/SymFloat.cpp`](../../../../OSS/pytorch/c10/core/SymFloat.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/SymFloat.h`](../../../../OSS/pytorch/c10/core/SymFloat.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/SymInt.cpp`](../../../../OSS/pytorch/c10/core/SymInt.cpp) | C/C++ source/header; notable declarations: Convert |
| [`c10/core/SymInt.h`](../../../../OSS/pytorch/c10/core/SymInt.h) | C/C++ source/header; notable declarations: SymFloat, C10_API, Unchecked, numeric_limits |
| [`c10/core/SymIntArrayRef.cpp`](../../../../OSS/pytorch/c10/core/SymIntArrayRef.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/SymIntArrayRef.h`](../../../../OSS/pytorch/c10/core/SymIntArrayRef.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/SymNodeImpl.cpp`](../../../../OSS/pytorch/c10/core/SymNodeImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/SymNodeImpl.h`](../../../../OSS/pytorch/c10/core/SymNodeImpl.h) | C/C++ source/header; notable declarations: SymNodeImpl, C10_API |
| [`c10/core/SymbolicShapeMeta.cpp`](../../../../OSS/pytorch/c10/core/SymbolicShapeMeta.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/SymbolicShapeMeta.h`](../../../../OSS/pytorch/c10/core/SymbolicShapeMeta.h) | C/C++ source/header; notable declarations: C10_API, avail |
| [`c10/core/TensorImpl.cpp`](../../../../OSS/pytorch/c10/core/TensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/TensorImpl.h`](../../../../OSS/pytorch/c10/core/TensorImpl.h) | C/C++ source/header; notable declarations: Tensor, TensorBase, C10_API, FakeSymMemo, FakeItemMemo, VersionCounter, Disabled, ImplType |
| [`c10/core/TensorOptions.cpp`](../../../../OSS/pytorch/c10/core/TensorOptions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/TensorOptions.h`](../../../../OSS/pytorch/c10/core/TensorOptions.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/UndefinedTensorImpl.cpp`](../../../../OSS/pytorch/c10/core/UndefinedTensorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/UndefinedTensorImpl.h`](../../../../OSS/pytorch/c10/core/UndefinedTensorImpl.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/WrapDimMinimal.cpp`](../../../../OSS/pytorch/c10/core/WrapDimMinimal.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/WrapDimMinimal.h`](../../../../OSS/pytorch/c10/core/WrapDimMinimal.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/alignment.h`](../../../../OSS/pytorch/c10/core/alignment.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/build.bzl`](../../../../OSS/pytorch/c10/core/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/core/impl/COW.cpp`](../../../../OSS/pytorch/c10/core/impl/COW.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/COW.h`](../../../../OSS/pytorch/c10/core/impl/COW.h) | C/C++ source/header; notable declarations: StorageImpl, DataPtr |
| [`c10/core/impl/COWDeleter.cpp`](../../../../OSS/pytorch/c10/core/impl/COWDeleter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/COWDeleter.h`](../../../../OSS/pytorch/c10/core/impl/COWDeleter.h) | C/C++ source/header; notable declarations: COWCompletion, C10_API |
| [`c10/core/impl/DeviceGuardImplInterface.cpp`](../../../../OSS/pytorch/c10/core/impl/DeviceGuardImplInterface.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/DeviceGuardImplInterface.h`](../../../../OSS/pytorch/c10/core/impl/DeviceGuardImplInterface.h) | C/C++ source/header; notable declarations: DataPtr, EventFlag, C10_API, NoOpDeviceGuardImpl |
| [`c10/core/impl/FakeGuardImpl.h`](../../../../OSS/pytorch/c10/core/impl/FakeGuardImpl.h) | C/C++ source/header; notable declarations: FakeGuardImpl |
| [`c10/core/impl/FakeTensorModeTLS.cpp`](../../../../OSS/pytorch/c10/core/impl/FakeTensorModeTLS.cpp) | C/C++ source/header; notable declarations: FakeTensorModeTLSState |
| [`c10/core/impl/FakeTensorModeTLS.h`](../../../../OSS/pytorch/c10/core/impl/FakeTensorModeTLS.h) | C/C++ source/header; notable declarations: FakeTensorMode, C10_API |
| [`c10/core/impl/GPUTrace.cpp`](../../../../OSS/pytorch/c10/core/impl/GPUTrace.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/GPUTrace.h`](../../../../OSS/pytorch/c10/core/impl/GPUTrace.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/impl/InlineDeviceGuard.h`](../../../../OSS/pytorch/c10/core/impl/InlineDeviceGuard.h) | C/C++ source/header; notable declarations: InlineDeviceGuard, InlineOptionalDeviceGuard |
| [`c10/core/impl/InlineEvent.h`](../../../../OSS/pytorch/c10/core/impl/InlineEvent.h) | C/C++ source/header; notable declarations: InlineEvent |
| [`c10/core/impl/InlineStreamGuard.h`](../../../../OSS/pytorch/c10/core/impl/InlineStreamGuard.h) | C/C++ source/header; notable declarations: InlineStreamGuard, InlineOptionalStreamGuard, InlineMultiStreamGuard |
| [`c10/core/impl/LocalDispatchKeySet.cpp`](../../../../OSS/pytorch/c10/core/impl/LocalDispatchKeySet.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/LocalDispatchKeySet.h`](../../../../OSS/pytorch/c10/core/impl/LocalDispatchKeySet.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/impl/PyInterpreter.cpp`](../../../../OSS/pytorch/c10/core/impl/PyInterpreter.cpp) | C/C++ source/header; notable declarations: NoopPyInterpreterVTable |
| [`c10/core/impl/PyInterpreter.h`](../../../../OSS/pytorch/c10/core/impl/PyInterpreter.h) | C/C++ source/header; notable declarations: IValue, OperatorHandle, TensorImpl, PyObjectSlot, C10_API |
| [`c10/core/impl/PyInterpreterHooks.cpp`](../../../../OSS/pytorch/c10/core/impl/PyInterpreterHooks.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/PyInterpreterHooks.h`](../../../../OSS/pytorch/c10/core/impl/PyInterpreterHooks.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/impl/PyObjectSlot.h`](../../../../OSS/pytorch/c10/core/impl/PyObjectSlot.h) | C/C++ source/header; notable declarations: PyObjectPreservation, C10_API |
| [`c10/core/impl/PythonDispatcherTLS.cpp`](../../../../OSS/pytorch/c10/core/impl/PythonDispatcherTLS.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/PythonDispatcherTLS.h`](../../../../OSS/pytorch/c10/core/impl/PythonDispatcherTLS.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/impl/README-cow.md`](../../../../OSS/pytorch/c10/core/impl/README-cow.md) | Documentation: Copy-on-write storage; Thread-safety; CUDA streams and capture; Retention and explicit completion; opening: Copy-on-write storage ===================== This library adds support for copy-on-write… |
| [`c10/core/impl/README.md`](../../../../OSS/pytorch/c10/core/impl/README.md) | Documentation; opening: c10/core/impl provides headers for functionality that is only needed in very *specific* use-cases (e.g., you are definin… |
| [`c10/core/impl/SizesAndStrides.cpp`](../../../../OSS/pytorch/c10/core/impl/SizesAndStrides.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/SizesAndStrides.h`](../../../../OSS/pytorch/c10/core/impl/SizesAndStrides.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/core/impl/TorchDispatchModeTLS.cpp`](../../../../OSS/pytorch/c10/core/impl/TorchDispatchModeTLS.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/TorchDispatchModeTLS.h`](../../../../OSS/pytorch/c10/core/impl/TorchDispatchModeTLS.h) | C/C++ source/header; notable declarations: TorchDispatchModeKey, C10_API |
| [`c10/core/impl/VirtualGuardImpl.h`](../../../../OSS/pytorch/c10/core/impl/VirtualGuardImpl.h) | C/C++ source/header; notable declarations: VirtualGuardImpl |
| [`c10/core/impl/alloc_cpu.cpp`](../../../../OSS/pytorch/c10/core/impl/alloc_cpu.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/impl/alloc_cpu.h`](../../../../OSS/pytorch/c10/core/impl/alloc_cpu.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/thread_pool.cpp`](../../../../OSS/pytorch/c10/core/thread_pool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/core/thread_pool.h`](../../../../OSS/pytorch/c10/core/thread_pool.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/cuda/CMakeLists.txt`](../../../../OSS/pytorch/c10/cuda/CMakeLists.txt) | Documentation: Build file for the C10 CUDA.; # C10 CUDA is a minimal library, but it does depend on CUDA.; ---[ Configure macro file.; Probably have to do this :(; opening: include(../../cmake/public/utils.cmak… |
| [`c10/cuda/CUDAAlgorithm.h`](../../../../OSS/pytorch/c10/cuda/CUDAAlgorithm.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAAllocatorConfig.cpp`](../../../../OSS/pytorch/c10/cuda/CUDAAllocatorConfig.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAAllocatorConfig.h`](../../../../OSS/pytorch/c10/cuda/CUDAAllocatorConfig.h) | C/C++ source/header; notable declarations: Expandable_Segments_Handle_Type, ExpandableSegmentReserveSpec, ExpandableSegmentReserveDecision, C10_CUDA_API |
| [`c10/cuda/CUDACachingAllocator.cpp`](../../../../OSS/pytorch/c10/cuda/CUDACachingAllocator.cpp) | C/C++ source/header; notable declarations: ShareableHandleType, Block, PrivatePool, BlockComparatorSizeCounterAddress, BlockComparatorAddress, BlockPool, ExpandableSegment, SegmentRange |
| [`c10/cuda/CUDACachingAllocator.h`](../../../../OSS/pytorch/c10/cuda/CUDACachingAllocator.h) | C/C++ source/header; notable declarations: C10_CUDA_API, AllocatorState, AllocatorConfigInfo, SnapshotInfo, CheckpointDelta, ShareableHandle, StreamSegmentSize, CUDAAllocator |
| [`c10/cuda/CUDADeviceAssertion.h`](../../../../OSS/pytorch/c10/cuda/CUDADeviceAssertion.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDADeviceAssertionHost.cpp`](../../../../OSS/pytorch/c10/cuda/CUDADeviceAssertionHost.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDADeviceAssertionHost.h`](../../../../OSS/pytorch/c10/cuda/CUDADeviceAssertionHost.h) | C/C++ source/header; notable declarations: DeviceAssertionData, DeviceAssertionsData, CUDAKernelLaunchInfo, C10_CUDA_API |
| [`c10/cuda/CUDAEvent.h`](../../../../OSS/pytorch/c10/cuda/CUDAEvent.h) | C/C++ source/header; notable declarations: CUDAEvent, CUDAEventPool, alignas |
| [`c10/cuda/CUDAException.cpp`](../../../../OSS/pytorch/c10/cuda/CUDAException.cpp) | C/C++ source/header; notable declarations: CUDAErrorLogBuffer, CUDAErrorLogCallbackRegistration |
| [`c10/cuda/CUDAException.h`](../../../../OSS/pytorch/c10/cuda/CUDAException.h) | C/C++ source/header; notable declarations: C10_CUDA_API |
| [`c10/cuda/CUDAFunctions.cpp`](../../../../OSS/pytorch/c10/cuda/CUDAFunctions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAFunctions.h`](../../../../OSS/pytorch/c10/cuda/CUDAFunctions.h) | C/C++ source/header; notable declarations: CUDAStream, SyncDebugMode, WarningState |
| [`c10/cuda/CUDAGraphMemory.cpp`](../../../../OSS/pytorch/c10/cuda/CUDAGraphMemory.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAGraphMemory.h`](../../../../OSS/pytorch/c10/cuda/CUDAGraphMemory.h) | C/C++ source/header; notable declarations: CaptureRegistration |
| [`c10/cuda/CUDAGraphsC10Utils.h`](../../../../OSS/pytorch/c10/cuda/CUDAGraphsC10Utils.h) | C/C++ source/header; notable declarations: C10_CUDA_API, CaptureStatus, CaptureInfo |
| [`c10/cuda/CUDAGuard.h`](../../../../OSS/pytorch/c10/cuda/CUDAGuard.h) | C/C++ source/header; notable declarations: CUDAGuard, OptionalCUDAGuard, CUDAStreamGuard, OptionalCUDAStreamGuard, CUDAMultiStreamGuard |
| [`c10/cuda/CUDAMacros.h`](../../../../OSS/pytorch/c10/cuda/CUDAMacros.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAMallocAsyncAllocator.cpp`](../../../../OSS/pytorch/c10/cuda/CUDAMallocAsyncAllocator.cpp) | C/C++ source/header; notable declarations: UsageStream, UsageStreamHash, PtrUsage, CudaMallocAsyncAllocator |
| [`c10/cuda/CUDAMathCompat.h`](../../../../OSS/pytorch/c10/cuda/CUDAMathCompat.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAMiscFunctions.cpp`](../../../../OSS/pytorch/c10/cuda/CUDAMiscFunctions.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAMiscFunctions.h`](../../../../OSS/pytorch/c10/cuda/CUDAMiscFunctions.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/CUDAStream.cpp`](../../../../OSS/pytorch/c10/cuda/CUDAStream.cpp) | C/C++ source/header; notable declarations: StreamIdType |
| [`c10/cuda/CUDAStream.h`](../../../../OSS/pytorch/c10/cuda/CUDAStream.h) | C/C++ source/header; notable declarations: C10_CUDA_API, Unchecked, c10, hash |
| [`c10/cuda/PeerToPeerAccess.cpp`](../../../../OSS/pytorch/c10/cuda/PeerToPeerAccess.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/PeerToPeerAccess.h`](../../../../OSS/pytorch/c10/cuda/PeerToPeerAccess.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/README.md`](../../../../OSS/pytorch/c10/cuda/README.md) | Documentation; opening: c10/cuda is a core library with CUDA functionality. It is distinguished from c10 in that it links against the CUDA libra… |
| [`c10/cuda/build.bzl`](../../../../OSS/pytorch/c10/cuda/build.bzl) | Build/configuration source; key forms: define_targets, ines, initions |
| [`c10/cuda/driver_api.cpp`](../../../../OSS/pytorch/c10/cuda/driver_api.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/driver_api.h`](../../../../OSS/pytorch/c10/cuda/driver_api.h) | C/C++ source/header; notable declarations: DriverAPI |
| [`c10/cuda/impl/CUDAGraphMemory.h`](../../../../OSS/pytorch/c10/cuda/impl/CUDAGraphMemory.h) | C/C++ source/header; notable declarations: AllocationContext, CaptureTracker, CaptureTreeNode |
| [`c10/cuda/impl/CUDAGuardImpl.cpp`](../../../../OSS/pytorch/c10/cuda/impl/CUDAGuardImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/impl/CUDAGuardImpl.h`](../../../../OSS/pytorch/c10/cuda/impl/CUDAGuardImpl.h) | C/C++ source/header; notable declarations: C10_CUDA_API |
| [`c10/cuda/impl/CUDATest.cpp`](../../../../OSS/pytorch/c10/cuda/impl/CUDATest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/impl/CUDATest.h`](../../../../OSS/pytorch/c10/cuda/impl/CUDATest.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/impl/cuda_cmake_macros.h.in`](../../../../OSS/pytorch/c10/cuda/impl/cuda_cmake_macros.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`c10/cuda/test/CMakeLists.txt`](../../../../OSS/pytorch/c10/cuda/test/CMakeLists.txt) | Documentation: ---[ Test binaries.; opening: set(C10_CUDA_ALL_TEST_FILES impl/CUDAAssertionsTest_1_var_test.cu impl/CUDAAssertionsTest_catches_stream.cu impl/CUDAAss… |
| [`c10/cuda/test/build.bzl`](../../../../OSS/pytorch/c10/cuda/test/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/cuda/test/impl/CUDAAssertionsTest_1_var_test.cu`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDAAssertionsTest_1_var_test.cu) | CUDA source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDAAssertionsTest_catches_stream.cu`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDAAssertionsTest_catches_stream.cu) | CUDA source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDAAssertionsTest_catches_thread_and_block_and_device.cu`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDAAssertionsTest_catches_thread_and_block_and_device.cu) | CUDA source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDAAssertionsTest_from_2_processes.cu`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDAAssertionsTest_from_2_processes.cu) | CUDA source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDAAssertionsTest_multiple_writes_from_blocks_and_threads.cu`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDAAssertionsTest_multiple_writes_from_blocks_and_threads.cu) | CUDA source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDAAssertionsTest_multiple_writes_from_multiple_blocks.cu`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDAAssertionsTest_multiple_writes_from_multiple_blocks.cu) | CUDA source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDAAssertionsTest_multiple_writes_from_same_block.cu`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDAAssertionsTest_multiple_writes_from_same_block.cu) | CUDA source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDACachingAllocatorIpcReserveTest.cpp`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDACachingAllocatorIpcReserveTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDACachingAllocatorReserveDeviceTest.cpp`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDACachingAllocatorReserveDeviceTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDACachingAllocatorReserveTest.cpp`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDACachingAllocatorReserveTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/test/impl/CUDATest.cpp`](../../../../OSS/pytorch/c10/cuda/test/impl/CUDATest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/cuda/test/util/TypeIndex_test.cu`](../../../../OSS/pytorch/c10/cuda/test/util/TypeIndex_test.cu) | CUDA source/header; notable declarations: CharTag |
| [`c10/hip/CMakeLists.txt`](../../../../OSS/pytorch/c10/hip/CMakeLists.txt) | Documentation: Build file for the C10 HIP. This directory doesn't actually contain; any files; these files are copied over by the HIPIFY script in tools/amd_build; # At the moment, this cmake is NOT standalone;… |
| [`c10/macros/Export.h`](../../../../OSS/pytorch/c10/macros/Export.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/macros/Macros.h`](../../../../OSS/pytorch/c10/macros/Macros.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/macros/build.bzl`](../../../../OSS/pytorch/c10/macros/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/macros/cmake_macros.h`](../../../../OSS/pytorch/c10/macros/cmake_macros.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/metal/atomic.h`](../../../../OSS/pytorch/c10/metal/atomic.h) | C/C++ source/header; notable declarations: AtomicType |
| [`c10/metal/common.h`](../../../../OSS/pytorch/c10/metal/common.h) | C/C++ source/header; notable declarations: alignas, OpMathType, ScalarType |
| [`c10/metal/error.h`](../../../../OSS/pytorch/c10/metal/error.h) | C/C++ source/header; notable declarations: ErrorMessage, ErrorMessages |
| [`c10/metal/expm1f.h`](../../../../OSS/pytorch/c10/metal/expm1f.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/metal/float8.h`](../../../../OSS/pytorch/c10/metal/float8.h) | C/C++ source/header; notable declarations: alignas |
| [`c10/metal/igamma.h`](../../../../OSS/pytorch/c10/metal/igamma.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/metal/indexing.h`](../../../../OSS/pytorch/c10/metal/indexing.h) | C/C++ source/header; notable declarations: NAME |
| [`c10/metal/random.h`](../../../../OSS/pytorch/c10/metal/random.h) | C/C++ source/header; notable declarations: RandSampler |
| [`c10/metal/reduction_utils.h`](../../../../OSS/pytorch/c10/metal/reduction_utils.h) | C/C++ source/header; notable declarations: simd_type, MaxOp, MinOp |
| [`c10/metal/special_math.h`](../../../../OSS/pytorch/c10/metal/special_math.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/metal/utils.h`](../../../../OSS/pytorch/c10/metal/utils.h) | C/C++ source/header; notable declarations: vectypes, AccumulationType, alignas, pair |
| [`c10/mobile/CPUCachingAllocator.cpp`](../../../../OSS/pytorch/c10/mobile/CPUCachingAllocator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/mobile/CPUCachingAllocator.h`](../../../../OSS/pytorch/c10/mobile/CPUCachingAllocator.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/mobile/CPUProfilingAllocator.cpp`](../../../../OSS/pytorch/c10/mobile/CPUProfilingAllocator.cpp) | C/C++ source/header; notable declarations: MemBlock, EventType, MemEvent |
| [`c10/mobile/CPUProfilingAllocator.h`](../../../../OSS/pytorch/c10/mobile/CPUProfilingAllocator.h) | C/C++ source/header; notable declarations: C10_API |
| [`c10/mobile/build.bzl`](../../../../OSS/pytorch/c10/mobile/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/ovrsource_defs.bzl`](../../../../OSS/pytorch/c10/ovrsource_defs.bzl) | Build/configuration source; key forms: define_c10_ovrsource, define_ovrsource_targets, ine_c10_ovrsource |
| [`c10/test/CMakeLists.txt`](../../../../OSS/pytorch/c10/test/CMakeLists.txt) | Documentation: ---[ Test binaries.; ---[ C++17/20 header compilation test; opening: file(GLOB_RECURSE C10_ALL_TEST_FILES CONFIGURE_DEPENDS *_test.cpp) if(BUILD_TEST) foreach(test_src ${C10_ALL_TEST_FILES}… |
| [`c10/test/build.bzl`](../../../../OSS/pytorch/c10/test/build.bzl) | Build/configuration source; key forms: define_targets |
| [`c10/test/core/AllocatorConfig_test.cpp`](../../../../OSS/pytorch/c10/test/core/AllocatorConfig_test.cpp) | C/C++ source/header; notable declarations: ExtendedAllocatorConfig |
| [`c10/test/core/CompileTimeFunctionPointer_test.cpp`](../../../../OSS/pytorch/c10/test/core/CompileTimeFunctionPointer_test.cpp) | C/C++ source/header; notable declarations: Executor |
| [`c10/test/core/DeviceGuard_test.cpp`](../../../../OSS/pytorch/c10/test/core/DeviceGuard_test.cpp) | C/C++ source/header; notable declarations: ZeroDeviceGuardImpl |
| [`c10/test/core/Device_test.cpp`](../../../../OSS/pytorch/c10/test/core/Device_test.cpp) | C/C++ source/header; notable declarations: ExpectedDeviceTestResult |
| [`c10/test/core/DispatchKeySet_test.cpp`](../../../../OSS/pytorch/c10/test/core/DispatchKeySet_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/core/Scalar_test.cpp`](../../../../OSS/pytorch/c10/test/core/Scalar_test.cpp) | C/C++ source/header; notable declarations: SymbolicConstantNode |
| [`c10/test/core/StreamGuard_test.cpp`](../../../../OSS/pytorch/c10/test/core/StreamGuard_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/core/SymInt_test.cpp`](../../../../OSS/pytorch/c10/test/core/SymInt_test.cpp) | C/C++ source/header; notable declarations: SymNodeWithoutStr, ConstantIntPretendingToBeSymbolicSymNodeImpl, MinWrapper, MaxWrapper |
| [`c10/test/core/impl/InlineDeviceGuard_test.cpp`](../../../../OSS/pytorch/c10/test/core/impl/InlineDeviceGuard_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/core/impl/InlineStreamGuard_test.cpp`](../../../../OSS/pytorch/c10/test/core/impl/InlineStreamGuard_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/core/impl/SizesAndStrides_test.cpp`](../../../../OSS/pytorch/c10/test/core/impl/SizesAndStrides_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/core/impl/cow_test.cpp`](../../../../OSS/pytorch/c10/test/core/impl/cow_test.cpp) | C/C++ source/header; notable declarations: DeleteTracker, ContextTest, MyDeleterContext, FailingAllocator |
| [`c10/test/mobile/CPUCachingAllocator_test.cpp`](../../../../OSS/pytorch/c10/test/mobile/CPUCachingAllocator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/ApproximateClock_test.cpp`](../../../../OSS/pytorch/c10/test/util/ApproximateClock_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/ArrayRef_test.cpp`](../../../../OSS/pytorch/c10/test/util/ArrayRef_test.cpp) | C/C++ source/header; notable declarations: ctor_from_container_test_span_ |
| [`c10/test/util/Bitset_test.cpp`](../../../../OSS/pytorch/c10/test/util/Bitset_test.cpp) | C/C++ source/header; notable declarations: IndexCallbackMock |
| [`c10/test/util/ConstexprCrc_test.cpp`](../../../../OSS/pytorch/c10/test/util/ConstexprCrc_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/DeadlockDetection_test.cpp`](../../../../OSS/pytorch/c10/test/util/DeadlockDetection_test.cpp) | C/C++ source/header; notable declarations: DummyPythonGILHooks |
| [`c10/test/util/Enumerate_test.cpp`](../../../../OSS/pytorch/c10/test/util/Enumerate_test.cpp) | C/C++ source/header; notable declarations: IsConstReference, CStringRange, Sentinel |
| [`c10/test/util/Half_test.cpp`](../../../../OSS/pytorch/c10/test/util/Half_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/IntrusiveList_test.cpp`](../../../../OSS/pytorch/c10/test/util/IntrusiveList_test.cpp) | C/C++ source/header; notable declarations: ListItem |
| [`c10/test/util/LeftRight_test.cpp`](../../../../OSS/pytorch/c10/test/util/LeftRight_test.cpp) | C/C++ source/header; notable declarations: MyException |
| [`c10/test/util/Macros.h`](../../../../OSS/pytorch/c10/test/util/Macros.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/NetworkFlow_test.cpp`](../../../../OSS/pytorch/c10/test/util/NetworkFlow_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/Semaphore_test.cpp`](../../../../OSS/pytorch/c10/test/util/Semaphore_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/Synchronized_test.cpp`](../../../../OSS/pytorch/c10/test/util/Synchronized_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/ThreadLocalDebugInfo_test.cpp`](../../../../OSS/pytorch/c10/test/util/ThreadLocalDebugInfo_test.cpp) | C/C++ source/header; notable declarations: MyDebugInfo |
| [`c10/test/util/ThreadLocal_test.cpp`](../../../../OSS/pytorch/c10/test/util/ThreadLocal_test.cpp) | C/C++ source/header; notable declarations: Foo, A |
| [`c10/test/util/TypeIndex_test.cpp`](../../../../OSS/pytorch/c10/test/util/TypeIndex_test.cpp) | C/C++ source/header; notable declarations: CharTag, Dummy, Functor, Outer, Inner, Class, Type |
| [`c10/test/util/TypeSafeSignMath_test.cpp`](../../../../OSS/pytorch/c10/test/util/TypeSafeSignMath_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/WaitCounter_test.cpp`](../../../../OSS/pytorch/c10/test/util/WaitCounter_test.cpp) | C/C++ source/header; notable declarations: CounterState, MockWaitCounterBackend, MockWaitCounterBackendFactory, NullBackendFactory, TimingBackend, TimingBackendFactory |
| [`c10/test/util/accumulate_test.cpp`](../../../../OSS/pytorch/c10/test/util/accumulate_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/bfloat16_test.cpp`](../../../../OSS/pytorch/c10/test/util/bfloat16_test.cpp) | C/C++ source/header; notable declarations: BFloat16TestParam, BFloat16Test |
| [`c10/test/util/bit_cast_test.cpp`](../../../../OSS/pytorch/c10/test/util/bit_cast_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/complex_math_test.cpp`](../../../../OSS/pytorch/c10/test/util/complex_math_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/complex_math_test_common.h`](../../../../OSS/pytorch/c10/test/util/complex_math_test_common.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/complex_test.cpp`](../../../../OSS/pytorch/c10/test/util/complex_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/complex_test_common.h`](../../../../OSS/pytorch/c10/test/util/complex_test_common.h) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/cpp17_header_build_check.cpp`](../../../../OSS/pytorch/c10/test/util/cpp17_header_build_check.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/error_test.cpp`](../../../../OSS/pytorch/c10/test/util/error_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/exception_test.cpp`](../../../../OSS/pytorch/c10/test/util/exception_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/flags_test.cpp`](../../../../OSS/pytorch/c10/test/util/flags_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/generic_math_test.cpp`](../../../../OSS/pytorch/c10/test/util/generic_math_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/intrusive_ptr_test.cpp`](../../../../OSS/pytorch/c10/test/util/intrusive_ptr_test.cpp) | C/C++ source/header; notable declarations: SomeClass0Parameters, SomeClass1Parameter, SomeClass2Parameters, SomeBaseClass, SomeChildClass, DestructableMock, ChildDestructableMock, NullType1 |
| [`c10/test/util/irange_test.cpp`](../../../../OSS/pytorch/c10/test/util/irange_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/lazy_test.cpp`](../../../../OSS/pytorch/c10/test/util/lazy_test.cpp) | C/C++ source/header; notable declarations: LazyString |
| [`c10/test/util/logging_test.cpp`](../../../../OSS/pytorch/c10/test/util/logging_test.cpp) | C/C++ source/header; notable declarations: EnforceEqWithCaller, Noncopyable, CountingLazyString |
| [`c10/test/util/nofatal_test.cpp`](../../../../OSS/pytorch/c10/test/util/nofatal_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/optional_test.cpp`](../../../../OSS/pytorch/c10/test/util/optional_test.cpp) | C/C++ source/header; notable declarations: OptionalTest, SelfCompareTest, CmpTest |
| [`c10/test/util/ordered_preserving_dict_test.cpp`](../../../../OSS/pytorch/c10/test/util/ordered_preserving_dict_test.cpp) | C/C++ source/header; notable declarations: BadHash |
| [`c10/test/util/overflows_test.cpp`](../../../../OSS/pytorch/c10/test/util/overflows_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/registry_test.cpp`](../../../../OSS/pytorch/c10/test/util/registry_test.cpp) | C/C++ source/header; notable declarations: Foo, Bar, AnotherBar |
| [`c10/test/util/safe_conv_test.cpp`](../../../../OSS/pytorch/c10/test/util/safe_conv_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/small_vector_test.cpp`](../../../../OSS/pytorch/c10/test/util/small_vector_test.cpp) | C/C++ source/header; notable declarations: Constructable, NonCopyable, SmallVectorTestBase, SmallVectorTest, output_iterator, DualSmallVectorsTest, notassignable, MovedFrom |
| [`c10/test/util/ssize_test.cpp`](../../../../OSS/pytorch/c10/test/util/ssize_test.cpp) | C/C++ source/header; notable declarations: Container |
| [`c10/test/util/string_util_test.cpp`](../../../../OSS/pytorch/c10/test/util/string_util_test.cpp) | C/C++ source/header; notable declarations: Foo, UnscopedEnum |
| [`c10/test/util/string_view_test.cpp`](../../../../OSS/pytorch/c10/test/util/string_view_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`c10/test/util/tempfile_test.cpp`](../../../../OSS/pytorch/c10/test/util/tempfile_test.cpp) | C/C++ source/header; notable declarations: stat, _stat |
| [`c10/test/util/typeid_test.cpp`](../../../../OSS/pytorch/c10/test/util/typeid_test.cpp) | C/C++ source/header; notable declarations: TypeMetaTestFoo, TypeMetaTestBar, ClassAllowAssignment, ClassNoAssignment |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 36 — CUDA Execution, Memory, and Streams](../../../originals/inference-engineering-curriculum/modules/36-cuda-execution-memory-and-streams.md)
- [Module 09 — Devices, Dtypes, Memory, and Streams](../../../originals/pytorch-systems-and-deployment-curriculum/modules/09-devices-dtypes-memory-and-streams.md)

### Combined weekly plans
- [Week 03: Numerical reasoning, pointers and ownership](../../../weeks/week-03.md)
- [Week 19: CUDA programming and memory movement](../../../weeks/week-19.md)
- [Week 24: Buffer 2 — consolidate quantization, kernels and serving](../../../weeks/week-24.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
