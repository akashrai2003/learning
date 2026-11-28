# Backends / Xnnpack Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/xnnpack` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/xnnpack/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/README.md#L74`](../../../../OSS/executorch/backends/xnnpack/README.md#L74) | - `cmake/` : CMake related files **Symbols:** `forward` (L74). |
| [`backends/xnnpack/__init__.py#L1`](../../../../OSS/executorch/backends/xnnpack/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/xnnpack/custom_ops_lib.py#L24`](../../../../OSS/executorch/backends/xnnpack/custom_ops_lib.py#L24) | Custom ops that XNNPACK passes introduce after partitioning. They never reach **Symbols:** `depth_to_space_2d_impl` (L24). |
| [`backends/xnnpack/targets.bzl#L5`](../../../../OSS/executorch/backends/xnnpack/targets.bzl#L5) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `_get_preprocessor_flags` (L5), `define_common_targets` (L22). |
| [`backends/xnnpack/xnnpack_preprocess.py#L61`](../../../../OSS/executorch/backends/xnnpack/xnnpack_preprocess.py#L61) | The dim order the runtime gives each external, in external id order (inputs, **Symbols:** `ExternalMeta` (L61), `generate_node_to_external_map` (L66), `get_external_dim_orders` (L99), `define_externals_in_memory_order` (L132), `XnnpackBackend` (L190), `preprocess` (L192). |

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

**Coverage ledger:** 7 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
