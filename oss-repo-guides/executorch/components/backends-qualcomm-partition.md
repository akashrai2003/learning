# Backends / Qualcomm / Partition

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 5

## Component responsibility

This study unit covers `backends/qualcomm/partition` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

### Partition selection decides where each graph region executes

[`QnnPartitioner`](../../../../OSS/executorch/backends/qualcomm/partition/qnn_partitioner.py#L249-L360) is the host-side policy boundary. It inspects Edge nodes and returns tagged partitions with QNN delegation specs and compile options. Supported-op checks incorporate node patterns and backend capabilities; some QNN custom ops need to survive decomposition, so their ops-to-not-decompose contract must be used before the generic graph rewrite pipeline.

The partition output is consumed by EXIR backend lowering: subgraphs are fused, passed to [`QnnBackend.preprocess`](../../../../OSS/executorch/backends/qualcomm/qnn_preprocess.py#L91-L190), compiled to QNN context/binary data, then replaced by delegate-call nodes. The returned compile specs and data are serialized into the program. Unpartitioned nodes run through portable/other registered kernels. Partitioning is therefore an execution placement decision, and the leftover graph still must be a legal Edge/ExecuTorch graph.

Build a partition notebook for one model: list candidate operators, each support predicate, why a node is accepted/rejected, partition boundaries, tensor layout/dtype at each boundary, compile specs, and the fallback operator. Then compare the emitted graph with target logs or ETDump to prove which regions actually ran on HTP/GPU/CPU. A host partition test cannot establish device support or numerical accuracy.

Read alongside the [QNN quantizer](backends-qualcomm-quantizer.md), [preprocess/compiler](backends-qualcomm-aot.md), [runtime](backends-qualcomm-runtime.md) and the EXIR [backend bridge](exir-backend.md). For a safe contribution, extend one supported pattern, a focused graph test, and hardware parity coverage where the device-dependent claim requires it.

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/qualcomm/partition/BUCK#L1`](../../../../OSS/executorch/backends/qualcomm/partition/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/partition/common_defs.py#L1`](../../../../OSS/executorch/backends/qualcomm/partition/common_defs.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/qualcomm/partition/qnn_partitioner.py#L83`](../../../../OSS/executorch/backends/qualcomm/partition/qnn_partitioner.py#L83) | QnnPartitioner identifies subgraphs that can be lowered to QNN backend, by tagging nodes for delegation, **Symbols:** `QnnOperatorSupport` (L83), `__init__` (L84), `_passes_backend_capability_checks` (L135), `is_node_supported` (L165), `QnnPartitioner` (L249), `__init__` (L255), `generate_partitions` (L282), `_drop_orphaned_parameter_dequants` (L305). |
| [`backends/qualcomm/partition/targets.bzl#L4`](../../../../OSS/executorch/backends/qualcomm/partition/targets.bzl#L4) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L4). |
| [`backends/qualcomm/partition/utils.py#L30`](../../../../OSS/executorch/backends/qualcomm/partition/utils.py#L30) | Proxy for the VTCM (TCM) working set of a single convolution, in bytes: **Symbols:** `generate_qnn_executorch_option` (L30), `estimate_conv_vtcm_working_set` (L49), `warn_if_dilated_conv_may_not_fit_vtcm` (L77), `has_unsupported_dtype` (L149), `_produces_unsupported_dtype` (L162), `_unsupported_dtypes_are_quantized` (L169), `has_data_dependent_shape` (L187), `must_stay_on_cpu` (L202). |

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
