# Extension / Data Loader

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 22

## Component responsibility

This study unit covers `extension/data_loader` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/data_loader/BUCK#L1`](../../../../OSS/executorch/extension/data_loader/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/data_loader/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/data_loader/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/data_loader/buffer_data_loader.h#L28`](../../../../OSS/executorch/extension/data_loader/buffer_data_loader.h#L28) | C/C++/CUDA implementation or interface: BufferDataLoader, BufferDataLoader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BufferDataLoader` (L28), `BufferDataLoader` (L28). |
| [`extension/data_loader/file_data_loader.cpp#L116`](../../../../OSS/executorch/extension/data_loader/file_data_loader.cpp#L116) | C/C++/CUDA implementation or interface: stat. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `stat` (L116). |
| [`extension/data_loader/file_data_loader.h#L27`](../../../../OSS/executorch/extension/data_loader/file_data_loader.h#L27) | C/C++/CUDA implementation or interface: FileDataLoader, FileDataLoader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `FileDataLoader` (L27), `FileDataLoader` (L27). |
| [`extension/data_loader/file_descriptor_data_loader.cpp#L100`](../../../../OSS/executorch/extension/data_loader/file_descriptor_data_loader.cpp#L100) | C/C++/CUDA implementation or interface: stat. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `stat` (L100). |
| [`extension/data_loader/file_descriptor_data_loader.h#L29`](../../../../OSS/executorch/extension/data_loader/file_descriptor_data_loader.h#L29) | C/C++/CUDA implementation or interface: FileDescriptorDataLoader, FileDescriptorDataLoader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `FileDescriptorDataLoader` (L29), `FileDescriptorDataLoader` (L29). |
| [`extension/data_loader/mman.h#L32`](../../../../OSS/executorch/extension/data_loader/mman.h#L32) | C/C++/CUDA implementation or interface: stat, radvisory, _stat64. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `stat` (L32), `radvisory` (L72), `_stat64` (L108). |
| [`extension/data_loader/mman_windows.cpp#L1`](../../../../OSS/executorch/extension/data_loader/mman_windows.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/data_loader/mman_windows.h#L1`](../../../../OSS/executorch/extension/data_loader/mman_windows.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/data_loader/mmap_data_loader.cpp#L35`](../../../../OSS/executorch/extension/data_loader/mmap_data_loader.cpp#L35) | C/C++/CUDA implementation or interface: Range. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Range` (L35). |
| [`extension/data_loader/mmap_data_loader.h#L25`](../../../../OSS/executorch/extension/data_loader/mmap_data_loader.h#L25) | C/C++/CUDA implementation or interface: MmapDataLoader, MmapDataLoader, MlockConfig. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MmapDataLoader` (L25), `MmapDataLoader` (L25), `MlockConfig` (L34). |
| [`extension/data_loader/shared_ptr_data_loader.h#L28`](../../../../OSS/executorch/extension/data_loader/shared_ptr_data_loader.h#L28) | C/C++/CUDA implementation or interface: SharedPtrDataLoader, SharedPtrDataLoader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `SharedPtrDataLoader` (L28), `SharedPtrDataLoader` (L28). |
| [`extension/data_loader/targets.bzl#L3`](../../../../OSS/executorch/extension/data_loader/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/data_loader/test/BUCK#L1`](../../../../OSS/executorch/extension/data_loader/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/data_loader/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/data_loader/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/data_loader/test/buffer_data_loader_test.cpp#L28`](../../../../OSS/executorch/extension/data_loader/test/buffer_data_loader_test.cpp#L28) | Test/support file: BufferDataLoaderTest, BufferDataLoaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `BufferDataLoaderTest` (L28), `BufferDataLoaderTest` (L28). |
| [`extension/data_loader/test/file_data_loader_test.cpp#L28`](../../../../OSS/executorch/extension/data_loader/test/file_data_loader_test.cpp#L28) | Test/support file: FileDataLoaderTest, FileDataLoaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `FileDataLoaderTest` (L28), `FileDataLoaderTest` (L28). |
| [`extension/data_loader/test/file_descriptor_data_loader_test.cpp#L29`](../../../../OSS/executorch/extension/data_loader/test/file_descriptor_data_loader_test.cpp#L29) | Test/support file: FileDescriptorDataLoaderTest, FileDescriptorDataLoaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `FileDescriptorDataLoaderTest` (L29), `FileDescriptorDataLoaderTest` (L29). |
| [`extension/data_loader/test/mmap_data_loader_test.cpp#L29`](../../../../OSS/executorch/extension/data_loader/test/mmap_data_loader_test.cpp#L29) | Test/support file: MmapDataLoaderTest, MmapDataLoaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `MmapDataLoaderTest` (L29), `MmapDataLoaderTest` (L29). |
| [`extension/data_loader/test/shared_ptr_data_loader_test.cpp#L26`](../../../../OSS/executorch/extension/data_loader/test/shared_ptr_data_loader_test.cpp#L26) | Test/support file: SharedPtrDataLoaderTest, SharedPtrDataLoaderTest. Read the fixture, assertion and implementation contract together. **Symbols:** `SharedPtrDataLoaderTest` (L26), `SharedPtrDataLoaderTest` (L26). |
| [`extension/data_loader/test/targets.bzl#L3`](../../../../OSS/executorch/extension/data_loader/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |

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
