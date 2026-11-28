# Backends / Xnnpack / Runtime

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 22

## Component responsibility

This study unit covers `backends/xnnpack/runtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/runtime/XNNCompiler.cpp#L38`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNCompiler.cpp#L38) | C/C++/CUDA implementation or interface: CompileAllocator, CompileAllocator, xnn_binary_params. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `CompileAllocator` (L38), `CompileAllocator` (L38), `xnn_binary_params` (L2055). |
| [`backends/xnnpack/runtime/XNNCompiler.h#L21`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNCompiler.h#L21) | C/C++/CUDA implementation or interface: XNNCompilerOptions, XNNCompiler, XNNCompiler. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XNNCompilerOptions` (L21), `XNNCompiler` (L26), `XNNCompiler` (L26). |
| [`backends/xnnpack/runtime/XNNExecutor.cpp#L26`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNExecutor.cpp#L26) | C/C++/CUDA implementation or interface: InUseGuard, InUseGuard. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `InUseGuard` (L26), `InUseGuard` (L26). |
| [`backends/xnnpack/runtime/XNNExecutor.h#L30`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNExecutor.h#L30) | C/C++/CUDA implementation or interface: XNNWeightsCache, XNNWeightsCache, XNNExecutor, XNNExecutor. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XNNWeightsCache` (L30), `XNNWeightsCache` (L30), `XNNExecutor` (L32), `XNNExecutor` (L32). |
| [`backends/xnnpack/runtime/XNNHeader.cpp#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNHeader.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/XNNHeader.h#L22`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNHeader.h#L22) | C/C++/CUDA implementation or interface: XNNHeader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XNNHeader` (L22). |
| [`backends/xnnpack/runtime/XNNPACKBackend.cpp#L44`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNPACKBackend.cpp#L44) | C/C++/CUDA implementation or interface: XnnpackBackend, XnnpackBackend. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XnnpackBackend` (L44), `XnnpackBackend` (L44). |
| [`backends/xnnpack/runtime/XNNPACKBackend.h#L50`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNPACKBackend.h#L50) | C/C++/CUDA implementation or interface: WorkspaceSharingMode, PackedCacheState, PackedCacheHeapReason, PackedCacheFailure, PackedCacheStats, PackedCacheEntry. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `WorkspaceSharingMode` (L50), `PackedCacheState` (L79), `PackedCacheHeapReason` (L89), `PackedCacheFailure` (L114), `PackedCacheStats` (L126), `PackedCacheEntry` (L150), `PackedCacheReport` (L169). |
| [`backends/xnnpack/runtime/XNNStatus.h#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNStatus.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/XNNWeightsCache.cpp#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNWeightsCache.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/XNNWeightsCache.h#L37`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNWeightsCache.h#L37) | C/C++/CUDA implementation or interface: PackedDataMeta, XNNWeightsCache, XNNWeightsCache, MmapRegion. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PackedDataMeta` (L37), `XNNWeightsCache` (L66), `XNNWeightsCache` (L66), `MmapRegion` (L284). |
| [`backends/xnnpack/runtime/XNNWeightsCacheManager.cpp#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNWeightsCacheManager.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/XNNWeightsCacheManager.h#L36`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNWeightsCacheManager.h#L36) | C/C++/CUDA implementation or interface: XNNWeightsCacheManager, XNNWeightsCacheManager. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XNNWeightsCacheManager` (L36), `XNNWeightsCacheManager` (L36). |
| [`backends/xnnpack/runtime/XNNWorkspace.h#L26`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNWorkspace.h#L26) | C/C++/CUDA implementation or interface: XNNWorkspace, XNNWorkspace. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XNNWorkspace` (L26), `XNNWorkspace` (L26). |
| [`backends/xnnpack/runtime/XNNWorkspaceManager.cpp#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNWorkspaceManager.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/XNNWorkspaceManager.h#L31`](../../../../OSS/executorch/backends/xnnpack/runtime/XNNWorkspaceManager.h#L31) | C/C++/CUDA implementation or interface: XNNWorkspaceManager, XNNWorkspaceManager. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XNNWorkspaceManager` (L31), `XNNWorkspaceManager` (L31). |
| [`backends/xnnpack/runtime/XnnpackBackendOptions.cpp#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/XnnpackBackendOptions.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/XnnpackBackendOptions.h#L27`](../../../../OSS/executorch/backends/xnnpack/runtime/XnnpackBackendOptions.h#L27) | C/C++/CUDA implementation or interface: XnnpackBackendOptions, XnnpackBackendOptions. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XnnpackBackendOptions` (L27), `XnnpackBackendOptions` (L27). |
| [`backends/xnnpack/runtime/profiling/XNNProfiler.cpp#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/profiling/XNNProfiler.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/profiling/XNNProfiler.h#L25`](../../../../OSS/executorch/backends/xnnpack/runtime/profiling/XNNProfiler.h#L25) | C/C++/CUDA implementation or interface: XNNProfilerState, XNNProfiler, XNNProfiler. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `XNNProfilerState` (L25), `XNNProfiler` (L27), `XNNProfiler` (L27). |
| [`backends/xnnpack/runtime/utils/utils.cpp#L1`](../../../../OSS/executorch/backends/xnnpack/runtime/utils/utils.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/xnnpack/runtime/utils/utils.h#L27`](../../../../OSS/executorch/backends/xnnpack/runtime/utils/utils.h#L27) | C/C++/CUDA implementation or interface: QuantizationParams. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `QuantizationParams` (L27). |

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

**Coverage ledger:** 22 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
