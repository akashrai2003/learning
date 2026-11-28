# Examples / Models / Parakeet

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 18

## Component responsibility

This study unit covers `examples/models/parakeet` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/parakeet/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/parakeet/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/parakeet/CMakePresets.json#L1`](../../../../OSS/executorch/examples/models/parakeet/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/parakeet/README.md#L1`](../../../../OSS/executorch/examples/models/parakeet/README.md#L1) | sudo apt-get update |
| [`examples/models/parakeet/benchmark.ps1#L1`](../../../../OSS/executorch/examples/models/parakeet/benchmark.ps1#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/parakeet/export_parakeet_tdt.py#L22`](../../../../OSS/executorch/examples/models/parakeet/export_parakeet_tdt.py#L22) | Export nvidia/parakeet-tdt-0.6b-v3 components to ExecuTorch. **Symbols:** `load_audio` (L22), `greedy_decode_eager` (L37), `EncoderWithProjection` (L48), `__init__` (L51), `forward` (L56), `DecoderStep` (L68), `__init__` (L71), `forward` (L78). |
| [`examples/models/parakeet/install_requirements.txt#L1`](../../../../OSS/executorch/examples/models/parakeet/install_requirements.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/parakeet/main.cpp#L1`](../../../../OSS/executorch/examples/models/parakeet/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/parakeet/parakeet_helper.cpp#L1`](../../../../OSS/executorch/examples/models/parakeet/parakeet_helper.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/parakeet/parakeet_helper_protocol.cpp#L1`](../../../../OSS/executorch/examples/models/parakeet/parakeet_helper_protocol.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/parakeet/parakeet_helper_protocol.h#L21`](../../../../OSS/executorch/examples/models/parakeet/parakeet_helper_protocol.h#L21) | C/C++/CUDA implementation or interface: AudioDescriptor, TranscribeRequest, Request, Type. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `AudioDescriptor` (L21), `TranscribeRequest` (L28), `Request` (L34), `Type` (L35). |
| [`examples/models/parakeet/parakeet_transcriber.cpp#L53`](../../../../OSS/executorch/examples/models/parakeet/parakeet_transcriber.cpp#L53) | C/C++/CUDA implementation or interface: MethodTiming, DecodeLoopProfile. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `MethodTiming` (L53), `DecodeLoopProfile` (L73). |
| [`examples/models/parakeet/parakeet_transcriber.h#L28`](../../../../OSS/executorch/examples/models/parakeet/parakeet_transcriber.h#L28) | C/C++/CUDA implementation or interface: TimestampOutputMode, TranscribeConfig, TranscribeResult, ParakeetTranscriber, ParakeetTranscriber. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TimestampOutputMode` (L28), `TranscribeConfig` (L40), `TranscribeResult` (L45), `ParakeetTranscriber` (L57), `ParakeetTranscriber` (L57). |
| [`examples/models/parakeet/quantize.py#L1`](../../../../OSS/executorch/examples/models/parakeet/quantize.py#L1) | Quantization utilities for Parakeet model export. |
| [`examples/models/parakeet/timestamp_utils.cpp#L1`](../../../../OSS/executorch/examples/models/parakeet/timestamp_utils.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/parakeet/timestamp_utils.h#L1`](../../../../OSS/executorch/examples/models/parakeet/timestamp_utils.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/parakeet/tokenizer_utils.cpp#L1`](../../../../OSS/executorch/examples/models/parakeet/tokenizer_utils.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/parakeet/tokenizer_utils.h#L1`](../../../../OSS/executorch/examples/models/parakeet/tokenizer_utils.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/parakeet/types.h#L14`](../../../../OSS/executorch/examples/models/parakeet/types.h#L14) | C/C++/CUDA implementation or interface: TokenWithTextInfo, TextWithOffsets. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TokenWithTextInfo` (L14), `TextWithOffsets` (L24). |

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
