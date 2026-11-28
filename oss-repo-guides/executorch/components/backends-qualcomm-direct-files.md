# Backends / Qualcomm Direct Files

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `backends/qualcomm` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/qualcomm/.coveragerc#L1`](../../../../OSS/executorch/backends/qualcomm/.coveragerc#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/BUCK#L1`](../../../../OSS/executorch/backends/qualcomm/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/qualcomm/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/README.md#L86`](../../../../OSS/executorch/backends/qualcomm/README.md#L86) | The supported Qualcomm SoCs are detailed in `QcomChipset`. Please navigate to [qc_schema.py](serialization/qc_schema.py). **Symbols:** `IndexPut` (L86), `LayerNorm` (L90), `__init__` (L91), `forward` (L95), `LeakyReLUDefault` (L99), `TestQNNQuantizedOperator` (L104), `test_qnn_backend_interpolate_nearest_2d` (L105), `test_qnn_backend_layer_norm` (L109). |
| [`backends/qualcomm/__init__.py#L1`](../../../../OSS/executorch/backends/qualcomm/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/qualcomm/export_utils.py#L83`](../../../../OSS/executorch/backends/qualcomm/export_utils.py#L83) | A configuration used as input to QNN ExecuTorch’s lowering API. **Symbols:** `QnnConfig` (L83), `__post_init__` (L140), `load_config` (L190), `_parse_skip_delegation_node` (L213), `get_lpai_device_lib_dir` (L230), `DeviceBridge` (L261), `__init__` (L269), `join_path` (L273). |
| [`backends/qualcomm/qnn_preprocess.py#L47`](../../../../OSS/executorch/backends/qualcomm/qnn_preprocess.py#L47) | Fail here if QNN's graph I/O will not line up with the delegate signature. **Symbols:** `_check_io_binding` (L47), `QnnBackend` (L91), `_build_op_wrappers` (L93), `preprocess` (L156), `_populate_delegate_mapping` (L208), `_get_compile_func` (L227), `compile_func` (L228), `_get_compile_func_fcb` (L243). |
| [`backends/qualcomm/requirements.txt#L1`](../../../../OSS/executorch/backends/qualcomm/requirements.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/qualcomm/setup.md#L1`](../../../../OSS/executorch/backends/qualcomm/setup.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`backends/qualcomm/targets.bzl#L23`](../../../../OSS/executorch/backends/qualcomm/targets.bzl#L23) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `generate_schema_header` (L23), `define_common_targets` (L49). |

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
