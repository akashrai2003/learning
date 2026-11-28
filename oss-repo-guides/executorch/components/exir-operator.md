# Exir / Operator

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 5

## Component responsibility

This study unit covers `exir/operator` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/operator/BUCK#L1`](../../../../OSS/executorch/exir/operator/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/operator/convert.py#L52`](../../../../OSS/executorch/exir/operator/convert.py#L52) | Handle the following op convertions: **Symbols:** `_pybind_schema_to_native_schema` (L52), `_get_overload_schema` (L85), `get_out_args_from_opoverload` (L93), `get_out_args_from_schema` (L97), `unwrap_op_overload` (L108), `output_to_aliased_input_map` (L131), `parse_qualified_opname` (L172), `get_op_overload` (L183). |
| [`exir/operator/manip.py#L20`](../../../../OSS/executorch/exir/operator/manip.py#L20) | This module contains APIs to manipulate ops. **Symbols:** `ScratchTensorMetadata` (L20), `attach_get_scratch_metas_fn` (L31), `to_tensor_spec` (L45), `adapt_return_value` (L56), `wrapper` (L63), `wrapper` (L69), `attach_calculate_upper_bound_shape_fn` (L78), `wrapper` (L84). |
| [`exir/operator/test/test_operator.py#L22`](../../../../OSS/executorch/exir/operator/test/test_operator.py#L22) | Test/support file: TestOperator, setUp, test_gen_out_variant_schema_from_functional, test_gen_out_variant_schema_from_inplace, test_gen_out_variant_schema_for_custom_ops. Read the fixture, assertion and implementation contract together. **Symbols:** `TestOperator` (L22), `setUp` (L23), `test_gen_out_variant_schema_from_functional` (L26), `test_gen_out_variant_schema_from_inplace` (L32), `test_gen_out_variant_schema_for_custom_ops` (L38), `test_to_out_variant_mutable` (L47), `custom_mutator_meta` (L57), `custom_mutator` (L64). |
| [`exir/operator/util.py#L20`](../../../../OSS/executorch/exir/operator/util.py#L20) | Generate schema for the out= variant of a given functional operator schema. **Symbols:** `gen_out_variant_schema` (L20). |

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

**Coverage ledger:** 5 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
