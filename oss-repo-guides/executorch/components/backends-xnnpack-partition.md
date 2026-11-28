# Backends / Xnnpack / Partition

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `backends/xnnpack/partition` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/xnnpack/partition/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/partition/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/partition/config/BUCK#L1`](../../../../OSS/executorch/backends/xnnpack/partition/config/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/xnnpack/partition/config/__init__.py#L1`](../../../../OSS/executorch/backends/xnnpack/partition/config/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/xnnpack/partition/config/gemm_configs.py#L54`](../../../../OSS/executorch/backends/xnnpack/partition/config/gemm_configs.py#L54) | Returns the nodes to partition with user for node to be a static param, or **Symbols:** `get_static_param_deps` (L54), `GEMMConfig` (L125), `__init__` (L134), `check_constraints` (L141), `get_node_and_deps` (L149), `get_original_aten` (L158), `_detect_precision` (L161), `_overwrite_precision` (L173). |
| [`backends/xnnpack/partition/config/generic_node_configs.py#L43`](../../../../OSS/executorch/backends/xnnpack/partition/config/generic_node_configs.py#L43) | A binary op whose rank < 4 constant operands are delegated with it, so **Symbols:** `_get_q_dq_quantization_params` (L43), `_q_dq_quantization_param_values_match` (L61), `_q_dq_quantization_params_match` (L99), `GenericNodePartitionerConfig` (L120), `__init__` (L121), `check_constraints` (L129), `get_node_and_deps` (L132), `BroadcastBinaryConfig` (L172). |
| [`backends/xnnpack/partition/config/node_configs.py#L27`](../../../../OSS/executorch/backends/xnnpack/partition/config/node_configs.py#L27) | Python module: BatchNormConfig, check_constraints, get_node_and_deps, supported_precision_types, MaxDimConfig, check_constraints. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `BatchNormConfig` (L27), `check_constraints` (L30), `get_node_and_deps` (L57), `supported_precision_types` (L77), `MaxDimConfig` (L81), `check_constraints` (L84), `get_node_and_deps` (L112), `get_original_aten` (L119). |
| [`backends/xnnpack/partition/config/quant_affine_configs.py#L17`](../../../../OSS/executorch/backends/xnnpack/partition/config/quant_affine_configs.py#L17) | Python module: QDQAffineConfigs, check_constraints, get_node_and_deps, supported_precision_types, QuantizeAffineConfig, get_original_aten. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `QDQAffineConfigs` (L17), `check_constraints` (L18), `get_node_and_deps` (L21), `supported_precision_types` (L28), `QuantizeAffineConfig` (L32), `get_original_aten` (L35), `DeQuantizeAffineConfig` (L41), `get_original_aten` (L44). |
| [`backends/xnnpack/partition/config/xnnpack_config.py#L32`](../../../../OSS/executorch/backends/xnnpack/partition/config/xnnpack_config.py#L32) | Base partitioner config for XNNPACK Partitioner Configs. Base wrapper class **Symbols:** `ConfigPrecisionType` (L32), `_input_and_output_values` (L38), `XNNPartitionerConfig` (L45), `__init__` (L60), `get_partition` (L73), `get_original_aten` (L111), `supported_precision_types` (L116), `get_node_and_deps` (L123). |
| [`backends/xnnpack/partition/graphs/bilinear_2d.py#L17`](../../../../OSS/executorch/backends/xnnpack/partition/graphs/bilinear_2d.py#L17) | Python module: _get_bilinear_2d_graphs, bilinear2d, __init__, forward, get_graphs, get_graphs_dict. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_get_bilinear_2d_graphs` (L17), `bilinear2d` (L18), `__init__` (L19), `forward` (L23), `get_graphs` (L50), `get_graphs_dict` (L54). |
| [`backends/xnnpack/partition/graphs/sdpa.py#L18`](../../../../OSS/executorch/backends/xnnpack/partition/graphs/sdpa.py#L18) | Returns a list of SDPA graphs. **Symbols:** `get_graphs` (L18), `SDPA` (L23), `__init__` (L24), `forward` (L30). |
| [`backends/xnnpack/partition/xnnpack_partitioner.py#L30`](../../../../OSS/executorch/backends/xnnpack/partition/xnnpack_partitioner.py#L30) | Python module: XnnpackPartitioner, __init__, _check_if_called_from_to_backend, partition, generate_partitions, generate_per_op_partitions. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `XnnpackPartitioner` (L30), `__init__` (L31), `_check_if_called_from_to_backend` (L68), `partition` (L86), `generate_partitions` (L99), `generate_per_op_partitions` (L110), `XnnpackDynamicallyQuantizedPartitioner` (L146), `__init__` (L147). |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
