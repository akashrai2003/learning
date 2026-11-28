# Backends / Nxp / Edge Passes

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/nxp/edge_passes` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/nxp/edge_passes/convert_reshaping_nodes_to_view.py#L22`](../../../../OSS/executorch/backends/nxp/edge_passes/convert_reshaping_nodes_to_view.py#L22) | Python module: ConvertReshapingNodesToViewPass, _is_squeeze, _is_unsqueeze, _create_view_copy_node, run. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `ConvertReshapingNodesToViewPass` (L22), `_is_squeeze` (L50), `_is_unsqueeze` (L58), `_create_view_copy_node` (L61), `run` (L79). |
| [`backends/nxp/edge_passes/move_auxiliary_operator_into_separate_qdq_cluster_pass.py#L36`](../../../../OSS/executorch/backends/nxp/edge_passes/move_auxiliary_operator_into_separate_qdq_cluster_pass.py#L36) | Python module: insert_qdq_pair_after_node, _is_dequantize, _is_quantize, MoveLeadingAuxiliaryOperatorIntoSeparateQDQClusterPass, run, MoveTrailingAuxiliaryOperatorIntoSeparateQDQClusterPass. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `insert_qdq_pair_after_node` (L36), `_is_dequantize` (L63), `_is_quantize` (L71), `MoveLeadingAuxiliaryOperatorIntoSeparateQDQClusterPass` (L79), `run` (L140), `MoveTrailingAuxiliaryOperatorIntoSeparateQDQClusterPass` (L186), `run` (L256). |
| [`backends/nxp/edge_passes/neutron_edge_pass.py#L17`](../../../../OSS/executorch/backends/nxp/edge_passes/neutron_edge_pass.py#L17) | Abstract parent class for pre-processing passes on the edge dialect level. **Symbols:** `NeutronEdgePass` (L17), `call` (L20), `run` (L48), `recompile_module` (L52). |
| [`backends/nxp/edge_passes/neutron_edge_pass_manager.py#L23`](../../../../OSS/executorch/backends/nxp/edge_passes/neutron_edge_pass_manager.py#L23) | Python module: NeutronEdgePassManager, __init__. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `NeutronEdgePassManager` (L23), `__init__` (L25). |
| [`backends/nxp/edge_passes/remove_additional_quantize_dequantize_nodes_pass.py#L25`](../../../../OSS/executorch/backends/nxp/edge_passes/remove_additional_quantize_dequantize_nodes_pass.py#L25) | After delegation of partitions, there may be additional dequantize quantize nodes for QDQ clusters that were **Symbols:** `RemoveAdditionalQDQClustersPass` (L25), `run` (L59). |
| [`backends/nxp/edge_passes/remove_as_strided_copy_nodes.py#L14`](../../../../OSS/executorch/backends/nxp/edge_passes/remove_as_strided_copy_nodes.py#L14) | Python module: RemoveUselessAsStridedCopyNodes, __init__, gen_pattern_as_strided_copy, _fold_as_strided_copy, run. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `RemoveUselessAsStridedCopyNodes` (L14), `__init__` (L15), `gen_pattern_as_strided_copy` (L18), `_fold_as_strided_copy` (L43), `run` (L60). |
| [`backends/nxp/edge_passes/remove_io_quant_ops_pass.py#L18`](../../../../OSS/executorch/backends/nxp/edge_passes/remove_io_quant_ops_pass.py#L18) | Python module: RemoveIOQuantOpsPass, __init__, _get_quantizable_input_indices, _get_quantizable_output_indices, call. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `RemoveIOQuantOpsPass` (L18), `__init__` (L20), `_get_quantizable_input_indices` (L24), `_get_quantizable_output_indices` (L50), `call` (L69). |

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
