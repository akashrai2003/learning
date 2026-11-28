# Examples / Qualcomm / Util Scripts

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `examples/qualcomm/util_scripts` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/qualcomm/util_scripts/README.md#L1`](../../../../OSS/executorch/examples/qualcomm/util_scripts/README.md#L1) | This section describes how to generate an ET record for a .pte program using the provided script. |
| [`examples/qualcomm/util_scripts/cli.py#L70`](../../../../OSS/executorch/examples/qualcomm/util_scripts/cli.py#L70) | Python module: get_logger, get_io_info, fill_tensor_info, get_input_list_description, InputListParser, __init__. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_logger` (L70), `get_io_info` (L85), `fill_tensor_info` (L91), `get_input_list_description` (L153), `InputListParser` (L167), `__init__` (L168), `__iter__` (L171), `quantize` (L187). |
| [`examples/qualcomm/util_scripts/fcb.py#L30`](../../../../OSS/executorch/examples/qualcomm/util_scripts/fcb.py#L30) | Export and optionally run Flexible Context Binary examples. **Symbols:** `get_device_soc_model` (L30), `get_devices` (L43), `make_compiler_specs` (L53), `export_fcb` (L72), `make_device` (L85), `quantize_model` (L104), `run_resnet50` (L119), `TwoConvs` (L197). |
| [`examples/qualcomm/util_scripts/gen_etrecord.py#L32`](../../../../OSS/executorch/examples/qualcomm/util_scripts/gen_etrecord.py#L32) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L32). |
| [`examples/qualcomm/util_scripts/htp_profiling_on_device_op_trace_offline.py#L38`](../../../../OSS/executorch/examples/qualcomm/util_scripts/htp_profiling_on_device_op_trace_offline.py#L38) | HTP profiling demo — on-device OpTrace with offline_prepare. **Symbols:** `main` (L38). |
| [`examples/qualcomm/util_scripts/htp_profiling_on_device_op_trace_online.py#L38`](../../../../OSS/executorch/examples/qualcomm/util_scripts/htp_profiling_on_device_op_trace_online.py#L38) | HTP profiling demo — on-device OpTrace with online_prepare. **Symbols:** `main` (L38). |
| [`examples/qualcomm/util_scripts/htp_profiling_on_host_hextimate.py#L33`](../../../../OSS/executorch/examples/qualcomm/util_scripts/htp_profiling_on_host_hextimate.py#L33) | HTP profiling demo — Hextimate on host. **Symbols:** `main` (L33). |
| [`examples/qualcomm/util_scripts/qnn_intermediate_debugger_demo.py#L45`](../../../../OSS/executorch/examples/qualcomm/util_scripts/qnn_intermediate_debugger_demo.py#L45) | Python module: main, validate_intermediate_tensor. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L45), `validate_intermediate_tensor` (L94). |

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
