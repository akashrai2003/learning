# Examples / Cuda

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `examples/cuda` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/cuda/README.md#L1`](../../../../OSS/executorch/examples/cuda/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/cuda/scripts/__init__.py`](../../../../OSS/executorch/examples/cuda/scripts/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`examples/cuda/scripts/export.py#L34`](../../../../OSS/executorch/examples/cuda/scripts/export.py#L34) | Python module: is_fbcode, parse_args, save_processed_bytes, save_example_io, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `is_fbcode` (L34), `parse_args` (L38), `save_processed_bytes` (L77), `save_example_io` (L85), `main` (L104). |
| [`examples/cuda/scripts/export_amd_pointwise.py#L15`](../../../../OSS/executorch/examples/cuda/scripts/export_amd_pointwise.py#L15) | Python module: AmdPointwiseModule, forward, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `AmdPointwiseModule` (L15), `forward` (L16), `main` (L20). |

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
