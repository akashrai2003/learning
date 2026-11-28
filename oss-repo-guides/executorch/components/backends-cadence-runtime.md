# Backends / Cadence / Runtime

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 9

## Component responsibility

This study unit covers `backends/cadence/runtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/cadence/runtime/BUCK#L1`](../../../../OSS/executorch/backends/cadence/runtime/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/runtime/__init__.py#L1`](../../../../OSS/executorch/backends/cadence/runtime/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`backends/cadence/runtime/et_pal.cpp#L53`](../../../../OSS/executorch/backends/cadence/runtime/et_pal.cpp#L53) | C/C++/CUDA implementation or interface: tms, timespec. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `tms` (L53), `timespec` (L79). |
| [`backends/cadence/runtime/etdump.py#L20`](../../../../OSS/executorch/backends/cadence/runtime/etdump.py#L20) | Python module: CadenceETDump, __init__, get_outputs, get_execute_event_block, should_include_event, print_summary. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `CadenceETDump` (L20), `__init__` (L21), `get_outputs` (L52), `get_execute_event_block` (L61), `should_include_event` (L67), `print_summary` (L78), `print_event_block` (L135), `dump_intermediate_tensors` (L140). |
| [`backends/cadence/runtime/executor.py#L33`](../../../../OSS/executorch/backends/cadence/runtime/executor.py#L33) | `subprocess.run(cmd, capture_output=True)` captures stdout/stderr and only **Symbols:** `_execute_subprocess` (L33), `execute` (L83), `Executor` (L102), `__init__` (L104), `__call__` (L116), `get_bash_command` (L139), `BundledProgramTestData` (L155), `BundledProgramManager` (L162). |
| [`backends/cadence/runtime/executor_main.sh#L1`](../../../../OSS/executorch/backends/cadence/runtime/executor_main.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/cadence/runtime/runtime.py#L32`](../../../../OSS/executorch/backends/cadence/runtime/runtime.py#L32) | Get the list of operators from a Program **Symbols:** `get_op_names` (L32), `run` (L54), `compare` (L91), `run_and_compare` (L134), `to_nd_array` (L155). |
| [`backends/cadence/runtime/targets.bzl#L3`](../../../../OSS/executorch/backends/cadence/runtime/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`backends/cadence/runtime/utils.py#L18`](../../../../OSS/executorch/backends/cadence/runtime/utils.py#L18) | Python module: distance, wrapper, rms, max_abs_diff, max_rel_diff, to_np_arr_fp64. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `distance` (L18), `wrapper` (L30), `rms` (L70), `max_abs_diff` (L75), `max_rel_diff` (L80), `to_np_arr_fp64` (L84), `normalized_rms` (L92). |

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

**Coverage ledger:** 9 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
