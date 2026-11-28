# Extension / Llm / Apple

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 14

## Component responsibility

This study unit covers `extension/llm/apple` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/llm/apple/BUCK#L1`](../../../../OSS/executorch/extension/llm/apple/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/apple/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/llm/apple/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLM.h#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLM.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMConfig.h#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMConfig.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMConfig.mm#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMConfig.mm#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMError.h#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMError.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMError.m#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMError.m#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMMultimodalRunner.h#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMMultimodalRunner.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMMultimodalRunner.mm#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMMultimodalRunner.mm#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMTextRunner.h#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMTextRunner.h#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMTextRunner.mm#L1`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/Exported/ExecuTorchLLMTextRunner.mm#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/apple/ExecuTorchLLM/__tests__/MultimodalRunnerTest.swift#L100`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/__tests__/MultimodalRunnerTest.swift#L100) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `MultimodalRunnerTest` (L100). |
| [`extension/llm/apple/ExecuTorchLLM/__tests__/TextRunnerTest.swift#L38`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/__tests__/TextRunnerTest.swift#L38) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `TextRunnerTest` (L38). |
| [`extension/llm/apple/ExecuTorchLLM/__tests__/resources/IMG_0005.jpg`](../../../../OSS/executorch/extension/llm/apple/ExecuTorchLLM/__tests__/resources/IMG_0005.jpg) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |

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

**Coverage ledger:** 14 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
