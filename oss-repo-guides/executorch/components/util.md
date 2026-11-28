# Util

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `util` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`util/BUCK#L1`](../../../../OSS/executorch/util/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`util/activation_memory_profiler.py#L24`](../../../../OSS/executorch/util/activation_memory_profiler.py#L24) | Get the module hierarchy of the given node. **Symbols:** `Allocation` (L24), `MemoryTimeline` (L35), `_get_module_hierarchy` (L39), `create_tensor_allocation_info` (L51), `_validate_memory_planning_is_done` (L100), `generate_memory_trace` (L111). |
| [`util/collect_env.py#L101`](../../../../OSS/executorch/util/collect_env.py#L101) | Return (return-code, stdout, stderr). **Symbols:** `run` (L101), `run_and_read_all` (L118), `run_and_parse_first_match` (L126), `run_and_return_first_line` (L137), `get_conda_packages` (L145), `get_gcc_version` (L160), `get_clang_version` (L164), `get_cmake_version` (L170). |
| [`util/cprofiler_flamegraph.md#L1`](../../../../OSS/executorch/util/cprofiler_flamegraph.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`util/python_profiler.py#L34`](../../../../OSS/executorch/util/python_profiler.py#L34) | Parses pstats data and populates viz.html template stored under templates dir. **Symbols:** `_from_pstat_to_static_html` (L34), `CProfilerFlameGraph` (L77), `__init__` (L78), `__enter__` (L85), `__exit__` (L89). |
| [`util/targets.bzl#L3`](../../../../OSS/executorch/util/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |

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

**Coverage ledger:** 6 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
