# Examples / Models / Pocket Tts

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `examples/models/pocket_tts` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/pocket_tts/NOTICE#L1`](../../../../OSS/executorch/examples/models/pocket_tts/NOTICE#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/pocket_tts/README.md#L1`](../../../../OSS/executorch/examples/models/pocket_tts/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/models/pocket_tts/export_pocket_tts.py#L56`](../../../../OSS/executorch/examples/models/pocket_tts/export_pocket_tts.py#L56) | Export Pocket TTS b6369a24 to one XNNPACK .pte with three methods. **Symbols:** `lower_pocket_tts` (L56), `export_pocket_tts` (L105), `main` (L153). |
| [`examples/models/pocket_tts/model.py#L27`](../../../../OSS/executorch/examples/models/pocket_tts/model.py#L27) | Pocket TTS b6369a24, using the streaming building blocks of Phonon. **Symbols:** `PocketConfig` (L27), `TimeVarianceNorm` (L37), `__init__` (L40), `forward` (L44), `PocketFlowNet` (L48), `__init__` (L49), `TextConditioner` (L56), `__init__` (L57). |
| [`examples/models/pocket_tts/run_pocket_tts.py#L23`](../../../../OSS/executorch/examples/models/pocket_tts/run_pocket_tts.py#L23) | Synthesize a short utterance with an exported Pocket TTS program. **Symbols:** `prepare_text` (L23), `PocketRunner` (L35), `__init__` (L36), `prefill` (L42), `synthesize` (L56), `main` (L108). |
| [`examples/models/pocket_tts/tests/test_pocket_tts.py#L37`](../../../../OSS/executorch/examples/models/pocket_tts/tests/test_pocket_tts.py#L37) | Test/support file: tiny_config, random_model, PocketTTSTest, test_time_condition_uses_sample_variance, test_checkpoint_is_strict_except_voice_encoder. Read the fixture, assertion and implementation contract together. **Symbols:** `tiny_config` (L37), `random_model` (L61), `PocketTTSTest` (L69), `test_time_condition_uses_sample_variance` (L70), `test_checkpoint_is_strict_except_voice_encoder` (L90), `test_streaming_programs_match_interleaved_reference` (L114), `test_xnnpack_program_runs_from_file` (L141), `test_quantized_xnnpack_prefill_decode_and_reset` (L187). |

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
