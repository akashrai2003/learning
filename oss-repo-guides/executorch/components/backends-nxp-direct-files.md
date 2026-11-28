# Backends / Nxp Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `backends/nxp` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/nxp/BUCK#L1`](../../../../OSS/executorch/backends/nxp/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/nxp/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/nxp/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/nxp/README.md#L1`](../../../../OSS/executorch/backends/nxp/README.md#L1) | At this moment following eIQ® Neutron NPU variants and NXP platforms are supported by the NXP eIQ Neutron Backend: |
| [`backends/nxp/__init__.py`](../../../../OSS/executorch/backends/nxp/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/nxp/neutron_node_extraction.py#L16`](../../../../OSS/executorch/backends/nxp/neutron_node_extraction.py#L16) | Extract the payload (microcode, weights, kernels) from the Neutron Node in the given TFLite model. **Symbols:** `NeutronNodeArtifacts` (L16), `extract_artifacts_from_neutron_node` (L27). |
| [`backends/nxp/neutron_partitioner.py#L52`](../../../../OSS/executorch/backends/nxp/neutron_partitioner.py#L52) | Implementation of the Quantize - Dequantize clustering. **Symbols:** `QDQClusterRecognizer` (L52), `QDQCluster` (L66), `__init__` (L93), `is_quant_node` (L97), `is_dequant_node` (L101), `is_auxiliary_node` (L105), `get_qdq_cluster_input_part` (L108), `get_qdq_cluster_output_part` (L136). |
| [`backends/nxp/nxp_backend.py#L59`](../../../../OSS/executorch/backends/nxp/nxp_backend.py#L59) | Python module: NeutronCompileSpecBuilder, __init__, _replace_colons, neutron_compile_spec, build, generate_neutron_compile_spec. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `NeutronCompileSpecBuilder` (L59), `__init__` (L62), `_replace_colons` (L73), `neutron_compile_spec` (L79), `build` (L130), `generate_neutron_compile_spec` (L165), `capture_fd_output` (L193), `NeutronBackend` (L217). |
| [`backends/nxp/requirements-eiq.txt#L1`](../../../../OSS/executorch/backends/nxp/requirements-eiq.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/nxp/requirements-tests-pypi.txt#L1`](../../../../OSS/executorch/backends/nxp/requirements-tests-pypi.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/nxp/run_unittests.sh#L1`](../../../../OSS/executorch/backends/nxp/run_unittests.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |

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

**Coverage ledger:** 10 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
