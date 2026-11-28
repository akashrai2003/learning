# Extension / Cuda

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 14

## Component responsibility

This study unit covers `extension/cuda` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/cuda/BUCK#L1`](../../../../OSS/executorch/extension/cuda/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/cuda/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/cuda/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/cuda/caller_stream.cpp#L1`](../../../../OSS/executorch/extension/cuda/caller_stream.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/cuda/caller_stream.h#L55`](../../../../OSS/executorch/extension/cuda/caller_stream.h#L55) | C/C++/CUDA implementation or interface: EXECUTORCH_EXTENSION_CUDA_API, EXECUTORCH_EXTENSION_CUDA_API. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EXECUTORCH_EXTENSION_CUDA_API` (L55), `EXECUTORCH_EXTENSION_CUDA_API` (L55). |
| [`extension/cuda/cuda_allocator.cpp#L34`](../../../../OSS/executorch/extension/cuda/cuda_allocator.cpp#L34) | C/C++/CUDA implementation or interface: PalInitializer, RoundedAllocations, MemPoolState. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PalInitializer` (L34), `RoundedAllocations` (L44), `MemPoolState` (L67). |
| [`extension/cuda/cuda_allocator.h#L28`](../../../../OSS/executorch/extension/cuda/cuda_allocator.h#L28) | C/C++/CUDA implementation or interface: EXECUTORCH_EXTENSION_CUDA_API, EXECUTORCH_EXTENSION_CUDA_API. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EXECUTORCH_EXTENSION_CUDA_API` (L28), `EXECUTORCH_EXTENSION_CUDA_API` (L28). |
| [`extension/cuda/current_stream.cpp#L1`](../../../../OSS/executorch/extension/cuda/current_stream.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/cuda/current_stream.h#L1`](../../../../OSS/executorch/extension/cuda/current_stream.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/cuda/device_guard.cpp#L1`](../../../../OSS/executorch/extension/cuda/device_guard.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/cuda/device_guard.h#L36`](../../../../OSS/executorch/extension/cuda/device_guard.h#L36) | C/C++/CUDA implementation or interface: EXECUTORCH_EXTENSION_CUDA_API, EXECUTORCH_EXTENSION_CUDA_API. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EXECUTORCH_EXTENSION_CUDA_API` (L36), `EXECUTORCH_EXTENSION_CUDA_API` (L36). |
| [`extension/cuda/export.h#L1`](../../../../OSS/executorch/extension/cuda/export.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/cuda/runtime_api.h#L50`](../../../../OSS/executorch/extension/cuda/runtime_api.h#L50) | C/C++/CUDA implementation or interface: cudaPointerAttributes. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `cudaPointerAttributes` (L50). |
| [`extension/cuda/targets.bzl#L5`](../../../../OSS/executorch/extension/cuda/targets.bzl#L5) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L5). |
| [`extension/cuda/test/cuda_allocator_exit.cpp#L1`](../../../../OSS/executorch/extension/cuda/test/cuda_allocator_exit.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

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

**Coverage ledger:** 14 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
