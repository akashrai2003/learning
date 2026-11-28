# Examples / Systemone

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `examples/systemone` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/systemone/README.md#L1`](../../../../OSS/executorch/examples/systemone/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/systemone/api.h#L22`](../../../../OSS/executorch/examples/systemone/api.h#L22) | C/C++/CUDA implementation or interface: Choice, NoulOutcome, Noul, Score, ChoiceAnswer, NoulAnswer. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Choice` (L22), `NoulOutcome` (L27), `Noul` (L32), `Score` (L37), `ChoiceAnswer` (L45), `NoulAnswer` (L51), `ScoreAnswer` (L55), `SystemOne` (L65). |
| [`examples/systemone/kev/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/systemone/kev/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/systemone/kev/README.md#L1`](../../../../OSS/executorch/examples/systemone/kev/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/systemone/kev/benchmark.cpp#L1`](../../../../OSS/executorch/examples/systemone/kev/benchmark.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/systemone/kev/export.py#L25`](../../../../OSS/executorch/examples/systemone/kev/export.py#L25) | Python module: export_model, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `export_model` (L25), `main` (L122). |
| [`examples/systemone/kev/kev.cpp#L123`](../../../../OSS/executorch/examples/systemone/kev/kev.cpp#L123) | C/C++/CUDA implementation or interface: Row. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Row` (L123). |
| [`examples/systemone/kev/kev.h#L21`](../../../../OSS/executorch/examples/systemone/kev/kev.h#L21) | C/C++/CUDA implementation or interface: Tokenizer, Tokenizer, Kev, Kev, Prefix, Prefix. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Tokenizer` (L21), `Tokenizer` (L21), `Kev` (L28), `Kev` (L28), `Prefix` (L31), `Prefix` (L31), `Kev` (L52), `Kev` (L52). |
| [`examples/systemone/kev/main.cpp#L1`](../../../../OSS/executorch/examples/systemone/kev/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/systemone/kev/model.py#L13`](../../../../OSS/executorch/examples/systemone/kev/model.py#L13) | Qwen3.5 prefill with explicit convolution, DeltaNet, and attention state. **Symbols:** `Backbone` (L13), `__init__` (L16), `_linear_attention` (L35), `_full_attention` (L89), `forward` (L122), `Prefill` (L163), `__init__` (L164), `forward` (L168). |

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
