# Exir / Capture

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 5

## Component responsibility

This study unit covers `exir/capture` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`exir/capture/BUCK#L1`](../../../../OSS/executorch/exir/capture/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`exir/capture/__init__.py#L1`](../../../../OSS/executorch/exir/capture/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`exir/capture/_capture.py#L64`](../../../../OSS/executorch/exir/capture/_capture.py#L64) | This is a legacy API that should be avoided. Prefer to use capture() instead. **Symbols:** `_capture_legacy_do_not_use` (L64), `patch_forward` (L144), `WrapperModule` (L163), `__init__` (L164), `capture` (L170), `graph_with_interpreter` (L276), `convert_to_fake` (L305), `_instantiate_missing_placeholder_val_with_real_inputs` (L381). |
| [`exir/capture/_config.py#L24`](../../../../OSS/executorch/exir/capture/_config.py#L24) | Python module: CaptureConfig, EdgeCompileConfig, ExecutorchBackendConfig. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `CaptureConfig` (L24), `EdgeCompileConfig` (L38), `ExecutorchBackendConfig` (L56). |
| [`exir/capture/_unlift.py#L19`](../../../../OSS/executorch/exir/capture/_unlift.py#L19) | Python module: _unlift, unlift_exported_program_lifted_states. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_unlift` (L19), `unlift_exported_program_lifted_states` (L106). |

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
