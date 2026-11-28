# Backends / Samsung / Runtime

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 16

## Component responsibility

This study unit covers `backends/samsung/runtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/samsung/runtime/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/samsung/runtime/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/samsung/runtime/enn_api_implementation.cpp#L1`](../../../../OSS/executorch/backends/samsung/runtime/enn_api_implementation.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/samsung/runtime/enn_api_implementation.h#L22`](../../../../OSS/executorch/backends/samsung/runtime/enn_api_implementation.h#L22) | C/C++/CUDA implementation or interface: EnnApi, EnnApi. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EnnApi` (L22), `EnnApi` (L22). |
| [`backends/samsung/runtime/enn_backend.cpp#L26`](../../../../OSS/executorch/backends/samsung/runtime/enn_backend.cpp#L26) | C/C++/CUDA implementation or interface: EnnBackend, EnnBackend. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `EnnBackend` (L26), `EnnBackend` (L26). |
| [`backends/samsung/runtime/enn_executor.cpp#L1`](../../../../OSS/executorch/backends/samsung/runtime/enn_executor.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/samsung/runtime/enn_executor.h#L20`](../../../../OSS/executorch/backends/samsung/runtime/enn_executor.h#L20) | C/C++/CUDA implementation or interface: DataBuffer, EnnExecutor, EnnExecutor. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `DataBuffer` (L20), `EnnExecutor` (L25), `EnnExecutor` (L25). |
| [`backends/samsung/runtime/enn_shared_memory_manager.cpp#L1`](../../../../OSS/executorch/backends/samsung/runtime/enn_shared_memory_manager.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/samsung/runtime/enn_shared_memory_manager.h#L21`](../../../../OSS/executorch/backends/samsung/runtime/enn_shared_memory_manager.h#L21) | C/C++/CUDA implementation or interface: SharedMemoryManager, SharedMemoryManager. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `SharedMemoryManager` (L21), `SharedMemoryManager` (L21). |
| [`backends/samsung/runtime/enn_type.h#L1`](../../../../OSS/executorch/backends/samsung/runtime/enn_type.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/samsung/runtime/extension/exynos_file_data_loader.cpp#L112`](../../../../OSS/executorch/backends/samsung/runtime/extension/exynos_file_data_loader.cpp#L112) | C/C++/CUDA implementation or interface: stat. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `stat` (L112). |
| [`backends/samsung/runtime/extension/exynos_file_data_loader.h#L28`](../../../../OSS/executorch/backends/samsung/runtime/extension/exynos_file_data_loader.h#L28) | C/C++/CUDA implementation or interface: ExynosFileDataLoader, ExynosFileDataLoader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ExynosFileDataLoader` (L28), `ExynosFileDataLoader` (L28). |
| [`backends/samsung/runtime/extension/test/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/samsung/runtime/extension/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/samsung/runtime/extension/test/exynos_file_data_loader_test.cpp#L30`](../../../../OSS/executorch/backends/samsung/runtime/extension/test/exynos_file_data_loader_test.cpp#L30) | Test/support file: ExynosFileDataLoaderTest, ExynosFileDataLoaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ExynosFileDataLoaderTest` (L30), `ExynosFileDataLoaderTest` (L30). |
| [`backends/samsung/runtime/logging.cpp#L1`](../../../../OSS/executorch/backends/samsung/runtime/logging.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`backends/samsung/runtime/logging.h#L15`](../../../../OSS/executorch/backends/samsung/runtime/logging.h#L15) | C/C++/CUDA implementation or interface: ENN_LOG_LEVEL, EnnLogManager, EnnLogManager. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ENN_LOG_LEVEL` (L15), `EnnLogManager` (L23), `EnnLogManager` (L23). |
| [`backends/samsung/runtime/profile.hpp#L26`](../../../../OSS/executorch/backends/samsung/runtime/profile.hpp#L26) | C/C++/CUDA implementation or interface: ExynosScopedTrace, ExynosScopedTrace. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ExynosScopedTrace` (L26), `ExynosScopedTrace` (L26). |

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
