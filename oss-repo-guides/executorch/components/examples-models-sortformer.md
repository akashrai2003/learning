# Examples / Models / Sortformer

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `examples/models/sortformer` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/sortformer/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/sortformer/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/sortformer/CMakePresets.json#L1`](../../../../OSS/executorch/examples/models/sortformer/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/sortformer/README.md#L1`](../../../../OSS/executorch/examples/models/sortformer/README.md#L1) | pip install -r install_requirements.txt |
| [`examples/models/sortformer/export_sortformer.py#L27`](../../../../OSS/executorch/examples/models/sortformer/export_sortformer.py#L27) | Export streaming Sortformer diarizer components to ExecuTorch. **Symbols:** `PreprocessorWrapper` (L27), `__init__` (L34), `forward` (L38), `PreEncodeWrapper` (L46), `__init__` (L57), `forward` (L68), `EncodeWrapper` (L90), `__init__` (L101). |
| [`examples/models/sortformer/install_requirements.txt#L1`](../../../../OSS/executorch/examples/models/sortformer/install_requirements.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/sortformer/main.cpp#L1`](../../../../OSS/executorch/examples/models/sortformer/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/sortformer/model.md#L1`](../../../../OSS/executorch/examples/models/sortformer/model.md#L1) | model = SortformerEncLabelModel.from_pretrained("nvidia/diar_streaming_sortformer_4spk-v2") |
| [`examples/models/sortformer/sortformer_runner.cpp#L1`](../../../../OSS/executorch/examples/models/sortformer/sortformer_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/sortformer/sortformer_runner.h#L35`](../../../../OSS/executorch/examples/models/sortformer/sortformer_runner.h#L35) | C/C++/CUDA implementation or interface: StreamingConfig, Segment, SortformerRunner, SortformerRunner, Result. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `StreamingConfig` (L35), `Segment` (L46), `SortformerRunner` (L54), `SortformerRunner` (L54), `Result` (L60). |
| [`examples/models/sortformer/validate_pte.py#L21`](../../../../OSS/executorch/examples/models/sortformer/validate_pte.py#L21) | Validate sortformer .pte against NeMo reference diarize() on audio. **Symbols:** `main` (L21). |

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
