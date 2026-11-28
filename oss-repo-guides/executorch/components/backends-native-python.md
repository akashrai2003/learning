# Backends / Native / Python

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `backends/native/python` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/native/python/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/native/python/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/python/README.md#L1`](../../../../OSS/executorch/backends/native/python/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`backends/native/python/executorch_native-config.cmake#L1`](../../../../OSS/executorch/backends/native/python/executorch_native-config.cmake#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/python/exports.map#L1`](../../../../OSS/executorch/backends/native/python/exports.map#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/python/pyproject.toml#L1`](../../../../OSS/executorch/backends/native/python/pyproject.toml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`backends/native/python/setup.py#L18`](../../../../OSS/executorch/backends/native/python/setup.py#L18) | Bridge Nova's legacy bdist_wheel command to the standalone PEP 517 build. **Symbols:** `NativeWheel` (L18), `run` (L19). |
| [`backends/native/python/tests/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/native/python/tests/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/native/python/tests/make_fixture.py#L15`](../../../../OSS/executorch/backends/native/python/tests/make_fixture.py#L15) | Test/support file: make_graph, main. Read the fixture, assertion and implementation contract together. **Symbols:** `make_graph` (L15), `main` (L53). |
| [`backends/native/python/tests/sdk_smoke.cpp#L1`](../../../../OSS/executorch/backends/native/python/tests/sdk_smoke.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`backends/native/python/wheel_version.py#L11`](../../../../OSS/executorch/backends/native/python/wheel_version.py#L11) | Python module: dynamic_metadata. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `dynamic_metadata` (L11). |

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
