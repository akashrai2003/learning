# Backends / Xnnpack / Serialization

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `backends/xnnpack/serialization` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/serialization/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/serialization/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/serialization/runtime_schema.fbs#L1`](../../../../OSS/executorch/backends/xnnpack/serialization/runtime_schema.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/serialization/schema.fbs#L1`](../../../../OSS/executorch/backends/xnnpack/serialization/schema.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/serialization/targets.bzl#L3`](../../../../OSS/executorch/backends/xnnpack/serialization/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`backends/xnnpack/serialization/xnnpack_graph_schema.py#L20`](../../../../OSS/executorch/backends/xnnpack/serialization/xnnpack_graph_schema.py#L20) | Please refer to executorch/backends/xnnpack/serialization/schema.fbs for the schema definitions **Symbols:** `XNNNode1x1` (L20), `XNNNode2x1` (L28), `XNNCat` (L37), `XNNNodeConv` (L50), `XNNPooling2D` (L74), `XNNAvgPooling2d` (L92), `XNNMaxPooling2d` (L97), `XNNConv2d` (L102). |
| [`backends/xnnpack/serialization/xnnpack_graph_serialize.py#L34`](../../../../OSS/executorch/backends/xnnpack/serialization/xnnpack_graph_serialize.py#L34) | Make sure no SymInt sneaked in during the preparation of XNNGraph. **Symbols:** `sanity_check_xnngraph_dataclass` (L34), `get_cls_name` (L40), `check_for_sym` (L47), `XNNHeader` (L86), `from_bytes` (L133), `is_valid` (L187), `to_bytes` (L209), `_padding_required` (L247). |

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

**Coverage ledger:** 6 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
