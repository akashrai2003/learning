# Extension / Kernel Util

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `extension/kernel_util` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/kernel_util/BUCK#L1`](../../../../OSS/executorch/extension/kernel_util/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/kernel_util/README.md#L1`](../../../../OSS/executorch/extension/kernel_util/README.md#L1) | This header requires C++17 or later. |
| [`extension/kernel_util/make_boxed_from_unboxed_functor.h#L52`](../../../../OSS/executorch/extension/kernel_util/make_boxed_from_unboxed_functor.h#L52) | C/C++/CUDA implementation or interface: KernelRuntimeContext, KernelRuntimeContext, is_nonconst_tensor, is_nonconst_tensor, count_nonconst_tensors, count_nonconst_tensors. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `KernelRuntimeContext` (L52), `KernelRuntimeContext` (L52), `is_nonconst_tensor` (L65), `is_nonconst_tensor` (L68), `count_nonconst_tensors` (L73), `count_nonconst_tensors` (L76), `count_nonconst_tensors` (L81), `count_nonconst_tensors` (L86). |
| [`extension/kernel_util/meta_programming.h#L25`](../../../../OSS/executorch/extension/kernel_util/meta_programming.h#L25) | C/C++/CUDA implementation or interface: is_function_type, is_function_type, CompileTimeFunctionPointer, is_compile_time_function_pointer, is_compile_time_function_pointer, strip_class. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `is_function_type` (L25), `is_function_type` (L27), `CompileTimeFunctionPointer` (L33), `is_compile_time_function_pointer` (L47), `is_compile_time_function_pointer` (L49), `strip_class` (L64), `strip_class` (L66), `strip_class` (L70). |
| [`extension/kernel_util/targets.bzl#L3`](../../../../OSS/executorch/extension/kernel_util/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/kernel_util/test/BUCK#L1`](../../../../OSS/executorch/extension/kernel_util/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/kernel_util/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/kernel_util/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/kernel_util/test/make_boxed_from_unboxed_functor_test.cpp#L87`](../../../../OSS/executorch/extension/kernel_util/test/make_boxed_from_unboxed_functor_test.cpp#L87) | Test/support file: MakeBoxedFromUnboxedFunctorTest, MakeBoxedFromUnboxedFunctorTest. Read the fixture, assertion and implementation contract together. **Symbols:** `MakeBoxedFromUnboxedFunctorTest` (L87), `MakeBoxedFromUnboxedFunctorTest` (L87). |
| [`extension/kernel_util/test/targets.bzl#L4`](../../../../OSS/executorch/extension/kernel_util/test/targets.bzl#L4) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L4). |
| [`extension/kernel_util/type_list.h#L32`](../../../../OSS/executorch/extension/kernel_util/type_list.h#L32) | C/C++/CUDA implementation or interface: false_t, typelist, size, size, is_instantiation_of, is_instantiation_of. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `false_t` (L32), `typelist` (L35), `size` (L40), `size` (L46), `is_instantiation_of` (L58), `is_instantiation_of` (L60), `element` (L66), `element` (L74). |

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

**Coverage ledger:** 10 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
