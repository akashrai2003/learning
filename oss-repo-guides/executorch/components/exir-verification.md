# Exir / Verification

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `exir/verification` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/verification/BUCK#L1`](../../../../OSS/executorch/exir/verification/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/verification/arg_validator.py#L17`](../../../../OSS/executorch/exir/verification/arg_validator.py#L17) | Raised when an we try to run delegate or other HigherOrderOperator in a graph module. **Symbols:** `RunHigherOrderOperatorError` (L17), `__init__` (L24), `EdgeOpArgValidator` (L29), `__init__` (L38), `run_node` (L44), `_get_kernel_arg` (L55), `call_function` (L65). |
| [`exir/verification/bindings.cpp#L24`](../../../../OSS/executorch/exir/verification/bindings.cpp#L24) | C/C++/CUDA implementation or interface: DataBuffer, DataBuffer. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `DataBuffer` (L24), `DataBuffer` (L24). |
| [`exir/verification/dev_html.py#L12`](../../../../OSS/executorch/exir/verification/dev_html.py#L12) | Python module: get_header, iterable_to_html, gen_html. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_header` (L12), `iterable_to_html` (L21), `gen_html` (L31). |
| [`exir/verification/interpreter.py#L45`](../../../../OSS/executorch/exir/verification/interpreter.py#L45) | Compares a schema type (val) with Python type (input_val) **Symbols:** `Uninitialized` (L45), `move_impl` (L69), `comp_types` (L73), `resolve_op` (L114), `make_operators_list` (L121), `Interpreter` (L128), `__init__` (L129), `get_value_list` (L154). |
| [`exir/verification/targets.bzl#L4`](../../../../OSS/executorch/exir/verification/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`exir/verification/test/test_verifier.py#L26`](../../../../OSS/executorch/exir/verification/test/test_verifier.py#L26) | Test/support file: TestEdgeDialectVerifier, assertNotRaises, _assert_leaves_the_callers_lists_unchanged, test_aten_verifier_leaves_the_callers_lists_unchanged, test_edge_verifier_leaves_the_callers_lists_unchanged. Read the fixture, assertion and implementation contract together. **Symbols:** `TestEdgeDialectVerifier` (L26), `assertNotRaises` (L28), `_assert_leaves_the_callers_lists_unchanged` (L34), `test_aten_verifier_leaves_the_callers_lists_unchanged` (L51), `test_edge_verifier_leaves_the_callers_lists_unchanged` (L54), `test_edge_verifier_check_valid_op_succeed_given_custom_op` (L57), `test_edge_verifier_check_valid_dim_order_graph` (L64), `Model` (L65). |
| [`exir/verification/verifier.py#L45`](../../../../OSS/executorch/exir/verification/verifier.py#L45) | Returns a verifier class that runs ATen dialect specific checks on the graph module. **Symbols:** `_check_tensors_are_contiguous` (L45), `_check_sym_max_min_args_are_ints` (L55), `_check_valid_dim_order_ops` (L75), `EXIRATenDialectVerifierBase` (L84), `allowed_getattr_types` (L87), `allowed_op_types` (L95), `__call__` (L98), `EXIRATenDialectVerifier` (L107). |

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

**Coverage ledger:** 8 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
