# Backends / Vulkan / Runtime Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `backends/vulkan/runtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/vulkan/runtime/ExternalIO.cpp#L34`](../../../../OSS/executorch/backends/vulkan/runtime/ExternalIO.cpp#L34) | C/C++/CUDA implementation or interface: ExternalIOSet, Registry. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ExternalIOSet` (L34), `Registry` (L39). |
| [`backends/vulkan/runtime/ExternalIO.h#L21`](../../../../OSS/executorch/backends/vulkan/runtime/ExternalIO.h#L21) | C/C++/CUDA implementation or interface: AHardwareBuffer, SlotType, ExternalIOTarget, ExternalAHardwareBuffer, ExternalVkBuffer, ExternalVkImage. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `AHardwareBuffer` (L21), `SlotType` (L71), `ExternalIOTarget` (L81), `ExternalAHardwareBuffer` (L100), `ExternalVkBuffer` (L108), `ExternalVkImage` (L118), `ExternalIOBinding` (L128). |
| [`backends/vulkan/runtime/ResolveLayouts.cpp#L1`](../../../../OSS/executorch/backends/vulkan/runtime/ResolveLayouts.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/ResolveLayouts.h#L18`](../../../../OSS/executorch/backends/vulkan/runtime/ResolveLayouts.h#L18) | C/C++/CUDA implementation or interface: ComputeGraph, ComputeGraph. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ComputeGraph` (L18), `ComputeGraph` (L18). |
| [`backends/vulkan/runtime/ResolveSharedDevice.cpp#L38`](../../../../OSS/executorch/backends/vulkan/runtime/ResolveSharedDevice.cpp#L38) | C/C++/CUDA implementation or interface: DeviceProvenance, AdapterCache, QueueLease, ContextOwner. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `DeviceProvenance` (L38), `AdapterCache` (L62), `QueueLease` (L196), `ContextOwner` (L216). |
| [`backends/vulkan/runtime/ResolveSharedDevice.h#L1`](../../../../OSS/executorch/backends/vulkan/runtime/ResolveSharedDevice.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/vulkan/runtime/VulkanBackend.cpp#L212`](../../../../OSS/executorch/backends/vulkan/runtime/VulkanBackend.cpp#L212) | C/C++/CUDA implementation or interface: GraphBuilder, GraphBuilder, TensorProperties, VulkanDelegateHandle, VulkanBackend, VulkanBackend. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `GraphBuilder` (L212), `GraphBuilder` (L212), `TensorProperties` (L282), `VulkanDelegateHandle` (L808), `VulkanBackend` (L827), `VulkanBackend` (L827), `ProcessedGuard` (L926). |
| [`backends/vulkan/runtime/VulkanDelegateHeader.cpp#L27`](../../../../OSS/executorch/backends/vulkan/runtime/VulkanDelegateHeader.cpp#L27) | C/C++/CUDA implementation or interface: ByteSlice. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ByteSlice` (L27). |
| [`backends/vulkan/runtime/VulkanDelegateHeader.h#L25`](../../../../OSS/executorch/backends/vulkan/runtime/VulkanDelegateHeader.h#L25) | C/C++/CUDA implementation or interface: VulkanDelegateHeader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `VulkanDelegateHeader` (L25). |
| [`backends/vulkan/runtime/gen_vulkan_spv.py#L155`](../../../../OSS/executorch/backends/vulkan/runtime/gen_vulkan_spv.py#L155) | Return the higher-precision of two dtypes, intended for picking the type **Symbols:** `define_variable` (L155), `buffer_scalar_type` (L164), `buffer_gvec_type` (L182), `texel_type` (L210), `gvec_type` (L221), `texel_component_type` (L226), `accum_vec_type` (L237), `accum_scalar_type` (L241). |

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
