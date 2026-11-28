# Examples / Llm Manual

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `examples/llm_manual` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/llm_manual/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/llm_manual/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/llm_manual/README.md#L1`](../../../../OSS/executorch/examples/llm_manual/README.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`examples/llm_manual/basic_sampler.h#L14`](../../../../OSS/executorch/examples/llm_manual/basic_sampler.h#L14) | C/C++/CUDA implementation or interface: BasicSampler, BasicSampler. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BasicSampler` (L14), `BasicSampler` (L14). |
| [`examples/llm_manual/basic_tokenizer.h#L17`](../../../../OSS/executorch/examples/llm_manual/basic_tokenizer.h#L17) | C/C++/CUDA implementation or interface: BasicTokenizer, BasicTokenizer. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `BasicTokenizer` (L17), `BasicTokenizer` (L17). |
| [`examples/llm_manual/export_nanogpt.py#L1`](../../../../OSS/executorch/examples/llm_manual/export_nanogpt.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/llm_manual/main.cpp#L1`](../../../../OSS/executorch/examples/llm_manual/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |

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
