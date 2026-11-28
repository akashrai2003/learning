# Extension / Tensor

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 16

## Component responsibility

This study unit covers `extension/tensor` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/tensor/BUCK#L1`](../../../../OSS/executorch/extension/tensor/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/tensor/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/tensor/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/tensor/targets.bzl#L3`](../../../../OSS/executorch/extension/tensor/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/tensor/tensor.h#L1`](../../../../OSS/executorch/extension/tensor/tensor.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/tensor/tensor_accessor.h#L23`](../../../../OSS/executorch/extension/tensor/tensor_accessor.h#L23) | C/C++/CUDA implementation or interface: TensorAccessorBase, TensorAccessorBase, TensorAccessor, TensorAccessor, TensorAccessor, TensorAccessor. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TensorAccessorBase` (L23), `TensorAccessorBase` (L23), `TensorAccessor` (L68), `TensorAccessor` (L68), `TensorAccessor` (L123), `TensorAccessor` (L123). |
| [`extension/tensor/tensor_ptr.cpp#L35`](../../../../OSS/executorch/extension/tensor/tensor_ptr.cpp#L35) | C/C++/CUDA implementation or interface: Storage. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Storage` (L35). |
| [`extension/tensor/tensor_ptr.h#L1`](../../../../OSS/executorch/extension/tensor/tensor_ptr.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/tensor/tensor_ptr_maker.cpp#L1`](../../../../OSS/executorch/extension/tensor/tensor_ptr_maker.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/tensor/tensor_ptr_maker.h#L26`](../../../../OSS/executorch/extension/tensor/tensor_ptr_maker.h#L26) | C/C++/CUDA implementation or interface: TensorPtrMaker, TensorPtrMaker. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TensorPtrMaker` (L26), `TensorPtrMaker` (L26). |
| [`extension/tensor/test/BUCK#L1`](../../../../OSS/executorch/extension/tensor/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/tensor/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/tensor/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/tensor/test/targets.bzl#L3`](../../../../OSS/executorch/extension/tensor/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`extension/tensor/test/tensor_accessor_test.cpp#L21`](../../../../OSS/executorch/extension/tensor/test/tensor_accessor_test.cpp#L21) | Test/support file: TensorAccessorTest, TensorAccessorTest. Read the fixture, assertion and implementation contract together. **Symbols:** `TensorAccessorTest` (L21), `TensorAccessorTest` (L21). |
| [`extension/tensor/test/tensor_ptr_device_test.cpp#L36`](../../../../OSS/executorch/extension/tensor/test/tensor_ptr_device_test.cpp#L36) | Test/support file: RegisterMockAllocator, TensorPtrDeviceTest, TensorPtrDeviceTest. Read the fixture, assertion and implementation contract together. **Symbols:** `RegisterMockAllocator` (L36), `TensorPtrDeviceTest` (L43), `TensorPtrDeviceTest` (L43). |
| [`extension/tensor/test/tensor_ptr_maker_test.cpp#L19`](../../../../OSS/executorch/extension/tensor/test/tensor_ptr_maker_test.cpp#L19) | Test/support file: TensorPtrMakerTest, TensorPtrMakerTest. Read the fixture, assertion and implementation contract together. **Symbols:** `TensorPtrMakerTest` (L19), `TensorPtrMakerTest` (L19). |
| [`extension/tensor/test/tensor_ptr_test.cpp#L19`](../../../../OSS/executorch/extension/tensor/test/tensor_ptr_test.cpp#L19) | Test/support file: TensorPtrTest, TensorPtrTest. Read the fixture, assertion and implementation contract together. **Symbols:** `TensorPtrTest` (L19), `TensorPtrTest` (L19). |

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

**Coverage ledger:** 16 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
