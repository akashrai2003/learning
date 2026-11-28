# Extension / Threadpool

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 15

## Component responsibility

This study unit covers `extension/threadpool` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/threadpool/BUCK#L1`](../../../../OSS/executorch/extension/threadpool/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/threadpool/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/threadpool/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/threadpool/cpuinfo_utils.cpp#L1`](../../../../OSS/executorch/extension/threadpool/cpuinfo_utils.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/threadpool/cpuinfo_utils.h#L1`](../../../../OSS/executorch/extension/threadpool/cpuinfo_utils.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/threadpool/targets.bzl#L5`](../../../../OSS/executorch/extension/threadpool/targets.bzl#L5) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L5). |
| [`extension/threadpool/test/BUCK#L1`](../../../../OSS/executorch/extension/threadpool/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/threadpool/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/threadpool/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/threadpool/test/targets.bzl#L3`](../../../../OSS/executorch/extension/threadpool/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`extension/threadpool/test/thread_parallel_test.cpp#L21`](../../../../OSS/executorch/extension/threadpool/test/thread_parallel_test.cpp#L21) | Test/support file: ParallelTest, ParallelTest. Read the fixture, assertion and implementation contract together. **Symbols:** `ParallelTest` (L21), `ParallelTest` (L21). |
| [`extension/threadpool/test/threadpool_test.cpp#L140`](../../../../OSS/executorch/extension/threadpool/test/threadpool_test.cpp#L140) | Test/support file: RestoreThreadCount. Read the fixture, assertion and implementation contract together. **Symbols:** `RestoreThreadCount` (L140). |
| [`extension/threadpool/thread_parallel.cpp#L1`](../../../../OSS/executorch/extension/threadpool/thread_parallel.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/threadpool/threadpool.cpp#L131`](../../../../OSS/executorch/extension/threadpool/threadpool.cpp#L131) | C/C++/CUDA implementation or interface: Context. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Context` (L131). |
| [`extension/threadpool/threadpool.h#L20`](../../../../OSS/executorch/extension/threadpool/threadpool.h#L20) | C/C++/CUDA implementation or interface: pthreadpool, ThreadPool, ThreadPool. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `pthreadpool` (L20), `ThreadPool` (L53), `ThreadPool` (L53). |
| [`extension/threadpool/threadpool_guard.cpp#L1`](../../../../OSS/executorch/extension/threadpool/threadpool_guard.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/threadpool/threadpool_guard.h#L15`](../../../../OSS/executorch/extension/threadpool/threadpool_guard.h#L15) | C/C++/CUDA implementation or interface: NoThreadPoolGuard. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `NoThreadPoolGuard` (L15). |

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

**Coverage ledger:** 15 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
