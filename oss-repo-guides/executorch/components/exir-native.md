# Exir / Native

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `exir/native` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/native/BUCK#L1`](../../../../OSS/executorch/exir/native/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/native/__init__.py#L1`](../../../../OSS/executorch/exir/native/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`exir/native/native.py#L62`](../../../../OSS/executorch/exir/native/native.py#L62) | Direct native lowering. **Symbols:** `NativeProgramManager` (L62), `__init__` (L77), `methods` (L89), `save` (L93), `_check_delegate_outputs` (L105), `_check_delegate_contract` (L153), `_mutable_data_keys` (L243), `_delegate_info` (L257). |
| [`exir/native/test/BUCK#L1`](../../../../OSS/executorch/exir/native/test/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`exir/native/test/__init__.py`](../../../../OSS/executorch/exir/native/test/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`exir/native/test/test_native.py#L61`](../../../../OSS/executorch/exir/native/test/test_native.py#L61) | Test/support file: _canonical_graph, _safetensors_keys, _to_native_retraced_as, run, ToNativeEquivalenceTest. Read the fixture, assertion and implementation contract together. **Symbols:** `_canonical_graph` (L61), `_safetensors_keys` (L66), `_to_native_retraced_as` (L72), `run` (L79), `ToNativeEquivalenceTest` (L86), `_test_equivalence` (L87), `test_linear` (L187), `test_mlp` (L193). |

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
