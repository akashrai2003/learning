# Extension / Memory Allocator

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 12

## Component responsibility

This study unit covers `extension/memory_allocator` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/memory_allocator/BUCK#L1`](../../../../OSS/executorch/extension/memory_allocator/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/memory_allocator/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/memory_allocator/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/memory_allocator/cpu_caching_malloc_allocator.cpp#L1`](../../../../OSS/executorch/extension/memory_allocator/cpu_caching_malloc_allocator.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/memory_allocator/cpu_caching_malloc_allocator.h#L45`](../../../../OSS/executorch/extension/memory_allocator/cpu_caching_malloc_allocator.h#L45) | C/C++/CUDA implementation or interface: CPUCachingAllocator, CPUCachingAllocator. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `CPUCachingAllocator` (L45), `CPUCachingAllocator` (L45). |
| [`extension/memory_allocator/malloc_memory_allocator.h#L29`](../../../../OSS/executorch/extension/memory_allocator/malloc_memory_allocator.h#L29) | C/C++/CUDA implementation or interface: MallocMemoryAllocator, MallocMemoryAllocator. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MallocMemoryAllocator` (L29), `MallocMemoryAllocator` (L29). |
| [`extension/memory_allocator/memory_allocator_utils.h#L1`](../../../../OSS/executorch/extension/memory_allocator/memory_allocator_utils.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/memory_allocator/targets.bzl#L3`](../../../../OSS/executorch/extension/memory_allocator/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/memory_allocator/test/BUCK#L1`](../../../../OSS/executorch/extension/memory_allocator/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/memory_allocator/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/memory_allocator/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/memory_allocator/test/cpu_caching_malloc_allocator_test.cpp#L18`](../../../../OSS/executorch/extension/memory_allocator/test/cpu_caching_malloc_allocator_test.cpp#L18) | Test/support file: CPUCachingAllocatorTest, CPUCachingAllocatorTest. Read the fixture, assertion and implementation contract together. **Symbols:** `CPUCachingAllocatorTest` (L18), `CPUCachingAllocatorTest` (L18). |
| [`extension/memory_allocator/test/malloc_memory_allocator_test.cpp#L19`](../../../../OSS/executorch/extension/memory_allocator/test/malloc_memory_allocator_test.cpp#L19) | Test/support file: MallocMemoryAllocatorTest, MallocMemoryAllocatorTest, TestCase. Read the fixture, assertion and implementation contract together. **Symbols:** `MallocMemoryAllocatorTest` (L19), `MallocMemoryAllocatorTest` (L19), `TestCase` (L38). |
| [`extension/memory_allocator/test/targets.bzl#L3`](../../../../OSS/executorch/extension/memory_allocator/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |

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
