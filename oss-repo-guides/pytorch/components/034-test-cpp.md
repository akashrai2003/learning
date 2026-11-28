# Component 034: test / cpp

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 291 · **Common types:** `.cpp` 216, `.ptl` 19, `.txt` 12, `.h` 11, `.ff` 10, `.py` 8, `.cu` 5, `.md` 4

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `test/cpp`, `test/cpp/aoti_abi_check`, `test/cpp/aoti_abi_check/cuda`, `test/cpp/aoti_eager`, `test/cpp/aoti_inference`, `test/cpp/api`, `test/cpp/c10d`, `test/cpp/c10d/example`, `test/cpp/common`, `test/cpp/dist_autograd`, `test/cpp/jit`, `test/cpp/jit/upgrader_models`, `test/cpp/lazy`, `test/cpp/lite_interpreter_runtime`, `test/cpp/monitor`, `test/cpp/nativert`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**C++ test execution flow:** Start with the test target/build definition, then the fixture/helper and test body; follow the assertion back to the C++ API, ATen/c10 behavior or extension being specified. C++ test compilation is itself a contract for headers, linkage, registration and ABI. Distinguish compile-time checks from runtime assertions, and read the paired Python/device test when behavior crosses the language boundary.

**Scope-specific walk:** This group contains C++ tests, build targets and ABI/runtime checks. Follow CMake target → fixture/setup → test body → assertion, then open the C++ API or ATen/c10 implementation under test; extension-facing tests are in component 035 and Python integration cases in 036.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [035](../components/035-test-cpp-extensions.md), [036](../components/036-test-cpython-custom-backend-custom-operator-distributions.md), [005](../components/005-aten-src-aten-core-cpu.md), [024](../components/024-c10-direct-files-benchmark-core-cuda-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`test/cpp/api/any.cpp` — class/struct AnyModuleTest](<../../../../OSS/pytorch/test/cpp/api/any.cpp#L12>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/cpp/api/any.cpp#L12)
- [`test/cpp/jit/test_ir.cpp` — ASSERT_EQ()](<../../../../OSS/pytorch/test/cpp/jit/test_ir.cpp#L18>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/cpp/jit/test_ir.cpp#L18)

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
| [`test/cpp/__init__.py`](../../../../OSS/pytorch/test/cpp/__init__.py) | Python module |
| [`test/cpp/aoti_abi_check/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/CMakeLists.txt) | Documentation: Skip on windows; Build the cpp gtest binary containing the cpp-only tests.; The below are tests that require CPU_CAPABILITY setup; You may think test_vec.cpp needs to be in there, but it does not… |
| [`test/cpp/aoti_abi_check/README.md`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/README.md) | Documentation; opening: Tests in this directory are meant to guard certain ATen/c10 util functions and data structures are implemented in a head… |
| [`test/cpp/aoti_abi_check/cuda/test_cast.cu`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/cuda/test_cast.cu) | CUDA source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/cuda/test_kernel_utils.cu`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/cuda/test_kernel_utils.cu) | CUDA source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/cuda/test_rocm_packed_atomic.cu`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/cuda/test_rocm_packed_atomic.cu) | CUDA source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/main.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/main.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_accessor.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_accessor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_accumulatetype.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_accumulatetype.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_cast.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_cast.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_copysign.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_copysign.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_devicetype.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_devicetype.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_dispatch.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_dispatch.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_dispatch_v2.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_dispatch_v2.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_dtype.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_dtype.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_exception.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_exception.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_headeronlyarrayref.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_headeronlyarrayref.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_irange.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_irange.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_jiterator_macros.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_jiterator_macros.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_layout.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_layout.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_load.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_load.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_macros.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_macros.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_math.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_math.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_mathconstants.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_mathconstants.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_memoryformat.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_memoryformat.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_metaprogramming.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_metaprogramming.cpp) | C/C++ source/header; notable declarations: Functor, MovableOnly, CopyCounting, Mapper, A, B |
| [`test/cpp/aoti_abi_check/test_model_pool.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_model_pool.cpp) | C/C++ source/header; notable declarations: FakeModel, State, TestPool |
| [`test/cpp/aoti_abi_check/test_native_math.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_native_math.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_overflows.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_overflows.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_rand.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_rand.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_scalartype.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_scalartype.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_transposetype.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_transposetype.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_typelist.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_typelist.cpp) | C/C++ source/header; notable declarations: MyClass, Test |
| [`test/cpp/aoti_abi_check/test_typetraits.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_typetraits.cpp) | C/C++ source/header; notable declarations: NotEqualityComparable, EqualityComparable, NotHashable, Hashable, hash, MyClass, Functor, Single |
| [`test/cpp/aoti_abi_check/test_vec.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_vec.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_vec_half.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_vec_half.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_abi_check/test_zmath.cpp`](../../../../OSS/pytorch/test/cpp/aoti_abi_check/test_zmath.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_eager/kernel_meta_info_test.cpp`](../../../../OSS/pytorch/test/cpp/aoti_eager/kernel_meta_info_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_inference/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/aoti_inference/CMakeLists.txt) | Documentation: Build custom TorchScript op for AOTInductor; Link against LibTorch; Build the cpp gtest binary containing the cpp-only tests.; TODO temporary until we can delete the old gtest polyfills.; opening… |
| [`test/cpp/aoti_inference/aoti_custom_class.cpp`](../../../../OSS/pytorch/test/cpp/aoti_inference/aoti_custom_class.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_inference/aoti_custom_class.h`](../../../../OSS/pytorch/test/cpp/aoti_inference/aoti_custom_class.h) | C/C++ source/header; notable declarations: AOTIModelContainerRunner, MyAOTIClass |
| [`test/cpp/aoti_inference/compile_model.py`](../../../../OSS/pytorch/test/cpp/aoti_inference/compile_model.py) | Python module; top-level: TensorSerializer, SimpleModule, MyAOTIModule, make_script_module, compile_model, main |
| [`test/cpp/aoti_inference/generate_lowered_cpu.py`](../../../../OSS/pytorch/test/cpp/aoti_inference/generate_lowered_cpu.py) | Python module; top-level: Serializer, main |
| [`test/cpp/aoti_inference/standalone_compile.sh`](../../../../OSS/pytorch/test/cpp/aoti_inference/standalone_compile.sh) | .sh text/data; first record: if [ -z "$CXX" ]; then |
| [`test/cpp/aoti_inference/standalone_test.cpp`](../../../../OSS/pytorch/test/cpp/aoti_inference/standalone_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/aoti_inference/test.cpp`](../../../../OSS/pytorch/test/cpp/aoti_inference/test.cpp) | C/C++ source/header; notable declarations: ThreadPool, Task, RecordingObserver, Record, AotInductorTest |
| [`test/cpp/aoti_inference/test.py`](../../../../OSS/pytorch/test/cpp/aoti_inference/test.py) | Python module; top-level: Net, NetWithTensorConstants, data, large_data, cuda_alloc_data, data_with_tensor_constants, generate_basic_tests |
| [`test/cpp/api/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/api/CMakeLists.txt) | Documentation; opening: set(TORCH_API_TEST_DIR "${TORCH_ROOT}/test/cpp/api") set(TORCH_API_TEST_SOURCES ${TORCH_ROOT}/test/cpp/common/main.cpp $… |
| [`test/cpp/api/README.md`](../../../../OSS/pytorch/test/cpp/api/README.md) | Documentation: C++ Frontend Tests; CUDA Tests; Integration Tests; opening: In this folder live the tests for PyTorch's C++ Frontend. They use the [GoogleTest](https://github.com/google/googletest… |
| [`test/cpp/api/any.cpp`](../../../../OSS/pytorch/test/cpp/api/any.cpp) | C/C++ source/header; notable declarations: AnyModuleTest, M, M_test_wrong_number_of_arguments, M_default_arg_with_macro, M_default_arg_without_macro, N, MImpl, TestAnyValue |
| [`test/cpp/api/autograd.cpp`](../../../../OSS/pytorch/test/cpp/api/autograd.cpp) | C/C++ source/header; notable declarations: MyFunction, MyOp, Inplace, DoubleInplace, DoubleDuplicate, F1, F2, Reenter |
| [`test/cpp/api/dataloader.cpp`](../../../../OSS/pytorch/test/cpp/api/dataloader.cpp) | C/C++ source/header; notable declarations: DummyDataset, T, DummyChunkDataReader, InfiniteStreamDataset, S, Summer, D, TensorStringDataset |
| [`test/cpp/api/dispatch.cpp`](../../../../OSS/pytorch/test/cpp/api/dispatch.cpp) | C/C++ source/header; notable declarations: DispatchTest |
| [`test/cpp/api/enum.cpp`](../../../../OSS/pytorch/test/cpp/api/enum.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/expanding-array.cpp`](../../../../OSS/pytorch/test/cpp/api/expanding-array.cpp) | C/C++ source/header; notable declarations: ExpandingArrayTest |
| [`test/cpp/api/fft.cpp`](../../../../OSS/pytorch/test/cpp/api/fft.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/functional.cpp`](../../../../OSS/pytorch/test/cpp/api/functional.cpp) | C/C++ source/header; notable declarations: FunctionalTest |
| [`test/cpp/api/grad_mode.cpp`](../../../../OSS/pytorch/test/cpp/api/grad_mode.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/inference_mode.cpp`](../../../../OSS/pytorch/test/cpp/api/inference_mode.cpp) | C/C++ source/header; notable declarations: MyFunction |
| [`test/cpp/api/init.cpp`](../../../../OSS/pytorch/test/cpp/api/init.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/init_baseline.h`](../../../../OSS/pytorch/test/cpp/api/init_baseline.h) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/init_baseline.py`](../../../../OSS/pytorch/test/cpp/api/init_baseline.py) | Python module; top-level: HEADER, FOOTER, PARAMETERS, INITIALIZERS, emit, run, main; Script to generate baseline values from PyTorch initialization algorithms |
| [`test/cpp/api/integration.cpp`](../../../../OSS/pytorch/test/cpp/api/integration.cpp) | C/C++ source/header; notable declarations: CartPole, IntegrationTest |
| [`test/cpp/api/ivalue.cpp`](../../../../OSS/pytorch/test/cpp/api/ivalue.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/jit.cpp`](../../../../OSS/pytorch/test/cpp/api/jit.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/memory.cpp`](../../../../OSS/pytorch/test/cpp/api/memory.cpp) | C/C++ source/header; notable declarations: TestValue |
| [`test/cpp/api/meta_tensor.cpp`](../../../../OSS/pytorch/test/cpp/api/meta_tensor.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/misc.cpp`](../../../../OSS/pytorch/test/cpp/api/misc.cpp) | C/C++ source/header; notable declarations: AutogradTest |
| [`test/cpp/api/module.cpp`](../../../../OSS/pytorch/test/cpp/api/module.cpp) | C/C++ source/header; notable declarations: AGIUnit, AGIUnit2, ModuleTest, TestModule, TestModel, UnCloneable, Cloneable, TestDistinctParametersModule |
| [`test/cpp/api/moduledict.cpp`](../../../../OSS/pytorch/test/cpp/api/moduledict.cpp) | C/C++ source/header; notable declarations: ModuleDictTest, M |
| [`test/cpp/api/modulelist.cpp`](../../../../OSS/pytorch/test/cpp/api/modulelist.cpp) | C/C++ source/header; notable declarations: ModuleListTest, M, MImpl, A, B, C, D |
| [`test/cpp/api/modules.cpp`](../../../../OSS/pytorch/test/cpp/api/modules.cpp) | C/C++ source/header; notable declarations: TestModel, NestedModel, ModulesTest, InnerTestModule, TestModule |
| [`test/cpp/api/namespace.cpp`](../../../../OSS/pytorch/test/cpp/api/namespace.cpp) | C/C++ source/header; notable declarations: Node |
| [`test/cpp/api/nested.cpp`](../../../../OSS/pytorch/test/cpp/api/nested.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/nested_int.cpp`](../../../../OSS/pytorch/test/cpp/api/nested_int.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/nn_utils.cpp`](../../../../OSS/pytorch/test/cpp/api/nn_utils.cpp) | C/C++ source/header; notable declarations: NNUtilsTest, PackedSequenceTest |
| [`test/cpp/api/operations.cpp`](../../../../OSS/pytorch/test/cpp/api/operations.cpp) | C/C++ source/header; notable declarations: OperationTest |
| [`test/cpp/api/optim.cpp`](../../../../OSS/pytorch/test/cpp/api/optim.cpp) | C/C++ source/header; notable declarations: MyOptimizerOptions, MyOptimizer |
| [`test/cpp/api/optim_baseline.h`](../../../../OSS/pytorch/test/cpp/api/optim_baseline.h) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/optim_baseline.py`](../../../../OSS/pytorch/test/cpp/api/optim_baseline.py) | Python module; top-level: HEADER, FOOTER, PARAMETERS, OPTIMIZERS, weight_init, run, emit; Script to generate baseline values from PyTorch optimization algorithms |
| [`test/cpp/api/ordered_dict.cpp`](../../../../OSS/pytorch/test/cpp/api/ordered_dict.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/parallel.cpp`](../../../../OSS/pytorch/test/cpp/api/parallel.cpp) | C/C++ source/header; notable declarations: ParallelTest, M |
| [`test/cpp/api/parallel_benchmark.cpp`](../../../../OSS/pytorch/test/cpp/api/parallel_benchmark.cpp) | C/C++ source/header; notable declarations: Baton, Helper |
| [`test/cpp/api/parameterdict.cpp`](../../../../OSS/pytorch/test/cpp/api/parameterdict.cpp) | C/C++ source/header; notable declarations: ParameterDictTest |
| [`test/cpp/api/parameterlist.cpp`](../../../../OSS/pytorch/test/cpp/api/parameterlist.cpp) | C/C++ source/header; notable declarations: ParameterListTest |
| [`test/cpp/api/printing.cpp`](../../../../OSS/pytorch/test/cpp/api/printing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/rnn.cpp`](../../../../OSS/pytorch/test/cpp/api/rnn.cpp) | C/C++ source/header; notable declarations: RNNTest |
| [`test/cpp/api/sequential.cpp`](../../../../OSS/pytorch/test/cpp/api/sequential.cpp) | C/C++ source/header; notable declarations: SequentialTest, M, MImpl, MockModule, A, B, C, D |
| [`test/cpp/api/serialize.cpp`](../../../../OSS/pytorch/test/cpp/api/serialize.cpp) | C/C++ source/header; notable declarations: B, A, M, C |
| [`test/cpp/api/special.cpp`](../../../../OSS/pytorch/test/cpp/api/special.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/static.cpp`](../../../../OSS/pytorch/test/cpp/api/static.cpp) | C/C++ source/header; notable declarations: A, B, C, D, E |
| [`test/cpp/api/support.cpp`](../../../../OSS/pytorch/test/cpp/api/support.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/support.h`](../../../../OSS/pytorch/test/cpp/api/support.h) | C/C++ source/header; notable declarations: SimpleContainer, SeedingFixture, WarningCapture, AutoDefaultDtypeMode |
| [`test/cpp/api/tensor.cpp`](../../../../OSS/pytorch/test/cpp/api/tensor.cpp) | C/C++ source/header; notable declarations: CustomBackendMetadata |
| [`test/cpp/api/tensor_cuda.cpp`](../../../../OSS/pytorch/test/cpp/api/tensor_cuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/tensor_flatten.cpp`](../../../../OSS/pytorch/test/cpp/api/tensor_flatten.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/tensor_indexing.cpp`](../../../../OSS/pytorch/test/cpp/api/tensor_indexing.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/tensor_options.cpp`](../../../../OSS/pytorch/test/cpp/api/tensor_options.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/tensor_options_cuda.cpp`](../../../../OSS/pytorch/test/cpp/api/tensor_options_cuda.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/torch_include.cpp`](../../../../OSS/pytorch/test/cpp/api/torch_include.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/api/transformer.cpp`](../../../../OSS/pytorch/test/cpp/api/transformer.cpp) | C/C++ source/header; notable declarations: TransformerTest |
| [`test/cpp/c10d/BackoffTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/BackoffTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/c10d/CMakeLists.txt) | Documentation; opening: if(USE_CUDA) add_library(c10d_cuda_test CUDATest.cu) target_include_directories(c10d_cuda_test PRIVATE $&lt;BUILD_INTERF… |
| [`test/cpp/c10d/CUDATest.cu`](../../../../OSS/pytorch/test/cpp/c10d/CUDATest.cu) | CUDA source/header; follow included declarations and callers |
| [`test/cpp/c10d/CUDATest.hpp`](../../../../OSS/pytorch/test/cpp/c10d/CUDATest.hpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/FileStoreTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/FileStoreTest.cpp) | C/C++ source/header; notable declarations: FileStoreTest |
| [`test/cpp/c10d/HashStoreTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/HashStoreTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/NCCLDevCommManagerTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/NCCLDevCommManagerTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/NCCLSymmetricMemoryCftDeviceTest.cu`](../../../../OSS/pytorch/test/cpp/c10d/NCCLSymmetricMemoryCftDeviceTest.cu) | CUDA source/header; notable declarations: ThreadBarrier, RankFixture, NCCLSymmetricMemoryCftDeviceTest |
| [`test/cpp/c10d/NCCLSymmetricMemoryCftTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/NCCLSymmetricMemoryCftTest.cpp) | C/C++ source/header; notable declarations: RankFixture, NCCLSymmetricMemoryCftTest |
| [`test/cpp/c10d/ProcessGroupGlooAsyncTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/ProcessGroupGlooAsyncTest.cpp) | C/C++ source/header; notable declarations: AsyncTest, AsyncInputIsOutputTest, AsyncAllreduceTest, AsyncBroadcastTest |
| [`test/cpp/c10d/ProcessGroupGlooTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/ProcessGroupGlooTest.cpp) | C/C++ source/header; notable declarations: SignalTest, ProcessGroupGlooDelayed, CollectiveTest |
| [`test/cpp/c10d/ProcessGroupMPITest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/ProcessGroupMPITest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/ProcessGroupUCCTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/ProcessGroupUCCTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/StoreTestCommon.hpp`](../../../../OSS/pytorch/test/cpp/c10d/StoreTestCommon.hpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/TCPStoreTest.cpp`](../../../../OSS/pytorch/test/cpp/c10d/TCPStoreTest.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/c10d/TestUtils.hpp`](../../../../OSS/pytorch/test/cpp/c10d/TestUtils.hpp) | C/C++ source/header; notable declarations: Semaphore, TemporaryFile, Fork |
| [`test/cpp/c10d/example/allreduce.cpp`](../../../../OSS/pytorch/test/cpp/c10d/example/allreduce.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/common/main.cpp`](../../../../OSS/pytorch/test/cpp/common/main.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/common/support.h`](../../../../OSS/pytorch/test/cpp/common/support.h) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/dist_autograd/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/dist_autograd/CMakeLists.txt) | Documentation; opening: if(USE_DISTRIBUTED AND NOT WIN32) set(DIST_AUTOGRAD_TEST_DIR "${TORCH_ROOT}/test/cpp/dist_autograd") set(DIST_AUTOGRAD_T… |
| [`test/cpp/dist_autograd/test_dist_autograd.cpp`](../../../../OSS/pytorch/test/cpp/dist_autograd/test_dist_autograd.cpp) | C/C++ source/header; notable declarations: DistAutogradTest |
| [`test/cpp/jit/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/jit/CMakeLists.txt) | Documentation: Build separate libraries the define custom classes/operators used from our Python tests.; These are intended to be used with torch.ops.load_library() in our Python test suite.; Build the cpp gtes… |
| [`test/cpp/jit/README.md`](../../../../OSS/pytorch/test/cpp/jit/README.md) | Documentation: JIT C++ Tests; Adding a new test; Building and running the tests; ... Build PyTorch from source, e.g.; opening: In general a single test suite |
| [`test/cpp/jit/__init__.py`](../../../../OSS/pytorch/test/cpp/jit/__init__.py) | Python module |
| [`test/cpp/jit/script_module_v4.ptl`](../../../../OSS/pytorch/test/cpp/jit/script_module_v4.ptl) | Binary asset/fixture (.ptl, 2,573 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/script_module_v5.ptl`](../../../../OSS/pytorch/test/cpp/jit/script_module_v5.ptl) | Binary asset/fixture (.ptl, 2,308 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/script_module_v6.ptl`](../../../../OSS/pytorch/test/cpp/jit/script_module_v6.ptl) | Binary asset/fixture (.ptl, 3,728 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/source_range_test.cpp`](../../../../OSS/pytorch/test/cpp/jit/source_range_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_add_if_then_else.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_add_if_then_else.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_alias_analysis.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_alias_analysis.cpp) | C/C++ source/header; notable declarations: TopologicalMoveTest, BatchAndInstanceNormFixture |
| [`test/cpp/jit/test_argument_spec.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_argument_spec.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_autodiff.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_autodiff.cpp) | C/C++ source/header; notable declarations: ADTestSpec, AutodiffRemoveUnusedGradientsTest |
| [`test/cpp/jit/test_backend.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_backend.cpp) | C/C++ source/header; notable declarations: test_backendLoweredModule |
| [`test/cpp/jit/test_backend_compiler_lib.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_backend_compiler_lib.cpp) | C/C++ source/header; notable declarations: BackendWithCompiler |
| [`test/cpp/jit/test_backend_compiler_preprocess.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_backend_compiler_preprocess.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_backend_lib.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_backend_lib.cpp) | C/C++ source/header; notable declarations: TestBackend |
| [`test/cpp/jit/test_class_import.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_class_import.cpp) | C/C++ source/header; notable declarations: FooNestedTest, FooNestedTest2, FooTest, FooBar1234 |
| [`test/cpp/jit/test_class_parser.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_class_parser.cpp) | C/C++ source/header; notable declarations: FooTest |
| [`test/cpp/jit/test_class_type.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_class_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_cleanup_passes.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_cleanup_passes.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_code_template.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_code_template.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_concat_opt.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_concat_opt.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_constant_pooling.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_constant_pooling.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_create_autodiff_subgraphs.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_create_autodiff_subgraphs.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_cs_debug_info_serialization.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_cs_debug_info_serialization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_custom_class.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_custom_class.cpp) | C/C++ source/header; notable declarations: TorchBindTestClass |
| [`test/cpp/jit/test_custom_class_registrations.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_custom_class_registrations.cpp) | C/C++ source/header; notable declarations: DefaultArgs, Foo, _StaticMethod, FooGetterSetter, FooGetterSetterLambda, FooReadWrite, LambdaInit, NoInit |
| [`test/cpp/jit/test_custom_class_registrations.h`](../../../../OSS/pytorch/test/cpp/jit/test_custom_class_registrations.h) | C/C++ source/header; notable declarations: ScalarTypeClass, MyStackClass |
| [`test/cpp/jit/test_custom_operators.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_custom_operators.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_dce.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_dce.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_exception.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_exception.cpp) | C/C++ source/header; notable declarations: MyPythonExceptionValue, SimpleResolver, SimpleValueError |
| [`test/cpp/jit/test_file_format.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_file_format.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_flatbuffer.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_flatbuffer.cpp) | C/C++ source/header; notable declarations: TorchBindFlatbufferTestStruct, ClassNamespaceValue, TestModuleResolver, TestAllocator, DetachedBufferTestingFriend |
| [`test/cpp/jit/test_fuser.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_fuser.cpp) | C/C++ source/header; notable declarations: FuserTest |
| [`test/cpp/jit/test_graph_executor.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_graph_executor.cpp) | C/C++ source/header; notable declarations: DemoModule |
| [`test/cpp/jit/test_graph_iterator.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_graph_iterator.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_inliner.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_inliner.cpp) | C/C++ source/header; notable declarations: InlinerGuard |
| [`test/cpp/jit/test_interface.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_interface.cpp) | C/C++ source/header; notable declarations: OneForward |
| [`test/cpp/jit/test_interpreter.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_interpreter.cpp) | C/C++ source/header; notable declarations: TypeCheckTest, DemoModule |
| [`test/cpp/jit/test_interpreter_async.pt`](../../../../OSS/pytorch/test/cpp/jit/test_interpreter_async.pt) | Binary asset/fixture (.pt, 2,840 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/test_ir.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_ir.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_irparser.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_irparser.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_jit_logging_levels.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_jit_logging_levels.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_jit_type.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_jit_type.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_lexer.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_lexer.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_lite_interpreter.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_lite_interpreter.cpp) | C/C++ source/header; notable declarations: TorchBindLiteInterpreterTestStruct, ClassNamespaceValue, TestModuleResolver, LiteInterpreterDynamicTypeTestFixture |
| [`test/cpp/jit/test_lite_interpreter_direct.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_lite_interpreter_direct.cpp) | C/C++ source/header; notable declarations: TorchBindLiteInterpreterDirectTestStruct, ClassNamespaceValue, TestModuleResolver |
| [`test/cpp/jit/test_lite_trainer.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_lite_trainer.cpp) | C/C++ source/header; notable declarations: DummyDataset |
| [`test/cpp/jit/test_load_upgraders.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_load_upgraders.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_memory_dag.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_memory_dag.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_misc.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_misc.cpp) | C/C++ source/header; notable declarations: TestContext, TestThreadLocalDebugInfo, Composed, WithCPUFuser |
| [`test/cpp/jit/test_mobile_type_parser.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_mobile_type_parser.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_module_api.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_module_api.cpp) | C/C++ source/header; notable declarations: OneInterface |
| [`test/cpp/jit/test_op_replacement.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_op_replacement.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_peephole_optimize.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_peephole_optimize.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_qualified_name.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_qualified_name.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_save_load.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_save_load.cpp) | C/C++ source/header; notable declarations: TestItem |
| [`test/cpp/jit/test_schema_info.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_schema_info.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_schema_matching.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_schema_matching.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_script_profile.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_script_profile.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_shape_analysis.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_shape_analysis.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_stack_opt.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_stack_opt.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_subgraph_matcher.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_subgraph_matcher.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_subgraph_rewriter.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_subgraph_rewriter.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_subgraph_utils.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_subgraph_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_te.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_te.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_union.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_union.cpp) | C/C++ source/header; notable declarations: UnionTypeTest |
| [`test/cpp/jit/test_upgrader_utils.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_upgrader_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_utils.cpp`](../../../../OSS/pytorch/test/cpp/jit/test_utils.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/test_utils.h`](../../../../OSS/pytorch/test/cpp/jit/test_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/tests_setup.py`](../../../../OSS/pytorch/test/cpp/jit/tests_setup.py) | Python module; top-level: Setup, FileSetup, EvalModeForLoadedModule, SerializationInterop, TorchSaveError, TorchSaveJitStream_CUDA, tests |
| [`test/cpp/jit/torch_python_test.cpp`](../../../../OSS/pytorch/test/cpp/jit/torch_python_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_float_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_float_v2.ptl) | Binary asset/fixture (.ptl, 2,160 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_float_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_float_v2.ptl.ff) | Binary asset/fixture (.ff, 1,040 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl) | Binary asset/fixture (.ptl, 2,273 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl.ff) | Binary asset/fixture (.ff, 1,048 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl) | Binary asset/fixture (.ptl, 2,259 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl.ff) | Binary asset/fixture (.ff, 1,032 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_int_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_int_v2.ptl) | Binary asset/fixture (.ptl, 2,146 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_int_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_int_v2.ptl.ff) | Binary asset/fixture (.ff, 1,032 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl) | Binary asset/fixture (.ptl, 2,904 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl.ff) | Binary asset/fixture (.ff, 856 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl) | Binary asset/fixture (.ptl, 2,890 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl.ff) | Binary asset/fixture (.ff, 848 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl) | Binary asset/fixture (.ptl, 2,672 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl.ff) | Binary asset/fixture (.ff, 1,120 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl) | Binary asset/fixture (.ptl, 2,168 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl.ff) | Binary asset/fixture (.ff, 960 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_tensor_out_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_tensor_out_v2.ptl) | Binary asset/fixture (.ptl, 2,211 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_tensor_out_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_tensor_out_v2.ptl.ff) | Binary asset/fixture (.ff, 1,080 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_tensor_v2.ptl`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_tensor_v2.ptl) | Binary asset/fixture (.ptl, 2,463 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/jit/upgrader_models/test_versioned_div_tensor_v2.ptl.ff`](../../../../OSS/pytorch/test/cpp/jit/upgrader_models/test_versioned_div_tensor_v2.ptl.ff) | Binary asset/fixture (.ff, 1,504 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/lazy/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/lazy/CMakeLists.txt) | Documentation: Build the cpp gtest binary containing the cpp-only tests.; TODO temporary until we can delete the old gtest polyfills.; opening: set(LAZY_TEST_ROOT ${TORCH_ROOT}/test/cpp/lazy) |
| [`test/cpp/lazy/test_backend_device.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_backend_device.cpp) | C/C++ source/header; notable declarations: TestType |
| [`test/cpp/lazy/test_cache.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_cache.cpp) | C/C++ source/header; notable declarations: CacheNode, CacheNodeWithShape |
| [`test/cpp/lazy/test_ir.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_ir.cpp) | C/C++ source/header; notable declarations: TestLeafNode |
| [`test/cpp/lazy/test_ir_util.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_ir_util.cpp) | C/C++ source/header; notable declarations: IrUtilNode |
| [`test/cpp/lazy/test_lazy_graph_executor.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_lazy_graph_executor.cpp) | C/C++ source/header; notable declarations: LazyGraphExecutorTest |
| [`test/cpp/lazy/test_lazy_ops.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_lazy_ops.cpp) | C/C++ source/header; notable declarations: LazyTsTest, LazyOpsTestBase, LazyOpsTest |
| [`test/cpp/lazy/test_lazy_ops_util.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_lazy_ops_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lazy/test_lazy_ops_util.h`](../../../../OSS/pytorch/test/cpp/lazy/test_lazy_ops_util.h) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lazy/test_misc.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_misc.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lazy/test_permutation_util.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_permutation_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lazy/test_shape.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_shape.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lazy/test_tensor_impl.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_tensor_impl.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lazy/test_trie_cache.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_trie_cache.cpp) | C/C++ source/header; notable declarations: TrieCacheNode |
| [`test/cpp/lazy/test_util.cpp`](../../../../OSS/pytorch/test/cpp/lazy/test_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lite_interpreter_runtime/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/CMakeLists.txt) | Documentation; opening: set( LITE_INTERPRETER_RUNTIME_TEST_DIR "${TORCH_ROOT}/test/cpp/lite_interpreter_runtime") set(LITE_INTERPRETER_RUNTIME_T… |
| [`test/cpp/lite_interpreter_runtime/delegate_test.ptl`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/delegate_test.ptl) | Binary asset/fixture (.ptl, 5,962 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/lite_interpreter_runtime/delegated_submodule_with_debug_info.ptl`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/delegated_submodule_with_debug_info.ptl) | Binary asset/fixture (.ptl, 10,193 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/lite_interpreter_runtime/light_model.ptl`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/light_model.ptl) | Binary asset/fixture (.ptl, 1,700 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/lite_interpreter_runtime/main.cpp`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/main.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lite_interpreter_runtime/resources.h`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/resources.h) | C/C++ source/header; notable declarations: Path |
| [`test/cpp/lite_interpreter_runtime/sequence.ptl`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/sequence.ptl) | Binary asset/fixture (.ptl, 2,002 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/lite_interpreter_runtime/test_backend_for_profiling.ptl`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/test_backend_for_profiling.ptl) | Binary asset/fixture (.ptl, 10,354 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/lite_interpreter_runtime/test_lite_interpreter_runtime.cpp`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/test_lite_interpreter_runtime.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/lite_interpreter_runtime/test_mobile_profiler.cpp`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/test_mobile_profiler.cpp) | C/C++ source/header; notable declarations: CapturingWarningHandler |
| [`test/cpp/lite_interpreter_runtime/to_be_profiled_module.ptl`](../../../../OSS/pytorch/test/cpp/lite_interpreter_runtime/to_be_profiled_module.ptl) | Binary asset/fixture (.ptl, 7,015 bytes); locate its consumer in adjacent tests, models, or tooling. |
| [`test/cpp/monitor/test_counters.cpp`](../../../../OSS/pytorch/test/cpp/monitor/test_counters.cpp) | C/C++ source/header; notable declarations: TestStat, AggregatingEventHandler, HandlerGuard |
| [`test/cpp/monitor/test_events.cpp`](../../../../OSS/pytorch/test/cpp/monitor/test_events.cpp) | C/C++ source/header; notable declarations: AggregatingEventHandler |
| [`test/cpp/nativert/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/nativert/CMakeLists.txt) | Documentation: Build the cpp gtest binary containing the cpp-only tests.; TODO temporary until we can delete the old gtest polyfills.; opening: set(NATIVERT_TEST_ROOT ${TORCH_ROOT}/test/cpp/nativert) |
| [`test/cpp/nativert/static_kernel_test_utils.h`](../../../../OSS/pytorch/test/cpp/nativert/static_kernel_test_utils.h) | C/C++ source/header; notable declarations: SimpleTestModelRunner |
| [`test/cpp/nativert/test_alias_analyzer.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_alias_analyzer.cpp) | C/C++ source/header; notable declarations: AliasAnalyzerTests |
| [`test/cpp/nativert/test_aoti_model_container_registration.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_aoti_model_container_registration.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_c10_kernel.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_c10_kernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_execution_frame.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_execution_frame.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_execution_planner.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_execution_planner.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_file_util.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_file_util.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_function_schema.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_function_schema.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_graph.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_graph.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_graph_signature.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_graph_signature.cpp) | C/C++ source/header; notable declarations: GraphSignatureTest |
| [`test/cpp/nativert/test_itree.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_itree.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_layout_planner.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_layout_planner.cpp) | C/C++ source/header; notable declarations: LayoutPlannerCtorTests |
| [`test/cpp/nativert/test_layout_planner_algorithm.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_layout_planner_algorithm.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_mpmc_queue.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_mpmc_queue.cpp) | C/C++ source/header; notable declarations: MoveOnly |
| [`test/cpp/nativert/test_op_kernel.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_op_kernel.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_pass_manager.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_pass_manager.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_placement.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_placement.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_serialization.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_serialization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_static_dispatch_kernel_registration.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_static_dispatch_kernel_registration.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_static_kernel_ops.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_static_kernel_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_tensor_meta.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_tensor_meta.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_triton_kernel_manager_registration.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_triton_kernel_manager_registration.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/nativert/test_weights.cpp`](../../../../OSS/pytorch/test/cpp/nativert/test_weights.cpp) | C/C++ source/header; notable declarations: WeightsTest, ContainsTensorDict |
| [`test/cpp/profiler/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/profiler/CMakeLists.txt) | Documentation; opening: if(USE_KINETO) set(PROFILER_TEST_ROOT ${TORCH_ROOT}/test/cpp/profiler) |
| [`test/cpp/profiler/comms_id.cpp`](../../../../OSS/pytorch/test/cpp/profiler/comms_id.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/profiler/containers.cpp`](../../../../OSS/pytorch/test/cpp/profiler/containers.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/profiler/perf_events.cpp`](../../../../OSS/pytorch/test/cpp/profiler/perf_events.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/profiler/profiler_global_callback_stale_session_test.cpp`](../../../../OSS/pytorch/test/cpp/profiler/profiler_global_callback_stale_session_test.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/profiler/record_function.cpp`](../../../../OSS/pytorch/test/cpp/profiler/record_function.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/profiler/test_global_state_manager.cpp`](../../../../OSS/pytorch/test/cpp/profiler/test_global_state_manager.cpp) | C/C++ source/header; notable declarations: Tracked |
| [`test/cpp/profiler/test_mtia_activity_filter.cpp`](../../../../OSS/pytorch/test/cpp/profiler/test_mtia_activity_filter.cpp) | C/C++ source/header; notable declarations: CapturingProfiler |
| [`test/cpp/profiler/test_privateuse1_profiler.cpp`](../../../../OSS/pytorch/test/cpp/profiler/test_privateuse1_profiler.cpp) | C/C++ source/header; notable declarations: MockProfilerSession, MockPrivateUse1Profiler |
| [`test/cpp/profiler/test_profiler_collection.cpp`](../../../../OSS/pytorch/test/cpp/profiler/test_profiler_collection.cpp) | C/C++ source/header; notable declarations: DuplicateFlowMockSession, DuplicateFlowMockProfiler, NoopPrivateUse1Profiler, Session, CapturingWarningHandler, LatePythonEventTracer, PythonEventTraceEndTest |
| [`test/cpp/profiler/test_xpu_activity_filter.cpp`](../../../../OSS/pytorch/test/cpp/profiler/test_xpu_activity_filter.cpp) | C/C++ source/header; notable declarations: CapturingProfiler |
| [`test/cpp/rpc/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/rpc/CMakeLists.txt) | Documentation; opening: set(TORCH_RPC_TEST_DIR "${TORCH_ROOT}/test/cpp/rpc") set(TORCH_RPC_TEST_SOURCES ${TORCH_ROOT}/test/cpp/common/main.cpp $… |
| [`test/cpp/rpc/e2e_test_base.cpp`](../../../../OSS/pytorch/test/cpp/rpc/e2e_test_base.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/rpc/e2e_test_base.h`](../../../../OSS/pytorch/test/cpp/rpc/e2e_test_base.h) | C/C++ source/header; notable declarations: TestE2EBase, AutogradContextGuard |
| [`test/cpp/rpc/test_e2e_tensorpipe.cpp`](../../../../OSS/pytorch/test/cpp/rpc/test_e2e_tensorpipe.cpp) | C/C++ source/header; notable declarations: TestE2ETensorPipe |
| [`test/cpp/rpc/test_tensorpipe_serialization.cpp`](../../../../OSS/pytorch/test/cpp/rpc/test_tensorpipe_serialization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/rpc/test_wire_serialization.cpp`](../../../../OSS/pytorch/test/cpp/rpc/test_wire_serialization.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/shim/CMakeLists.txt`](../../../../OSS/pytorch/test/cpp/shim/CMakeLists.txt) | Documentation: Skip on windows; Build the cpp gtest binary containing the cpp-only tests.; CUDA graph capture isn't supported on ROCm yet.; TODO temporary until we can delete the old gtest polyfills.; opening: … |
| [`test/cpp/shim/README.md`](../../../../OSS/pytorch/test/cpp/shim/README.md) | Documentation: Shim Tests; opening: All shim functions expected to be used by a custom extension library should be tested end to end in `test/cpp_extensions… |
| [`test/cpp/shim/main.cpp`](../../../../OSS/pytorch/test/cpp/shim/main.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/shim/run_test.sh`](../../../../OSS/pytorch/test/cpp/shim/run_test.sh) | .sh text/data; first record: VALGRIND=${VALGRIND:=ON} |
| [`test/cpp/shim/test_cuda_graph.cpp`](../../../../OSS/pytorch/test/cpp/shim/test_cuda_graph.cpp) | C/C++ source/header; notable declarations: AOTICudaGraphTest, AOTICudaGraphRAIITest |
| [`test/cpp/shim/test_cudagraph_manager.cpp`](../../../../OSS/pytorch/test/cpp/shim/test_cudagraph_manager.cpp) | C/C++ source/header; notable declarations: Region, Outputs, CountForeachCopies, CollectWarnings, CudaGraphManagerTest |
| [`test/cpp/shim/test_foreach_copy.cpp`](../../../../OSS/pytorch/test/cpp/shim/test_foreach_copy.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/shim/test_pyobject_conversion.cpp`](../../../../OSS/pytorch/test/cpp/shim/test_pyobject_conversion.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/cpp/shim/test_stable_ivalue.cpp`](../../../../OSS/pytorch/test/cpp/shim/test_stable_ivalue.cpp) | C/C++ source/header; follow included declarations and callers |

</details>
