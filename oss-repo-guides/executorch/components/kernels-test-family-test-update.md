# Kernels / Test File Family Test Update

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `kernels/test` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`kernels/test/TestUtil.h#L97`](../../../../OSS/executorch/kernels/test/TestUtil.h#L97) | Test/support file: OperatorTest, OperatorTest. Read the fixture, assertion and implementation contract together. **Symbols:** `OperatorTest` (L97), `OperatorTest` (L97). |
| [`kernels/test/UnaryUfuncRealHBBF16ToFloatHBF16Test.cpp#L1`](../../../../OSS/executorch/kernels/test/UnaryUfuncRealHBBF16ToFloatHBF16Test.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`kernels/test/UnaryUfuncRealHBBF16ToFloatHBF16Test.h#L24`](../../../../OSS/executorch/kernels/test/UnaryUfuncRealHBBF16ToFloatHBF16Test.h#L24) | Test/support file: UnaryUfuncRealHBBF16ToFloatHBF16Test, UnaryUfuncRealHBBF16ToFloatHBF16Test. Read the fixture, assertion and implementation contract together. **Symbols:** `UnaryUfuncRealHBBF16ToFloatHBF16Test` (L24), `UnaryUfuncRealHBBF16ToFloatHBF16Test` (L24). |
| [`kernels/test/test_bitwise_shift.py#L28`](../../../../OSS/executorch/kernels/test/test_bitwise_shift.py#L28) | Test/support file: BitwiseLeftShiftModule, forward, BitwiseRightShiftModule, forward, BitwiseLeftShiftScalarModule. Read the fixture, assertion and implementation contract together. **Symbols:** `BitwiseLeftShiftModule` (L28), `forward` (L31), `BitwiseRightShiftModule` (L35), `forward` (L38), `BitwiseLeftShiftScalarModule` (L42), `__init__` (L45), `forward` (L49), `BitwiseRightShiftScalarModule` (L53). |
| [`kernels/test/test_case_gen.py#L29`](../../../../OSS/executorch/kernels/test/test_case_gen.py#L29) | Test/support file: make_out_static_shape, make_out_dynamic_shape_bound_shape_same, make_out_dynamic_shape_bound_shape_larger, make_out_dynamic_shape_unbound_shape, ShapeDynamism. Read the fixture, assertion and implementation contract together. **Symbols:** `make_out_static_shape` (L29), `make_out_dynamic_shape_bound_shape_same` (L36), `make_out_dynamic_shape_bound_shape_larger` (L43), `make_out_dynamic_shape_unbound_shape` (L51), `ShapeDynamism` (L59), `make_test_cases_dynamic_shape` (L78), `make_test_cases_broadcast_two_input_tensor` (L104), `ArgType` (L157). |
| [`kernels/test/update_supported_feature_summary.sh#L1`](../../../../OSS/executorch/kernels/test/update_supported_feature_summary.sh#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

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
