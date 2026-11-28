# Backends / Cuda / Batching

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `backends/cuda/batching` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cuda/batching/BUCK#L1`](../../../../OSS/executorch/backends/cuda/batching/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cuda/batching/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/cuda/batching/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cuda/batching/__init__.py`](../../../../OSS/executorch/backends/cuda/batching/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/cuda/batching/cuda_executor.cpp#L702`](../../../../OSS/executorch/backends/cuda/batching/cuda_executor.cpp#L702) | C/C++/CUDA implementation or interface: Reset. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Reset` (L702). |
| [`backends/cuda/batching/cuda_executor.h#L69`](../../../../OSS/executorch/backends/cuda/batching/cuda_executor.h#L69) | C/C++/CUDA implementation or interface: CudaExecutorOptions, CudaExecutorConfig, ForwardMethodCalls, RawTargetStep, InputEmbedder, RawTargetOutput. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `CudaExecutorOptions` (L69), `CudaExecutorConfig` (L80), `ForwardMethodCalls` (L94), `RawTargetStep` (L101), `InputEmbedder` (L115), `RawTargetOutput` (L126), `ET_EXPERIMENTAL` (L135), `ET_EXPERIMENTAL` (L135). |
| [`backends/cuda/batching/step_plan.h#L20`](../../../../OSS/executorch/backends/cuda/batching/step_plan.h#L20) | C/C++/CUDA implementation or interface: ForwardMethod, StepSlice. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ForwardMethod` (L20), `StepSlice` (L29). |
| [`backends/cuda/batching/targets.bzl#L4`](../../../../OSS/executorch/backends/cuda/batching/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`backends/cuda/batching/test/__init__.py`](../../../../OSS/executorch/backends/cuda/batching/test/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/cuda/batching/test/export_toy_decoder.py#L59`](../../../../OSS/executorch/backends/cuda/batching/test/export_toy_decoder.py#L59) | Test/support file: ToyDecoder, __init__, forward, _manifest, _greedy. Read the fixture, assertion and implementation contract together. **Symbols:** `ToyDecoder` (L59), `__init__` (L60), `forward` (L85), `_manifest` (L100), `_greedy` (L116), `export` (L178), `inputs` (L225), `partitioner` (L261). |
| [`backends/cuda/batching/test/test_cuda_executor.cpp#L51`](../../../../OSS/executorch/backends/cuda/batching/test/test_cuda_executor.cpp#L51) | Test/support file: Case, CudaExecutorTest, CudaExecutorTest, Generation, CudaExecutorDeviceSamplingTest. Read the fixture, assertion and implementation contract together. **Symbols:** `Case` (L51), `CudaExecutorTest` (L66), `CudaExecutorTest` (L66), `Generation` (L133), `CudaExecutorDeviceSamplingTest` (L405), `CudaExecutorDeviceSamplingTest` (L405), `CudaExecutorWidthsTest` (L621), `CudaExecutorWidthsTest` (L621). |
| [`backends/cuda/batching/test/test_step_plan.cpp#L20`](../../../../OSS/executorch/backends/cuda/batching/test/test_step_plan.cpp#L20) | Test/support file: Expected. Read the fixture, assertion and implementation contract together. **Symbols:** `Expected` (L20). |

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
