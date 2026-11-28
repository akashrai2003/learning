# Extension / Pytree

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 18

## Component responsibility

This study unit covers `extension/pytree` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/pytree/BUCK#L1`](../../../../OSS/executorch/extension/pytree/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/pytree/__init__.py#L1`](../../../../OSS/executorch/extension/pytree/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`extension/pytree/aten_util/BUCK#L1`](../../../../OSS/executorch/extension/pytree/aten_util/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/pytree/aten_util/ivalue_util.cpp#L1`](../../../../OSS/executorch/extension/pytree/aten_util/ivalue_util.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/pytree/aten_util/ivalue_util.h#L1`](../../../../OSS/executorch/extension/pytree/aten_util/ivalue_util.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/pytree/aten_util/targets.bzl#L3`](../../../../OSS/executorch/extension/pytree/aten_util/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/pytree/aten_util/test/BUCK#L1`](../../../../OSS/executorch/extension/pytree/aten_util/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/pytree/aten_util/test/ivalue_util_test.cpp#L24`](../../../../OSS/executorch/extension/pytree/aten_util/test/ivalue_util_test.cpp#L24) | Test/support file: TestCase. Read the fixture, assertion and implementation contract together. **Symbols:** `TestCase` (L24). |
| [`extension/pytree/aten_util/test/targets.bzl#L3`](../../../../OSS/executorch/extension/pytree/aten_util/test/targets.bzl#L3) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L3). |
| [`extension/pytree/function_ref.h#L1`](../../../../OSS/executorch/extension/pytree/function_ref.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/pytree/pybindings.cpp#L24`](../../../../OSS/executorch/extension/pytree/pybindings.cpp#L24) | C/C++/CUDA implementation or interface: PyAux, PyTypeRegistry, PyTypeRegistry, PyTypeReg, PyTree, PyTree. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `PyAux` (L24), `PyTypeRegistry` (L29), `PyTypeRegistry` (L29), `PyTypeReg` (L31), `PyTree` (L91), `PyTree` (L91), `StackItem` (L333). |
| [`extension/pytree/pytree.h#L42`](../../../../OSS/executorch/extension/pytree/pytree.h#L42) | C/C++/CUDA implementation or interface: Kind, Key, Kind, Empty, ContainerHandle, Container. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Kind` (L42), `Key` (L47), `Kind` (L48), `Empty` (L87), `ContainerHandle` (L89), `Container` (L92), `ContainerHandle` (L120), `TreeSpecLeaf` (L273). |
| [`extension/pytree/targets.bzl#L3`](../../../../OSS/executorch/extension/pytree/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`extension/pytree/test/BUCK#L1`](../../../../OSS/executorch/extension/pytree/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/pytree/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/pytree/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/pytree/test/targets.bzl#L4`](../../../../OSS/executorch/extension/pytree/test/targets.bzl#L4) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L4). |
| [`extension/pytree/test/test.py#L25`](../../../../OSS/executorch/extension/pytree/test/test.py#L25) | Test/support file: _spec, _spec_str, _spec_str_dict, TestPytree, test. Read the fixture, assertion and implementation contract together. **Symbols:** `_spec` (L25), `_spec_str` (L33), `_spec_str_dict` (L48), `TestPytree` (L68), `test` (L69), `test_extract_nested_list` (L98), `test_extract_nested_dict` (L103), `test_extracted_scalar` (L108). |
| [`extension/pytree/test/test_pytree.cpp#L1`](../../../../OSS/executorch/extension/pytree/test/test_pytree.cpp#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |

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

**Coverage ledger:** 18 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
