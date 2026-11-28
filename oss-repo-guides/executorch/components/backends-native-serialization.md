# Backends / Native / Serialization

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `backends/native/serialization` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/native/serialization/__init__.py#L1`](../../../../OSS/executorch/backends/native/serialization/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/native/serialization/graph_serialize.py#L133`](../../../../OSS/executorch/backends/native/serialization/graph_serialize.py#L133) | Serialize a torch.fx graph into the native backend's generic flatbuffer format **Symbols:** `_resolve_op_overload` (L133), `serialize_operator` (L150), `_scalar_type` (L169), `_dim` (L176), `_dim_order` (L209), `_tensor_meta` (L242), `_packed_tensor_meta` (L250), `_pack_signed_int4` (L261). |
| [`backends/native/serialization/native_graph.fbs#L1`](../../../../OSS/executorch/backends/native/serialization/native_graph.fbs#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/serialization/schema.py#L30`](../../../../OSS/executorch/backends/native/serialization/schema.py#L30) | Python dataclass mirror of native_graph.fbs, the source of truth for semantics. **Symbols:** `ScalarType` (L30), `OpKind` (L46), `InputKind` (L52), `OutputKind` (L59), `OutputValueKind` (L65), `AffineGroup` (L84), `PackedQuant` (L98), `QuantSpec` (L112). |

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
