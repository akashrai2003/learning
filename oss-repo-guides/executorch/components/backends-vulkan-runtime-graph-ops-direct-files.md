# Backends / Vulkan / Runtime / Graph / Ops Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 12

## Component responsibility

This study unit covers `backends/vulkan/runtime/graph/ops` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/runtime/graph/ops/BlitNode.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/BlitNode.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/ops/BlitNode.h#L23`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/BlitNode.h#L23) | C/C++/CUDA implementation or interface: BlitNode, BlitNode. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BlitNode` (L23), `BlitNode` (L23). |
| [`backends/vulkan/runtime/graph/ops/DispatchNode.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/DispatchNode.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/ops/DispatchNode.h#L22`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/DispatchNode.h#L22) | C/C++/CUDA implementation or interface: ComputeGraph, ComputeGraph, DispatchNode, DispatchNode. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ComputeGraph` (L22), `ComputeGraph` (L22), `DispatchNode` (L27), `DispatchNode` (L27). |
| [`backends/vulkan/runtime/graph/ops/DynamicDispatchNode.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/DynamicDispatchNode.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/ops/DynamicDispatchNode.h#L20`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/DynamicDispatchNode.h#L20) | C/C++/CUDA implementation or interface: ComputeGraph, ComputeGraph, DynamicDispatchNode, DynamicDispatchNode. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ComputeGraph` (L20), `ComputeGraph` (L20), `DynamicDispatchNode` (L25), `DynamicDispatchNode` (L25). |
| [`backends/vulkan/runtime/graph/ops/ExecuteNode.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/ExecuteNode.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/ops/ExecuteNode.h#L17`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/ExecuteNode.h#L17) | C/C++/CUDA implementation or interface: ComputeGraph, ComputeGraph, ArgGroup, ExecuteNode, ExecuteNode. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ComputeGraph` (L17), `ComputeGraph` (L17), `ArgGroup` (L23), `ExecuteNode` (L42), `ExecuteNode` (L42). |
| [`backends/vulkan/runtime/graph/ops/OperatorRegistry.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/OperatorRegistry.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/ops/OperatorRegistry.h#L40`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/OperatorRegistry.h#L40) | C/C++/CUDA implementation or interface: OperatorRegistry, OperatorRegistry, OperatorRegisterInit, OperatorRegisterInit. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `OperatorRegistry` (L40), `OperatorRegistry` (L40), `OperatorRegisterInit` (L64), `OperatorRegisterInit` (L64). |
| [`backends/vulkan/runtime/graph/ops/PrepackNode.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/PrepackNode.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/graph/ops/PrepackNode.h#L20`](../../../../OSS/executorch/backends/vulkan/runtime/graph/ops/PrepackNode.h#L20) | C/C++/CUDA implementation or interface: ComputeGraph, ComputeGraph, PrepackNode, PrepackNode. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ComputeGraph` (L20), `ComputeGraph` (L20), `PrepackNode` (L28), `PrepackNode` (L28). |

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

**Coverage ledger:** 12 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
