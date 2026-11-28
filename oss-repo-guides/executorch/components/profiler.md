# Profiler

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 5

## Component responsibility

This study unit covers `profiler` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`profiler/BUCK#L1`](../../../../OSS/executorch/profiler/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`profiler/parse_profiler_results.py#L34`](../../../../OSS/executorch/profiler/parse_profiler_results.py#L34) | Python module: TimeScale, ProfileData, ProfilerHeader, Allocator, MemAllocation, ProfileEvent. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `TimeScale` (L34), `ProfileData` (L44), `ProfilerHeader` (L53), `Allocator` (L65), `MemAllocation` (L71), `ProfileEvent` (L86), `ProfileEventFrameworkTax` (L96), `MemEvent` (L103). |
| [`profiler/profiler_results_cli.py#L19`](../../../../OSS/executorch/profiler/profiler_results_cli.py#L19) | Python module: main, invoke_main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L19), `invoke_main` (L44). |
| [`profiler/test/BUCK#L1`](../../../../OSS/executorch/profiler/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`profiler/test/test_profiler_e2e.py#L34`](../../../../OSS/executorch/profiler/test/test_profiler_e2e.py#L34) | Test/support file: Module, __init__, forward, TestCustomOps, setUpClass. Read the fixture, assertion and implementation contract together. **Symbols:** `Module` (L34), `__init__` (L35), `forward` (L40), `TestCustomOps` (L46), `setUpClass` (L48), `test_profiler_new_block` (L71), `test_profiler_expected_ops` (L89), `test_profile_framework_tax` (L98). |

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
