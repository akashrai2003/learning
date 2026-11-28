# Backends / Nxp / Quantizer

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 3

## Component responsibility

This study unit covers `backends/nxp/quantizer` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/nxp/quantizer/neutron_quantizer.py#L107`](../../../../OSS/executorch/backends/nxp/quantizer/neutron_quantizer.py#L107) | Returns whether node is quantizable float type, per `quantized_decomposed.quantize_per_tensor` torch **Symbols:** `_is_quantizable_node` (L107), `_dtype_safe_qspec` (L120), `NeutronAtenQuantizer` (L129), `__init__` (L130), `annotate` (L137), `annotate_inputs` (L178), `validate` (L211), `get_supported_operators` (L215). |
| [`backends/nxp/quantizer/patterns.py#L44`](../../../../OSS/executorch/backends/nxp/quantizer/patterns.py#L44) | Specifies indexes to args parameter of Node in node input annotation. **Symbols:** `NodeArgsIdx` (L44), `PartitionAnchors` (L60), `QuantizationPattern` (L96), `__init__` (L97), `partition_types` (L101), `get_anchors` (L108), `SharedSpecPattern` (L114), `partition_types` (L123). |
| [`backends/nxp/quantizer/utils.py#L47`](../../../../OSS/executorch/backends/nxp/quantizer/utils.py#L47) | Checks if each partition other than the last does not have any outside users. **Symbols:** `is_annotated` (L47), `no_outside_users` (L56), `get_bias_qparams` (L68), `get_bias_qparams_transp_conv` (L78), `get_aten_node_target_partitions` (L108), `make_partition` (L138), `_partitions_sequential` (L172), `find_sequential_partitions_aten` (L183). |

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
