# Backends / Webgpu / Runtime Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 17

## Component responsibility

This study unit covers `backends/webgpu/runtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/webgpu/runtime/WebGPUBackend.cpp#L1`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUBackend.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/webgpu/runtime/WebGPUBackend.h#L22`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUBackend.h#L22) | C/C++/CUDA implementation or interface: WebGPUBackend, WebGPUBackend. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `WebGPUBackend` (L22), `WebGPUBackend` (L22). |
| [`backends/webgpu/runtime/WebGPUCompat.h#L1`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUCompat.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/webgpu/runtime/WebGPUDelegateHeader.cpp#L25`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUDelegateHeader.cpp#L25) | C/C++/CUDA implementation or interface: ByteSlice. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ByteSlice` (L25). |
| [`backends/webgpu/runtime/WebGPUDelegateHeader.h#L19`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUDelegateHeader.h#L19) | C/C++/CUDA implementation or interface: WebGPUDelegateHeader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `WebGPUDelegateHeader` (L19). |
| [`backends/webgpu/runtime/WebGPUDevice.cpp#L24`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUDevice.cpp#L24) | C/C++/CUDA implementation or interface: AdapterResult, DeviceResult. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `AdapterResult` (L24), `DeviceResult` (L28). |
| [`backends/webgpu/runtime/WebGPUDevice.h#L23`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUDevice.h#L23) | C/C++/CUDA implementation or interface: WebGPUContext. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `WebGPUContext` (L23). |
| [`backends/webgpu/runtime/WebGPUDispatchMath.h#L71`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUDispatchMath.h#L71) | C/C++/CUDA implementation or interface: DispatchGrid, WgCount, DispatchRange, DispatchRouteRegistry, DispatchRouteRegistry. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `DispatchGrid` (L71), `WgCount` (L78), `DispatchRange` (L83), `DispatchRouteRegistry` (L126), `DispatchRouteRegistry` (L126). |
| [`backends/webgpu/runtime/WebGPUExecutionOptions.cpp#L1`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUExecutionOptions.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/webgpu/runtime/WebGPUExecutionOptions.h#L19`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUExecutionOptions.h#L19) | C/C++/CUDA implementation or interface: WebGPUExecutionOptions, WebGPUGraphExecutionOptions, ExecuteConfig, SuppressibleOutput, WebGPUExecutionPlan, ScopedWebGPUExecutionOptions. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `WebGPUExecutionOptions` (L19), `WebGPUGraphExecutionOptions` (L28), `ExecuteConfig` (L32), `SuppressibleOutput` (L37), `WebGPUExecutionPlan` (L44), `ScopedWebGPUExecutionOptions` (L63), `ScopedWebGPUExecutionOptions` (L63). |
| [`backends/webgpu/runtime/WebGPUGraph.cpp#L50`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUGraph.cpp#L50) | C/C++/CUDA implementation or interface: ScopedBindGroupLayout, ScopedBindGroupLayout, ScopedBindGroup, ScopedBindGroup, ScopedComputePipeline, ScopedComputePipeline. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ScopedBindGroupLayout` (L50), `ScopedBindGroupLayout` (L50), `ScopedBindGroup` (L70), `ScopedBindGroup` (L70), `ScopedComputePipeline` (L95), `ScopedComputePipeline` (L95), `ScopedComputePipelineRef` (L117), `ScopedComputePipelineRef` (L117). |
| [`backends/webgpu/runtime/WebGPUGraph.h#L29`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUGraph.h#L29) | C/C++/CUDA implementation or interface: WebGPUTensor, InputData, OutputData, WebGPUDispatch, Kind, WebGPUBufferBinding. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `WebGPUTensor` (L29), `InputData` (L49), `OutputData` (L58), `WebGPUDispatch` (L64), `Kind` (L71), `WebGPUBufferBinding` (L78), `WebGPUSpecializationConstant` (L84), `WebGPUDispatchGrid` (L89). |
| [`backends/webgpu/runtime/WebGPUQueryPool.cpp#L24`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUQueryPool.cpp#L24) | C/C++/CUDA implementation or interface: MapCallbackData. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MapCallbackData` (L24). |
| [`backends/webgpu/runtime/WebGPUQueryPool.h#L23`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUQueryPool.h#L23) | C/C++/CUDA implementation or interface: ShaderDuration, WebGPUQueryPool, WebGPUQueryPool. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ShaderDuration` (L23), `WebGPUQueryPool` (L34), `WebGPUQueryPool` (L34). |
| [`backends/webgpu/runtime/WebGPUShaderRegistry.cpp#L1`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUShaderRegistry.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/webgpu/runtime/WebGPUShaderRegistry.h#L16`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUShaderRegistry.h#L16) | C/C++/CUDA implementation or interface: WebGPUShaderInfo. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `WebGPUShaderInfo` (L16). |
| [`backends/webgpu/runtime/WebGPUUtils.h#L320`](../../../../OSS/executorch/backends/webgpu/runtime/WebGPUUtils.h#L320) | C/C++/CUDA implementation or interface: OptionalBinding, BindingSpec, ComputePipelineBundle. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `OptionalBinding` (L320), `BindingSpec` (L343), `ComputePipelineBundle` (L355). |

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

**Coverage ledger:** 17 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
