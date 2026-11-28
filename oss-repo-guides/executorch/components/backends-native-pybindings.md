# Backends / Native / Pybindings

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 7

## Component responsibility

This study unit covers `backends/native/pybindings` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`backends/native/pybindings/CMakeLists.txt#L1`](../../../../OSS/executorch/backends/native/pybindings/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`backends/native/pybindings/__init__.py#L14`](../../../../OSS/executorch/backends/native/pybindings/__init__.py#L14) | Return the installed Native SDK prefix for CMake consumers. **Symbols:** `cmake_prefix_path` (L14). |
| [`backends/native/pybindings/__main__.py#L13`](../../../../OSS/executorch/backends/native/pybindings/__main__.py#L13) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L13). |
| [`backends/native/pybindings/_native.pyi#L14`](../../../../OSS/executorch/backends/native/pybindings/_native.pyi#L14) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `TensorInfo` (L14), `shape` (L16), `dtype` (L18), `MethodInfo` (L20), `name` (L22), `inputs` (L24), `outputs` (L26), `Model` (L28). |
| [`backends/native/pybindings/py.typed`](../../../../OSS/executorch/backends/native/pybindings/py.typed) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`backends/native/pybindings/pybindings.cpp#L91`](../../../../OSS/executorch/backends/native/pybindings/pybindings.cpp#L91) | C/C++/CUDA implementation or interface: Session, Session. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Session` (L91), `Session` (L91). |
| [`backends/native/pybindings/test/test_bindings.py#L22`](../../../../OSS/executorch/backends/native/pybindings/test/test_bindings.py#L22) | Test/support file: BindingsTest, setUp, test_metadata_and_session_lifetime, test_output_ownership_and_strided_input, test_invalid_inputs_do_not_poison_session. Read the fixture, assertion and implementation contract together. **Symbols:** `BindingsTest` (L22), `setUp` (L23), `test_metadata_and_session_lifetime` (L30), `test_output_ownership_and_strided_input` (L41), `test_invalid_inputs_do_not_poison_session` (L52), `test_concurrent_calls_are_serialized` (L68), `test_invalid_engine` (L75), `test_missing_file` (L79). |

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

**Coverage ledger:** 7 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
