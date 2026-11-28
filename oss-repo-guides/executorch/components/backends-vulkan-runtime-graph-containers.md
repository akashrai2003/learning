# Backends / Vulkan / Runtime / Graph / Containers

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `backends/vulkan/runtime/graph/containers` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/runtime/graph/containers/Constant.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/Constant.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/containers/Constant.h#L23`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/Constant.h#L23) | C/C++/CUDA implementation or interface: TensorRef. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TensorRef` (L23). |
| [`backends/vulkan/runtime/graph/containers/PushConstantData.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/PushConstantData.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/containers/PushConstantData.h#L17`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/PushConstantData.h#L17) | C/C++/CUDA implementation or interface: ComputeGraph, ComputeGraph, PushConstantDataInfo, PushConstantDataInfo. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ComputeGraph` (L17), `ComputeGraph` (L17), `PushConstantDataInfo` (L25), `PushConstantDataInfo` (L25). |
| [`backends/vulkan/runtime/graph/containers/SharedObject.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/SharedObject.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/containers/SharedObject.h#L23`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/SharedObject.h#L23) | C/C++/CUDA implementation or interface: ComputeGraph, ComputeGraph, SharedObject. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ComputeGraph` (L23), `ComputeGraph` (L23), `SharedObject` (L25). |
| [`backends/vulkan/runtime/graph/containers/SymInt.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/SymInt.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/containers/SymInt.h#L31`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/SymInt.h#L31) | C/C++/CUDA implementation or interface: SymInt. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `SymInt` (L31). |
| [`backends/vulkan/runtime/graph/containers/Types.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/Types.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/containers/Types.h#L24`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/Types.h#L24) | C/C++/CUDA implementation or interface: TypeTag. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TypeTag` (L24). |
| [`backends/vulkan/runtime/graph/containers/Value.h#L29`](../../../../OSS/executorch/backends/vulkan/runtime/graph/containers/Value.h#L29) | C/C++/CUDA implementation or interface: IOValueRef, Value. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `IOValueRef` (L29), `Value` (L44). |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
