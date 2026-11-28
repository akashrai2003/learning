# Backends / Vulkan / Runtime / Api

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `backends/vulkan/runtime/api` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/runtime/api/Context.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/api/Context.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/api/Context.h#L28`](../../../../OSS/executorch/backends/vulkan/runtime/api/Context.h#L28) | C/C++/CUDA implementation or interface: ContextConfig, Context, Context. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ContextConfig` (L28), `Context` (L44), `Context` (L44). |
| [`backends/vulkan/runtime/api/ShaderRegistry.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/api/ShaderRegistry.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/api/ShaderRegistry.h#L27`](../../../../OSS/executorch/backends/vulkan/runtime/api/ShaderRegistry.h#L27) | C/C++/CUDA implementation or interface: DispatchKey, ShaderRegistry, ShaderRegistry, ShaderRegisterInit, ShaderRegisterInit. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `DispatchKey` (L27), `ShaderRegistry` (L34), `ShaderRegistry` (L34), `ShaderRegisterInit` (L73), `ShaderRegisterInit` (L73). |
| [`backends/vulkan/runtime/api/api.h#L1`](../../../../OSS/executorch/backends/vulkan/runtime/api/api.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/api/containers/ParamsBuffer.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/api/containers/ParamsBuffer.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/api/containers/ParamsBuffer.h#L20`](../../../../OSS/executorch/backends/vulkan/runtime/api/containers/ParamsBuffer.h#L20) | C/C++/CUDA implementation or interface: ParamsBuffer, ParamsBuffer. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ParamsBuffer` (L20), `ParamsBuffer` (L20). |
| [`backends/vulkan/runtime/api/containers/StagingBuffer.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/api/containers/StagingBuffer.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/api/containers/StagingBuffer.h#L34`](../../../../OSS/executorch/backends/vulkan/runtime/api/containers/StagingBuffer.h#L34) | C/C++/CUDA implementation or interface: StagingBuffer, StagingBuffer. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `StagingBuffer` (L34), `StagingBuffer` (L34). |
| [`backends/vulkan/runtime/api/containers/Tensor.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/api/containers/Tensor.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/api/containers/Tensor.h#L60`](../../../../OSS/executorch/backends/vulkan/runtime/api/containers/Tensor.h#L60) | C/C++/CUDA implementation or interface: PackedDimInfo, LastAccess, vTensorStorage, vTensorStorage, vTensor, vTensor. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PackedDimInfo` (L60), `LastAccess` (L112), `vTensorStorage` (L126), `vTensorStorage` (L126), `vTensor` (L203), `vTensor` (L203), `TextureLimits` (L204), `Attribute` (L274). |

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
