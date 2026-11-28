# Runtime / Kernel

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 18

## Component responsibility

This study unit covers `runtime/kernel` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### Operator dispatch is a build-time and runtime contract

The executor serializes operator names and arguments; the kernel layer turns those names into callable functions. [`OperatorRegistry`](../../../../OSS/executorch/runtime/kernel/operator_registry.h#L119-L213) represents the lookup key and kernel entry, while [`operator_registry.cpp`](../../../../OSS/executorch/runtime/kernel/operator_registry.cpp#L1-L120) implements registration/lookup. `KernelRuntimeContext` carries per-call error and temporary-resource state into a kernel ([header](../../../../OSS/executorch/runtime/kernel/kernel_runtime_context.h#L26-L112)). Portable operator sources live in [`kernels/portable/cpu`](../../../../OSS/executorch/kernels/portable/cpu/); code generation and selective-build rules determine which registrations land in a particular binary.

Trace one emitted operator from `_emitter.py` through the serialized operator name, generated registry, BUCK/CMake target, kernel implementation and kernel test. This is how to diagnose “operator not found”: the source can exist while the selected runtime omitted its generated registration or implementation. Then contrast a portable registration with a delegate instruction: the former resolves to a function pointer; the latter resolves through the backend interface.

**Exercise:** follow `aten.add.Tensor` from schema/operator naming to `op_add.cpp`, registry generation and a C++ test. Write down the ABI arguments, supported dtypes/shapes, error return path and build target. See the [runtime interpreter](runtime-executor.md) and [portable kernel study](kernels-portable-cpu-direct-files.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`runtime/kernel/BUCK#L1`](../../../../OSS/executorch/runtime/kernel/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`runtime/kernel/kernel_includes.h#L35`](../../../../OSS/executorch/runtime/kernel/kernel_includes.h#L35) | C/C++/CUDA implementation or interface: OperatorName. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `OperatorName` (L35). |
| [`runtime/kernel/kernel_runtime_context.h#L26`](../../../../OSS/executorch/runtime/kernel/kernel_runtime_context.h#L26) | C/C++/CUDA implementation or interface: KernelRuntimeContext, KernelRuntimeContext. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `KernelRuntimeContext` (L26), `KernelRuntimeContext` (L26). |
| [`runtime/kernel/operator_registry.cpp#L51`](../../../../OSS/executorch/runtime/kernel/operator_registry.cpp#L51) | C/C++/CUDA implementation or interface: alignas. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `alignas` (L51). |
| [`runtime/kernel/operator_registry.h#L45`](../../../../OSS/executorch/runtime/kernel/operator_registry.h#L45) | C/C++/CUDA implementation or interface: KernelRuntimeContext, KernelRuntimeContext, TensorMeta, KernelKey, Kernel. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `KernelRuntimeContext` (L45), `KernelRuntimeContext` (L45), `TensorMeta` (L52), `KernelKey` (L119), `Kernel` (L179). |
| [`runtime/kernel/targets.bzl#L3`](../../../../OSS/executorch/runtime/kernel/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `_operator_registry_preprocessor_flags` (L3), `define_common_targets` (L20). |
| [`runtime/kernel/test/BUCK#L1`](../../../../OSS/executorch/runtime/kernel/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/kernel/test/CMakeLists.txt#L1`](../../../../OSS/executorch/runtime/kernel/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/kernel/test/functions.yaml#L1`](../../../../OSS/executorch/runtime/kernel/test/functions.yaml#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/kernel/test/kernel_double_registration_test.cpp#L25`](../../../../OSS/executorch/runtime/kernel/test/kernel_double_registration_test.cpp#L25) | Test/support file: KernelDoubleRegistrationTest, KernelDoubleRegistrationTest. Read the fixture, assertion and implementation contract together. **Symbols:** `KernelDoubleRegistrationTest` (L25), `KernelDoubleRegistrationTest` (L25). |
| [`runtime/kernel/test/kernel_runtime_context_test.cpp#L21`](../../../../OSS/executorch/runtime/kernel/test/kernel_runtime_context_test.cpp#L21) | Test/support file: KernelRuntimeContextTest, KernelRuntimeContextTest, TestMemoryAllocator, TestMemoryAllocator. Read the fixture, assertion and implementation contract together. **Symbols:** `KernelRuntimeContextTest` (L21), `KernelRuntimeContextTest` (L21), `TestMemoryAllocator` (L28), `TestMemoryAllocator` (L28). |
| [`runtime/kernel/test/operator_registry_max_kernel_num_test.cpp#L27`](../../../../OSS/executorch/runtime/kernel/test/operator_registry_max_kernel_num_test.cpp#L27) | Test/support file: OperatorRegistryMaxKernelNumTest, OperatorRegistryMaxKernelNumTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OperatorRegistryMaxKernelNumTest` (L27), `OperatorRegistryMaxKernelNumTest` (L27). |
| [`runtime/kernel/test/operator_registry_test.cpp#L178`](../../../../OSS/executorch/runtime/kernel/test/operator_registry_test.cpp#L178) | Test/support file: OperatorRegistryTest, OperatorRegistryTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OperatorRegistryTest` (L178), `OperatorRegistryTest` (L178). |
| [`runtime/kernel/test/targets.bzl#L4`](../../../../OSS/executorch/runtime/kernel/test/targets.bzl#L4) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L4). |
| [`runtime/kernel/test/test_generated_lib_and_aten.cpp#L23`](../../../../OSS/executorch/runtime/kernel/test/test_generated_lib_and_aten.cpp#L23) | Test/support file: GeneratedLibAndAtenTest, GeneratedLibAndAtenTest. Read the fixture, assertion and implementation contract together. **Symbols:** `GeneratedLibAndAtenTest` (L23), `GeneratedLibAndAtenTest` (L23). |
| [`runtime/kernel/test/test_kernel_manual_registration.cpp#L20`](../../../../OSS/executorch/runtime/kernel/test/test_kernel_manual_registration.cpp#L20) | Test/support file: KernelManualRegistrationTest, KernelManualRegistrationTest. Read the fixture, assertion and implementation contract together. **Symbols:** `KernelManualRegistrationTest` (L20), `KernelManualRegistrationTest` (L20). |
| [`runtime/kernel/test/test_util.h#L1`](../../../../OSS/executorch/runtime/kernel/test/test_util.h#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`runtime/kernel/thread_parallel_interface.h#L1`](../../../../OSS/executorch/runtime/kernel/thread_parallel_interface.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |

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

**Coverage ledger:** 18 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
