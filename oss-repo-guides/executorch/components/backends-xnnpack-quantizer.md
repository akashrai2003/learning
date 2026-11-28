# Backends / Xnnpack / Quantizer

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 3

## Component responsibility

This study unit covers `backends/xnnpack/quantizer` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/quantizer/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/quantizer/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/quantizer/xnnpack_quantizer.py#L49`](../../../../OSS/executorch/backends/xnnpack/quantizer/xnnpack_quantizer.py#L49) | Get the module_type_filter function for a given module type, the filter accepts **Symbols:** `_get_dynamo_graph` (L49), `_get_linear_patterns` (L55), `linear_op` (L62), `_supported_symmetric_quantized_operators` (L70), `_get_supported_symmetric_config_and_operators` (L90), `get_symmetric_quantization_config` (L107), `_get_supported_config_and_operators` (L192), `_get_module_type_filter` (L196). |
| [`backends/xnnpack/quantizer/xnnpack_quantizer_utils.py#L71`](../../../../OSS/executorch/backends/xnnpack/quantizer/xnnpack_quantizer_utils.py#L71) | Check if a given node is a relu node **Symbols:** `register_annotator` (L71), `decorator` (L72), `change_quantization_config` (L78), `is_relu_node` (L100), `_is_annotated` (L110), `_mark_nodes_as_annotated` (L124), `_annotate_linear` (L133), `_annotate_linear_relu` (L181). |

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

**Coverage ledger:** 3 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
