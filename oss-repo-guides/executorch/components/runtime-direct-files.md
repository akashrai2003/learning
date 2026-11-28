# Runtime Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `runtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`runtime/BUCK#L1`](../../../../OSS/executorch/runtime/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`runtime/COMPATIBILITY.md#L1`](../../../../OSS/executorch/runtime/COMPATIBILITY.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`runtime/__init__.py#L144`](../../../../OSS/executorch/runtime/__init__.py#L144) | Example usage: **Symbols:** `Method` (L144), `__init__` (L149), `execute` (L152), `set_output` (L192), `metadata` (L218), `Program` (L230), `__init__` (L236), `method_names` (L247). |
| [`runtime/cuda.py#L69`](../../../../OSS/executorch/runtime/cuda.py#L69) | CUDA streams for running delegates on a stream the caller chooses. **Symbols:** `_bindings` (L69), `Stream` (L77), `__init__` (L83), `cuda_stream` (L89), `__cuda_stream__` (L93), `close` (L99), `__reduce__` (L106), `ExternalStream` (L111). |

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

**Coverage ledger:** 4 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
