# Examples / Models / Nemotron3 Diarization

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 8

## Component responsibility

This study unit covers `examples/models/nemotron3_diarization` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/nemotron3_diarization/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/nemotron3_diarization/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/nemotron3_diarization/CMakePresets.json#L1`](../../../../OSS/executorch/examples/models/nemotron3_diarization/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/nemotron3_diarization/README.md#L1`](../../../../OSS/executorch/examples/models/nemotron3_diarization/README.md#L1) | python -m pip install git+https://github.com/huggingface/transformers "librosa>=0.10" |
| [`examples/models/nemotron3_diarization/__init__.py#L1`](../../../../OSS/executorch/examples/models/nemotron3_diarization/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/nemotron3_diarization/export_nemotron.py#L30`](../../../../OSS/executorch/examples/models/nemotron3_diarization/export_nemotron.py#L30) | Export the Transformers Nemotron 3 Diarization model to ExecuTorch. **Symbols:** `Preprocessor` (L30), `__init__` (L33), `forward` (L37), `PreEncode` (L51), `__init__` (L54), `forward` (L59), `Encode` (L63), `__init__` (L66). |
| [`examples/models/nemotron3_diarization/main.cpp#L93`](../../../../OSS/executorch/examples/models/nemotron3_diarization/main.cpp#L93) | C/C++/CUDA implementation or interface: Segment. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Segment` (L93). |
| [`examples/models/nemotron3_diarization/runner.cpp#L1`](../../../../OSS/executorch/examples/models/nemotron3_diarization/runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/nemotron3_diarization/runner.h#L19`](../../../../OSS/executorch/examples/models/nemotron3_diarization/runner.h#L19) | C/C++/CUDA implementation or interface: StreamingConfig, Runner, Runner. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `StreamingConfig` (L19), `Runner` (L28), `Runner` (L28). |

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

**Coverage ledger:** 8 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
