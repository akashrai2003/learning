# Exir / Serde

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `exir/serde` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/serde/BUCK#L1`](../../../../OSS/executorch/exir/serde/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/serde/__init__.py`](../../../../OSS/executorch/exir/serde/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`exir/serde/export_serialize.py#L125`](../../../../OSS/executorch/exir/serde/export_serialize.py#L125) | Extract a TensorMeta describing `t`. **Symbols:** `SerializeError` (L125), `_reverse_map` (L129), `SerializedArtifact` (L220), `_SerializedProgram` (L228), `deserialize_device` (L235), `serialize_sym_int` (L241), `serialize_sym_bool` (L259), `serialize_tensor_meta` (L271). |
| [`exir/serde/schema.py#L24`](../../../../OSS/executorch/exir/serde/schema.py#L24) | Python module: ScalarType, Layout, MemoryFormat, Device, SymExprHint, SymExpr. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ScalarType` (L24), `Layout` (L43), `MemoryFormat` (L54), `Device` (L63), `SymExprHint` (L69), `SymExpr` (L80), `SymInt` (L86), `SymBool` (L92). |
| [`exir/serde/schema_check.py#L19`](../../../../OSS/executorch/exir/serde/schema_check.py#L19) | Python module: SchemaUpdateError, _check, _staged_schema, _handle_aggregate, dump_type, dump_field. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `SchemaUpdateError` (L19), `_check` (L23), `_staged_schema` (L28), `_handle_aggregate` (L32), `dump_type` (L33), `dump_field` (L63), `_handle_int_enum` (L85), `_handle_struct` (L88). |
| [`exir/serde/serialize.py#L52`](../../../../OSS/executorch/exir/serde/serialize.py#L52) | Save an exported program, including custom metadata on serialized call nodes. **Symbols:** `_NamedDataEncoder` (L52), `default` (L54), `GraphModuleSerializer` (L60), `__init__` (L61), `serialize_operator` (L69), `handle_call_function` (L98), `serialize_outputs` (L138), `serialize_metadata` (L152). |
| [`exir/serde/union.py#L14`](../../../../OSS/executorch/exir/serde/union.py#L14) | Python module: _UnionTag, create, __eq__, __hash__, _get_field_names, _Union. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_UnionTag` (L14), `create` (L18), `__eq__` (L24), `__hash__` (L32), `_get_field_names` (L37), `_Union` (L41), `create` (L45), `__post_init__` (L51). |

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
