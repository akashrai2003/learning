# Examples / Models / Voxtral Realtime

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 12

## Component responsibility

This study unit covers `examples/models/voxtral_realtime` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/voxtral_realtime/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/voxtral_realtime/CMakePresets.json#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/voxtral_realtime/README.md#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/README.md#L1) | USE_CPP=1 TORCHAO_BUILD_EXPERIMENTAL_MPS=1 pip install . --no-build-isolation |
| [`examples/models/voxtral_realtime/__init__.py#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/voxtral_realtime/export_voxtral_rt.py#L58`](../../../../OSS/executorch/examples/models/voxtral_realtime/export_voxtral_rt.py#L58) | Export Voxtral-Mini-4B-Realtime-2602 to ExecuTorch. **Symbols:** `AudioEncoderExport` (L58), `__init__` (L61), `forward` (L67), `TextDecoderExport` (L76), `__init__` (L79), `forward` (L84), `TokenEmbeddingExport` (L90), `__init__` (L93). |
| [`examples/models/voxtral_realtime/main.cpp#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/voxtral_realtime/model.md#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/model.md#L1) | mask = torch.where(valid, 0.0, float("-inf")) |
| [`examples/models/voxtral_realtime/model.py#L27`](../../../../OSS/executorch/examples/models/voxtral_realtime/model.py#L27) | Voxtral-Mini-4B-Realtime-2602 eager model for ExecuTorch. **Symbols:** `VoxtralRealtimeConfig` (L27), `from_params_json` (L57), `RMSNorm` (L92), `__init__` (L93), `forward` (L99), `precompute_freqs_cis` (L103), `apply_rotary_emb` (L112), `CausalConv1d` (L142). |
| [`examples/models/voxtral_realtime/run_rocm_e2e.sh#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/run_rocm_e2e.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/voxtral_realtime/tests/test_ring_kv_cache.py#L20`](../../../../OSS/executorch/examples/models/voxtral_realtime/tests/test_ring_kv_cache.py#L20) | Test/support file: StandardRingKVCacheTest, test_additive_mask_uses_finite_negative_values, test_bool_mask_keeps_bool_dtype. Read the fixture, assertion and implementation contract together. **Symbols:** `StandardRingKVCacheTest` (L20), `test_additive_mask_uses_finite_negative_values` (L21), `test_bool_mask_keeps_bool_dtype` (L33). |
| [`examples/models/voxtral_realtime/voxtral_realtime_runner.cpp#L1`](../../../../OSS/executorch/examples/models/voxtral_realtime/voxtral_realtime_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/voxtral_realtime/voxtral_realtime_runner.h#L28`](../../../../OSS/executorch/examples/models/voxtral_realtime/voxtral_realtime_runner.h#L28) | C/C++/CUDA implementation or interface: OfflineTranscribeConfig, StreamingTranscribeConfig, StreamingSession, StreamingSession, VoxtralRealtimeRunner, VoxtralRealtimeRunner. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `OfflineTranscribeConfig` (L28), `StreamingTranscribeConfig` (L33), `StreamingSession` (L39), `StreamingSession` (L39), `VoxtralRealtimeRunner` (L41), `VoxtralRealtimeRunner` (L41), `StreamingSession` (L131), `StreamingSession` (L131). |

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

**Coverage ledger:** 12 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
