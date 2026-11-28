# Component 008: aten/src/ATen / test, vulkan, xpu

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 123 · **Common types:** `.cpp` 86, `.h` 22, `.cu` 12, `.txt` 2, `.mm` 1

## Responsibility and collaboration

ATen defines operator metadata, tensor/core behavior and backend-native execution. It depends on c10 for devices, dispatch keys, ownership and errors; torchgen/tools/autograd generate wrappers from source metadata; tests exercise cross-backend contracts.

**Exact scope:** `aten/src/ATen/test`, `aten/src/ATen/test/test_install`, `aten/src/ATen/vulkan`, `aten/src/ATen/xpu`, `aten/src/ATen/xpu/detail`, `aten/src/ATen/xpu/level_zero_stub`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**ATen operator and backend flow:** For an operator or backend change, follow the operator schema/declaration into torchgen metadata and generated wrappers, then through c10 dispatcher registration and DispatchKeySet selection to the selected ATen implementation. Keep shape/meta behavior and alias/mutation contracts aligned with the backend kernel; compare CPU and device paths when both exist, then read the closest operator/backend tests. This scope participates in that route at the layer named by its exact paths and file hints.

**Scope-specific walk:** This scope combines ATen C++ tests and Vulkan/XPU support. Use the test target and assertions to identify the behavior contract, then follow the matching device guard/runtime and native operator implementation; a backend test is not evidence for other device families.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [003](../components/003-aten-direct-files-tools.md), [005](../components/005-aten-src-aten-core-cpu.md), [009](../components/009-aten-src-aten-native-cpu-cudnn-hip-kleidiai-more.md), [033](../components/033-repository-root-torchgen.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 4](../README.md#phase-4). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`aten/src/ATen/xpu/MemPool.h` — class/struct TORCH_XPU_API](<../../../../OSS/pytorch/aten/src/ATen/xpu/MemPool.h#L12>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/xpu/MemPool.h#L12)
- [`aten/src/ATen/test/pow_test.cpp` — class/struct T](<../../../../OSS/pytorch/aten/src/ATen/test/pow_test.cpp#L83>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/aten/src/ATen/test/pow_test.cpp#L83)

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
| [`aten/src/ATen/test/CMakeLists.txt`](../../../../OSS/pytorch/aten/src/ATen/test/CMakeLists.txt) | Documentation: ROCm builds the hipified copy of every CUDA test (hip/hip_foo_test.{cpp,hip}); except the ones listed here.; ---[ Send the lists to the parent scope.; opening: if(MSVC) if(MSVC_VERSION LESS 1911)… |
| [`aten/src/ATen/test/Dict_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/Dict_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/ExclusivelyOwned_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/ExclusivelyOwned_test.cpp) | C/C++ source/header; notable declarations: ExclusivelyOwnedTest |
| [`aten/src/ATen/test/MaybeOwned_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/MaybeOwned_test.cpp) | C/C++ source/header; notable declarations: MyString, MaybeOwnedTest |
| [`aten/src/ATen/test/StorageUtils_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/StorageUtils_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/accelerator_event_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/accelerator_event_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/accelerator_graph_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/accelerator_graph_test.cpp) | C/C++ source/header; notable declarations: DummyGraphImpl |
| [`aten/src/ATen/test/allocator_clone_test.h`](../../../../OSS/pytorch/aten/src/ATen/test/allocator_clone_test.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/apply_utils_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/apply_utils_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/atest.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/atest.cpp) | C/C++ source/header; notable declarations: atest |
| [`aten/src/ATen/test/basic.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/basic.cpp) | C/C++ source/header; notable declarations: THFloatTensor |
| [`aten/src/ATen/test/broadcast_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/broadcast_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cpu_allocator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cpu_allocator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cpu_caching_allocator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cpu_caching_allocator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cpu_generator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cpu_generator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cpu_profiling_allocator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cpu_profiling_allocator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cpu_rng_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cpu_rng_test.cpp) | C/C++ source/header; notable declarations: TestCPUGenerator, RNGTest, aten |
| [`aten/src/ATen/test/cuda_allocatorTraceTracker_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_allocatorTraceTracker_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_allocator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_allocator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_apply_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_apply_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_atomic_ops_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_atomic_ops_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_caching_host_allocator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_caching_host_allocator_test.cpp) | C/C++ source/header; notable declarations: UserDataDeleter, IOBuf, TestStream, TestEvent, std, ThrowingRecordAllocator, MockAllocator, BlockingFreeAllocator |
| [`aten/src/ATen/test/cuda_complex_math_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_complex_math_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_complex_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_complex_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_cub_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_cub_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_cublas_handle_pool_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_cublas_handle_pool_test.cpp) | C/C++ source/header; notable declarations: FakeHandleCreation, DestroyResult, PerThreadStreamWarnings |
| [`aten/src/ATen/test/cuda_cudnn_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_cudnn_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_device_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_device_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_distributions_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_distributions_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_dlconvertor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_dlconvertor_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_event_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_event_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_exchange_device_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_exchange_device_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_generator_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_generator_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_half_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_half_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_integer_divider_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_integer_divider_test.cu) | CUDA source/header; notable declarations: TestCase, IntDividerTester |
| [`aten/src/ATen/test/cuda_optional_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_optional_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_packedtensoraccessor_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_packedtensoraccessor_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_reportMemoryUsage_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_reportMemoryUsage_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_scan_utils_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_scan_utils_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_stream_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_stream_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/cuda_vectorized_test.cu`](../../../../OSS/pytorch/aten/src/ATen/test/cuda_vectorized_test.cu) | CUDA source/header; follow included declarations and callers |
| [`aten/src/ATen/test/dlconvertor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/dlconvertor_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/extension_backend_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/extension_backend_test.cpp) | C/C++ source/header; notable declarations: aten |
| [`aten/src/ATen/test/functional_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/functional_test.cpp) | C/C++ source/header; notable declarations: RefOverloadCallable, CopyOnly |
| [`aten/src/ATen/test/half_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/half_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/index_kernel_utils_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/index_kernel_utils_test.cpp) | C/C++ source/header; notable declarations: IndexerTestCase |
| [`aten/src/ATen/test/ivalue_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/ivalue_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/lazy_tensor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/lazy_tensor_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/legacy_vmap_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/legacy_vmap_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/math_kernel_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/math_kernel_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/memory_format_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/memory_format_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/memory_overlapping_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/memory_overlapping_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/mobile_memory_cleanup.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/mobile_memory_cleanup.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/mps_test_allocator.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/mps_test_allocator.cpp) | C/C++ source/header; notable declarations: ReplayBufferCleaner |
| [`aten/src/ATen/test/mps_test_metal_library.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/mps_test_metal_library.cpp) | C/C++ source/header; notable declarations: Inputs |
| [`aten/src/ATen/test/mps_test_objc_interface.mm`](../../../../OSS/pytorch/aten/src/ATen/test/mps_test_objc_interface.mm) | Objective-C++/Metal source/header; follow included declarations and callers |
| [`aten/src/ATen/test/mps_test_print.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/mps_test_print.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/native_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/native_test.cpp) | C/C++ source/header; notable declarations: CaptureWarnings |
| [`aten/src/ATen/test/operator_name_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/operator_name_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/operators_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/operators_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/packedtensoraccessor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/packedtensoraccessor_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/pow_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/pow_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/quantized_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/quantized_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/reduce_ops_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/reduce_ops_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/reportMemoryUsage.h`](../../../../OSS/pytorch/aten/src/ATen/test/reportMemoryUsage.h) | C/C++ source/header; notable declarations: TestMemoryReportingInfo, Record |
| [`aten/src/ATen/test/reportMemoryUsage_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/reportMemoryUsage_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/rng_test.h`](../../../../OSS/pytorch/aten/src/ATen/test/rng_test.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/scalar_tensor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/scalar_tensor_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/scalar_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/scalar_test.cpp) | C/C++ source/header; notable declarations: Foo |
| [`aten/src/ATen/test/sorting_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/sorting_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/stride_properties_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/stride_properties_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/tensor_interop_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/tensor_interop_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/tensor_iterator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/tensor_iterator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/test_assert.h`](../../../../OSS/pytorch/aten/src/ATen/test/test_assert.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/test_install/CMakeLists.txt`](../../../../OSS/pytorch/aten/src/ATen/test/test_install/CMakeLists.txt) | Documentation; opening: cmake_minimum_required(VERSION 3.10) find_package(ATen REQUIRED) include_directories(${ATEN_INCLUDE_DIR}) |
| [`aten/src/ATen/test/test_install/main.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/test_install/main.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/test_parallel.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/test_parallel.cpp) | C/C++ source/header; notable declarations: NumThreadsGuard |
| [`aten/src/ATen/test/test_thread_pool_guard.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/test_thread_pool_guard.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/thread_init_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/thread_init_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/type_ptr_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/type_ptr_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/type_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/type_test.cpp) | C/C++ source/header; notable declarations: First, OneForward |
| [`aten/src/ATen/test/undefined_tensor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/undefined_tensor_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/vec_test_all_types.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/vec_test_all_types.cpp) | C/C++ source/header; notable declarations: Memory, Gather, Arithmetic, Comparison, Bitwise, MinMax, Nan, Interleave |
| [`aten/src/ATen/test/vec_test_all_types.h`](../../../../OSS/pytorch/aten/src/ATen/test/vec_test_all_types.h) | C/C++ source/header; notable declarations: BitStr, VecTypeHelper, DomainRange, CustomCheck, CheckWithinDomains, TestSeed, ValueGen, TestCaseBuilder |
| [`aten/src/ATen/test/verify_api_visibility.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/verify_api_visibility.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/vulkan_api_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/vulkan_api_test.cpp) | C/C++ source/header; notable declarations: VulkanAPITest, OpType, BaseOp, Addmm, Conv2d, Hardtanh_, Mean, OpsList |
| [`aten/src/ATen/test/vulkan_quantized_api_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/vulkan_quantized_api_test.cpp) | C/C++ source/header; notable declarations: VulkanAPITest, TestStruct |
| [`aten/src/ATen/test/weakref_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/weakref_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/wrapdim_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/wrapdim_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/xla_tensor_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xla_tensor_test.cpp) | C/C++ source/header; notable declarations: XLAAllocator |
| [`aten/src/ATen/test/xnnpack_availability_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xnnpack_availability_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/xnnpack_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xnnpack_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/xpu_caching_host_allocator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xpu_caching_host_allocator_test.cpp) | C/C++ source/header; notable declarations: UserDataDeleter, IOBuf |
| [`aten/src/ATen/test/xpu_device_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xpu_device_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/xpu_event_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xpu_event_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/xpu_generator_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xpu_generator_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/test/xpu_reportMemoryUsage_test.cpp`](../../../../OSS/pytorch/aten/src/ATen/test/xpu_reportMemoryUsage_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/vulkan/Context.cpp`](../../../../OSS/pytorch/aten/src/ATen/vulkan/Context.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/vulkan/Context.h`](../../../../OSS/pytorch/aten/src/ATen/vulkan/Context.h) | C/C++ source/header; notable declarations: VulkanImplInterface, VulkanImplRegistrar |
| [`aten/src/ATen/xpu/CachingHostAllocator.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/CachingHostAllocator.cpp) | C/C++ source/header; notable declarations: XPUCachingHostAllocatorImpl |
| [`aten/src/ATen/xpu/CachingHostAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/CachingHostAllocator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/EmptyTensor.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/EmptyTensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/EmptyTensor.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/EmptyTensor.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/MemPool.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/MemPool.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/MemPool.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/MemPool.h) | C/C++ source/header; notable declarations: TORCH_XPU_API |
| [`aten/src/ATen/xpu/PeerToPeerAccess.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/PeerToPeerAccess.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/PhiloxXpuState.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/PhiloxXpuState.h) | C/C++ source/header; notable declarations: PhiloxXpuState |
| [`aten/src/ATen/xpu/PinnedMemoryAllocator.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/PinnedMemoryAllocator.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUContext.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUContext.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUContext.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUContext.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUDevice.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUDevice.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUEvent.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUEvent.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUGeneratorImpl.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUGeneratorImpl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUGeneratorImpl.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUGeneratorImpl.h) | C/C++ source/header; notable declarations: XPUGraphImpl, XPUGeneratorCaptureState, XPUGeneratorState, TORCH_XPU_API |
| [`aten/src/ATen/xpu/XPUGraph.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUGraph.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUGraph.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUGraph.h) | C/C++ source/header; notable declarations: TORCH_XPU_API |
| [`aten/src/ATen/xpu/XPUGraphsUtils.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUGraphsUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/XPUUtils.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/XPUUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/detail/LazyLevelZero.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/detail/LazyLevelZero.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/detail/LazyLevelZero.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/detail/LazyLevelZero.h) | C/C++ source/header; notable declarations: LevelZero |
| [`aten/src/ATen/xpu/detail/XPUHooks.cpp`](../../../../OSS/pytorch/aten/src/ATen/xpu/detail/XPUHooks.cpp) | C/C++ source/header; follow included declarations and callers |
| [`aten/src/ATen/xpu/detail/XPUHooks.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/detail/XPUHooks.h) | C/C++ source/header; notable declarations: XPUHooks |
| [`aten/src/ATen/xpu/level_zero_stub/ATenLevelZero.h`](../../../../OSS/pytorch/aten/src/ATen/xpu/level_zero_stub/ATenLevelZero.h) | C/C++ source/header; follow included declarations and callers |

</details>
