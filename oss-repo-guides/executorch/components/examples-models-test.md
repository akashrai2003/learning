# Examples / Models / Test

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 4

## Component responsibility

This study unit covers `examples/models/test` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/test/__init__.py`](../../../../OSS/executorch/examples/models/test/__init__.py) | Empty marker/namespace file; its package boundary is represented by neighboring source modules. |
| [`examples/models/test/test_export.py#L20`](../../../../OSS/executorch/examples/models/test/test_export.py#L20) | Test/support file: ExportTest, collect_executorch_and_eager_outputs, validate_tensor_allclose, test_mv3_export_to_executorch, test_mv2_export_to_executorch. Read the fixture, assertion and implementation contract together. **Symbols:** `ExportTest` (L20), `collect_executorch_and_eager_outputs` (L21), `validate_tensor_allclose` (L46), `test_mv3_export_to_executorch` (L71), `test_mv2_export_to_executorch` (L83), `test_vit_export_to_executorch` (L92), `test_w2l_export_to_executorch` (L104), `test_ic3_export_to_executorch` (L113). |
| [`examples/models/test/test_streaming_wakeword.py#L18`](../../../../OSS/executorch/examples/models/test/test_streaming_wakeword.py#L18) | Test/support file: model, test_matches_full_windows, test_reset_replay_and_independent_streams, test_factory_returns_probabilities, test_rejects_multi_frame_input. Read the fixture, assertion and implementation contract together. **Symbols:** `model` (L18), `test_matches_full_windows` (L31), `test_reset_replay_and_independent_streams` (L57), `test_factory_returns_probabilities` (L76), `test_rejects_multi_frame_input` (L86). |
| [`examples/models/test/test_streaming_wakeword_export.py#L18`](../../../../OSS/executorch/examples/models/test/test_streaming_wakeword_export.py#L18) | Test/support file: model, test_stream_and_reload, test_independent_programs. Read the fixture, assertion and implementation contract together. **Symbols:** `model` (L18), `test_stream_and_reload` (L31), `test_independent_programs` (L50). |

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

**Coverage ledger:** 4 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
