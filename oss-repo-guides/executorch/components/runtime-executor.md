# Runtime / Executor

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 43

## Component responsibility

This study unit covers `runtime/executor` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### A loaded method is a stateful interpreter over planned memory

[`Program::load`](../../../../OSS/executorch/runtime/executor/program.cpp#L73-L155) validates and loads the serialized program metadata and segment layout. [`Program::load_method`](../../../../OSS/executorch/runtime/executor/program.cpp#L385-L422) selects a named execution plan, then [`Method::load`](../../../../OSS/executorch/runtime/executor/method.cpp#L1013-L1075) parses value metadata, resolves kernels/delegates, and constructs state using the supplied `MemoryManager`.

The `ExecutionPlan` identifies inputs, outputs, values, chains/instructions, constant buffers, planned memory and delegates. `Method` keeps the state required to execute that plan. Inputs must be set before execution and conform to the serialized type/shape contract. Outputs and intermediate tensors commonly refer to memory owned by the runtime/memory planner; `Tensor` is a view, so its existence does not transfer allocation ownership to the caller.

At [`Method::execute`](../../../../OSS/executorch/runtime/executor/method.cpp#L1950-L2015), the interpreter verifies initialized state and required inputs, then advances through instruction chains. An operator instruction resolves a function by serialized name through the operator registry; a delegate instruction dispatches through a backend handle established during method initialization. Both must agree on EValue argument order, tensor metadata and storage. The runtime also guards malformed programs and propagates `Error` values rather than throwing across the target API.

Delegates have explicit lifetime. [`BackendDelegate::Init`](../../../../OSS/executorch/runtime/executor/method.cpp#L61-L156) validates the delegate ID, fetches processed data and compile specs, calls backend initialization, and stores the handle and data segment. Destruction calls backend cleanup while runtime resources still exist. Study init-failure cleanup and the `destroy` ordering next to the normal execution path.

#### A practical trace

1. Inspect one `.pte` execution plan with ETDump/Inspector and map method input/output slots to the Python model signature.
2. Follow one value from input through the method's value table to an operator or delegate instruction; record the planned buffer and lifetime.
3. Follow the returned `EValue`/Tensor to the C++ or Python `Module` caller and find who owns the underlying memory.
4. Compare missing operator, unavailable delegate, invalid input, allocation failure and successful return; state which `Error` reaches the application.

Pair the core implementation with runtime executor tests and a small C++ Module example. A Python runtime parity check exercises the binding path too; it does not replace tests of target allocator, selective-build or delegate behavior.

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`runtime/executor/BUCK#L1`](../../../../OSS/executorch/runtime/executor/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`runtime/executor/memory_manager.h#L32`](../../../../OSS/executorch/runtime/executor/memory_manager.h#L32) | C/C++/CUDA implementation or interface: MemoryManager, MemoryManager. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MemoryManager` (L32), `MemoryManager` (L32). |
| [`runtime/executor/merged_data_map.h#L20`](../../../../OSS/executorch/runtime/executor/merged_data_map.h#L20) | C/C++/CUDA implementation or interface: MergedDataMap, MergedDataMap. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MergedDataMap` (L20), `MergedDataMap` (L20). |
| [`runtime/executor/method.cpp#L61`](../../../../OSS/executorch/runtime/executor/method.cpp#L61) | C/C++/CUDA implementation or interface: BackendDelegate, BackendDelegate, Chain. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BackendDelegate` (L61), `BackendDelegate` (L61), `Chain` (L259). |
| [`runtime/executor/method.h#L32`](../../../../OSS/executorch/runtime/executor/method.h#L32) | C/C++/CUDA implementation or interface: Chain, ExecutionPlan, EValue, NamedData, Program, Program. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Chain` (L32), `ExecutionPlan` (L33), `EValue` (L34), `NamedData` (L43), `Program` (L47), `Program` (L47), `BackendDelegate` (L50), `BackendDelegate` (L50). |
| [`runtime/executor/method_meta.cpp#L1`](../../../../OSS/executorch/runtime/executor/method_meta.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/executor/method_meta.h#L20`](../../../../OSS/executorch/runtime/executor/method_meta.h#L20) | C/C++/CUDA implementation or interface: ExecutionPlan, TensorInfoTestFriend, TensorInfoTestFriend, TensorInfo, TensorInfo, MethodMeta. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ExecutionPlan` (L20), `TensorInfoTestFriend` (L27), `TensorInfoTestFriend` (L27), `TensorInfo` (L36), `TensorInfo` (L36), `MethodMeta` (L155), `MethodMeta` (L155). |
| [`runtime/executor/platform_memory_allocator.h#L30`](../../../../OSS/executorch/runtime/executor/platform_memory_allocator.h#L30) | C/C++/CUDA implementation or interface: PlatformMemoryAllocator, PlatformMemoryAllocator, AllocationNode. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PlatformMemoryAllocator` (L30), `PlatformMemoryAllocator` (L30), `AllocationNode` (L35). |
| [`runtime/executor/program.cpp#L1`](../../../../OSS/executorch/runtime/executor/program.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/executor/program.h#L30`](../../../../OSS/executorch/runtime/executor/program.h#L30) | C/C++/CUDA implementation or interface: Program, ProgramTestFriend, ProgramTestFriend, TensorParser, TensorParser, Program. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Program` (L30), `ProgramTestFriend` (L37), `ProgramTestFriend` (L37), `TensorParser` (L42), `TensorParser` (L42), `Program` (L48), `Program` (L48), `Verification` (L53). |
| [`runtime/executor/program_validation.cpp#L1`](../../../../OSS/executorch/runtime/executor/program_validation.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/executor/program_validation.h#L15`](../../../../OSS/executorch/runtime/executor/program_validation.h#L15) | C/C++/CUDA implementation or interface: ExecutionPlan, Program, Tensor, TensorList. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ExecutionPlan` (L15), `Program` (L16), `Tensor` (L17), `TensorList` (L18). |
| [`runtime/executor/pte_data_map.cpp#L1`](../../../../OSS/executorch/runtime/executor/pte_data_map.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/executor/pte_data_map.h#L17`](../../../../OSS/executorch/runtime/executor/pte_data_map.h#L17) | C/C++/CUDA implementation or interface: NamedData, DataSegment, Offset, Vector, Vector, Vector. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `NamedData` (L17), `DataSegment` (L18), `Offset` (L23), `Vector` (L31), `Vector` (L31), `Vector` (L40), `Vector` (L40), `PteDataMap` (L56). |
| [`runtime/executor/targets.bzl#L4`](../../../../OSS/executorch/runtime/executor/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `_program_preprocessor_flags` (L4), `_program_lto_flags` (L31), `define_common_targets` (L39). |
| [`runtime/executor/tensor_parser.h#L31`](../../../../OSS/executorch/runtime/executor/tensor_parser.h#L31) | C/C++/CUDA implementation or interface: NamedData. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `NamedData` (L31). |
| [`runtime/executor/tensor_parser_aten.cpp#L36`](../../../../OSS/executorch/runtime/executor/tensor_parser_aten.cpp#L36) | C/C++/CUDA implementation or interface: DeviceTypeMapping. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `DeviceTypeMapping` (L36). |
| [`runtime/executor/tensor_parser_exec_aten.cpp#L25`](../../../../OSS/executorch/runtime/executor/tensor_parser_exec_aten.cpp#L25) | C/C++/CUDA implementation or interface: TensorParser, TensorParser. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TensorParser` (L25), `TensorParser` (L25). |
| [`runtime/executor/tensor_parser_portable.cpp#L1`](../../../../OSS/executorch/runtime/executor/tensor_parser_portable.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`runtime/executor/test/BUCK#L1`](../../../../OSS/executorch/runtime/executor/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/executor/test/CMakeLists.txt#L1`](../../../../OSS/executorch/runtime/executor/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/executor/test/allocation_failure_stress_test.cpp#L35`](../../../../OSS/executorch/runtime/executor/test/allocation_failure_stress_test.cpp#L35) | Test/support file: AllocationFailureStressTest, AllocationFailureStressTest. Read the fixture, assertion and implementation contract together. **Symbols:** `AllocationFailureStressTest` (L35), `AllocationFailureStressTest` (L35). |
| [`runtime/executor/test/backend_data_separation_test.cpp#L34`](../../../../OSS/executorch/runtime/executor/test/backend_data_separation_test.cpp#L34) | Test/support file: BackendDataSeparationTest, BackendDataSeparationTest. Read the fixture, assertion and implementation contract together. **Symbols:** `BackendDataSeparationTest` (L34), `BackendDataSeparationTest` (L34). |
| [`runtime/executor/test/backend_integration_test.cpp#L52`](../../../../OSS/executorch/runtime/executor/test/backend_integration_test.cpp#L52) | Test/support file: StubBackend, StubBackend, DataLoaderSpy, DataLoaderSpy, Operation. Read the fixture, assertion and implementation contract together. **Symbols:** `StubBackend` (L52), `StubBackend` (L52), `DataLoaderSpy` (L168), `DataLoaderSpy` (L168), `Operation` (L171), `SpyContext` (L257), `BackendIntegrationTest` (L280), `BackendIntegrationTest` (L280). |
| [`runtime/executor/test/executor_test.cpp#L38`](../../../../OSS/executorch/runtime/executor/test/executor_test.cpp#L38) | Test/support file: ExecutorTest, ExecutorTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ExecutorTest` (L38), `ExecutorTest` (L38). |
| [`runtime/executor/test/kernel_integration_test.cpp#L49`](../../../../OSS/executorch/runtime/executor/test/kernel_integration_test.cpp#L49) | Test/support file: KernelControl, TempMemoryAllocator, TempMemoryAllocator, KernelIntegrationTest, KernelIntegrationTest. Read the fixture, assertion and implementation contract together. **Symbols:** `KernelControl` (L49), `TempMemoryAllocator` (L176), `TempMemoryAllocator` (L176), `KernelIntegrationTest` (L210), `KernelIntegrationTest` (L210), `KernelTempMemoryAllocatorIntegrationTest` (L279), `KernelTempMemoryAllocatorIntegrationTest` (L279). |
| [`runtime/executor/test/kernel_resolution_test.cpp#L46`](../../../../OSS/executorch/runtime/executor/test/kernel_resolution_test.cpp#L46) | Test/support file: KernelResolutionTest, KernelResolutionTest. Read the fixture, assertion and implementation contract together. **Symbols:** `KernelResolutionTest` (L46), `KernelResolutionTest` (L46). |
| [`runtime/executor/test/managed_memory_manager.h#L26`](../../../../OSS/executorch/runtime/executor/test/managed_memory_manager.h#L26) | Test/support file: ManagedMemoryManager, ManagedMemoryManager. Read the fixture, assertion and implementation contract together. **Symbols:** `ManagedMemoryManager` (L26), `ManagedMemoryManager` (L26). |
| [`runtime/executor/test/memory_manager_test.cpp#L1`](../../../../OSS/executorch/runtime/executor/test/memory_manager_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/executor/test/merged_data_map_test.cpp#L27`](../../../../OSS/executorch/runtime/executor/test/merged_data_map_test.cpp#L27) | Test/support file: MergedDataMapTest, MergedDataMapTest. Read the fixture, assertion and implementation contract together. **Symbols:** `MergedDataMapTest` (L27), `MergedDataMapTest` (L27). |
| [`runtime/executor/test/method_input_layout_test.cpp#L115`](../../../../OSS/executorch/runtime/executor/test/method_input_layout_test.cpp#L115) | Test/support file: MethodInputLayoutTest, MethodInputLayoutTest. Read the fixture, assertion and implementation contract together. **Symbols:** `MethodInputLayoutTest` (L115), `MethodInputLayoutTest` (L115). |
| [`runtime/executor/test/method_meta_factory_test.cpp#L1`](../../../../OSS/executorch/runtime/executor/test/method_meta_factory_test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/executor/test/method_meta_test.cpp#L38`](../../../../OSS/executorch/runtime/executor/test/method_meta_test.cpp#L38) | Test/support file: TensorInfoTestFriend, TensorInfoTestFriend, MethodMetaTest, MethodMetaTest. Read the fixture, assertion and implementation contract together. **Symbols:** `TensorInfoTestFriend` (L38), `TensorInfoTestFriend` (L38), `MethodMetaTest` (L60), `MethodMetaTest` (L60). |
| [`runtime/executor/test/method_test.cpp#L44`](../../../../OSS/executorch/runtime/executor/test/method_test.cpp#L44) | Test/support file: MethodTest, MethodTest. Read the fixture, assertion and implementation contract together. **Symbols:** `MethodTest` (L44), `MethodTest` (L44). |
| [`runtime/executor/test/program_test.cpp#L43`](../../../../OSS/executorch/runtime/executor/test/program_test.cpp#L43) | Test/support file: ProgramTest, ProgramTest, ProgramTestFriend, ProgramTestFriend, RemoveOnExit. Read the fixture, assertion and implementation contract together. **Symbols:** `ProgramTest` (L43), `ProgramTest` (L43), `ProgramTestFriend` (L96), `ProgramTestFriend` (L96), `RemoveOnExit` (L369). |
| [`runtime/executor/test/program_validation_test.cpp#L35`](../../../../OSS/executorch/runtime/executor/test/program_validation_test.cpp#L35) | Test/support file: AlignedBuffer, AlignedBuffer, EValueType, EValueConfig, ProgramValidationTest. Read the fixture, assertion and implementation contract together. **Symbols:** `AlignedBuffer` (L35), `AlignedBuffer` (L35), `EValueType` (L64), `EValueConfig` (L66), `ProgramValidationTest` (L212), `ProgramValidationTest` (L212). |
| [`runtime/executor/test/pte_data_map_test.cpp#L28`](../../../../OSS/executorch/runtime/executor/test/pte_data_map_test.cpp#L28) | Test/support file: PteDataMapTest, PteDataMapTest. Read the fixture, assertion and implementation contract together. **Symbols:** `PteDataMapTest` (L28), `PteDataMapTest` (L28). |
| [`runtime/executor/test/targets.bzl#L3`](../../../../OSS/executorch/runtime/executor/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`runtime/executor/test/tensor_parser_aten_test.cpp#L78`](../../../../OSS/executorch/runtime/executor/test/tensor_parser_aten_test.cpp#L78) | Test/support file: TensorParserAtenTest, TensorParserAtenTest. Read the fixture, assertion and implementation contract together. **Symbols:** `TensorParserAtenTest` (L78), `TensorParserAtenTest` (L78). |
| [`runtime/executor/test/tensor_parser_device_test.cpp#L58`](../../../../OSS/executorch/runtime/executor/test/tensor_parser_device_test.cpp#L58) | Test/support file: ProgramTestFriend, ProgramTestFriend, TensorParserDeviceTest, TensorParserDeviceTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ProgramTestFriend` (L58), `ProgramTestFriend` (L58), `TensorParserDeviceTest` (L73), `TensorParserDeviceTest` (L73). |
| [`runtime/executor/test/tensor_parser_test.cpp#L40`](../../../../OSS/executorch/runtime/executor/test/tensor_parser_test.cpp#L40) | Test/support file: TensorParserTest, TensorParserTest, ProgramTestFriend, ProgramTestFriend, FlatVectorInt32. Read the fixture, assertion and implementation contract together. **Symbols:** `TensorParserTest` (L40), `TensorParserTest` (L40), `ProgramTestFriend` (L66), `ProgramTestFriend` (L66), `FlatVectorInt32` (L299). |
| [`runtime/executor/test/test_backend_compiler_lib.cpp#L30`](../../../../OSS/executorch/runtime/executor/test/test_backend_compiler_lib.cpp#L30) | Test/support file: DemoOp, DemoOpList, BackendWithCompiler, BackendWithCompiler. Read the fixture, assertion and implementation contract together. **Symbols:** `DemoOp` (L30), `DemoOpList` (L37), `BackendWithCompiler` (L42), `BackendWithCompiler` (L42). |
| [`runtime/executor/test/test_backend_with_delegate_mapping.cpp#L31`](../../../../OSS/executorch/runtime/executor/test/test_backend_with_delegate_mapping.cpp#L31) | Test/support file: DemoOp, DemoOpList, BackendWithDelegateMapping, BackendWithDelegateMapping. Read the fixture, assertion and implementation contract together. **Symbols:** `DemoOp` (L31), `DemoOpList` (L36), `BackendWithDelegateMapping` (L41), `BackendWithDelegateMapping` (L41). |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 43 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 62 — PyTorch Ecosystem Capstone](../../../originals/pytorch-systems-and-deployment-curriculum/modules/62-pytorch-ecosystem-capstone.md)

### Combined weekly plans
- [Week 33: Runtime alternatives and deployment choices](../../../weeks/week-33.md)
- [Week 34: Integrate the flagship](../../../weeks/week-34.md)
- [Week 36: Buffer 3 — deployment and contribution repairs](../../../weeks/week-36.md)
- [Week 37: Regression suite and reproducible release](../../../weeks/week-37.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
