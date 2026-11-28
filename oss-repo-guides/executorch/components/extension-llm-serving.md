# Extension / Llm / Serving

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 18

## Component responsibility

This study unit covers `extension/llm/serving` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/llm/serving/BUCK#L1`](../../../../OSS/executorch/extension/llm/serving/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/serving/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/llm/serving/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/llm/serving/detail/generation_bridge.h#L26`](../../../../OSS/executorch/extension/llm/serving/detail/generation_bridge.h#L26) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL, GenerationCompletion, GenerationRequest, GenerationBridge. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L26), `ET_EXPERIMENTAL` (L26), `GenerationCompletion` (L32), `GenerationRequest` (L43), `GenerationBridge` (L93). |
| [`extension/llm/serving/detail/prompt_preparer.h#L68`](../../../../OSS/executorch/extension/llm/serving/detail/prompt_preparer.h#L68) | C/C++/CUDA implementation or interface: TokenPreparedInput, TokenPreparedInput. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TokenPreparedInput` (L68), `TokenPreparedInput` (L68). |
| [`extension/llm/serving/detail/text_output.h#L24`](../../../../OSS/executorch/extension/llm/serving/detail/text_output.h#L24) | C/C++/CUDA implementation or interface: TextOutput, TextOutput. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TextOutput` (L24), `TextOutput` (L24). |
| [`extension/llm/serving/prompt_history.h#L29`](../../../../OSS/executorch/extension/llm/serving/prompt_history.h#L29) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L29). |
| [`extension/llm/serving/request_handle.h#L26`](../../../../OSS/executorch/extension/llm/serving/request_handle.h#L26) | C/C++/CUDA implementation or interface: ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ET_EXPERIMENTAL` (L26), `ET_EXPERIMENTAL` (L27), `ET_EXPERIMENTAL` (L32), `ET_EXPERIMENTAL` (L32). |
| [`extension/llm/serving/serving_runtime.cpp#L46`](../../../../OSS/executorch/extension/llm/serving/serving_runtime.cpp#L46) | C/C++/CUDA implementation or interface: TextRequest, RequestState, Delivery, ServingRuntime, Operation, Lifecycle. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `TextRequest` (L46), `RequestState` (L84), `Delivery` (L85), `ServingRuntime` (L223), `Operation` (L226), `Lifecycle` (L227), `SessionPhase` (L228), `Slot` (L230). |
| [`extension/llm/serving/serving_runtime.h#L30`](../../../../OSS/executorch/extension/llm/serving/serving_runtime.h#L30) | C/C++/CUDA implementation or interface: Tokenizer, Tokenizer, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Tokenizer` (L30), `Tokenizer` (L30), `ET_EXPERIMENTAL` (L41), `ET_EXPERIMENTAL` (L43), `ET_EXPERIMENTAL` (L114), `ET_EXPERIMENTAL` (L123), `ET_EXPERIMENTAL` (L123), `Impl` (L266). |
| [`extension/llm/serving/test/CMakeLists.txt#L1`](../../../../OSS/executorch/extension/llm/serving/test/CMakeLists.txt#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`extension/llm/serving/test/generation_bridge_test.cpp#L48`](../../../../OSS/executorch/extension/llm/serving/test/generation_bridge_test.cpp#L48) | Test/support file: Gate, Gate, Executor, Executor, PreparedExecutor. Read the fixture, assertion and implementation contract together. **Symbols:** `Gate` (L48), `Gate` (L48), `Executor` (L81), `Executor` (L81), `PreparedExecutor` (L134), `PreparedExecutor` (L134), `Events` (L159), `GenerationBridgeTest` (L212). |
| [`extension/llm/serving/test/prefix_reuse_test.cpp#L44`](../../../../OSS/executorch/extension/llm/serving/test/prefix_reuse_test.cpp#L44) | Test/support file: Gate, Gate, PausableScheduler, PausableScheduler, GatedSuffixInput. Read the fixture, assertion and implementation contract together. **Symbols:** `Gate` (L44), `Gate` (L44), `PausableScheduler` (L74), `PausableScheduler` (L74), `GatedSuffixInput` (L100), `GatedSuffixInput` (L100), `Tokenizer` (L132), `Tokenizer` (L132). |
| [`extension/llm/serving/test/prepared_input.h#L17`](../../../../OSS/executorch/extension/llm/serving/test/prepared_input.h#L17) | Test/support file: TestPreparedInput, TestPreparedInput. Read the fixture, assertion and implementation contract together. **Symbols:** `TestPreparedInput` (L17), `TestPreparedInput` (L17). |
| [`extension/llm/serving/test/prompt_preparer_test.cpp#L33`](../../../../OSS/executorch/extension/llm/serving/test/prompt_preparer_test.cpp#L33) | Test/support file: RecordingTokenizer, RecordingTokenizer, Backing. Read the fixture, assertion and implementation contract together. **Symbols:** `RecordingTokenizer` (L33), `RecordingTokenizer` (L33), `Backing` (L206). |
| [`extension/llm/serving/test/serving_runtime_test.cpp#L48`](../../../../OSS/executorch/extension/llm/serving/test/serving_runtime_test.cpp#L48) | Test/support file: Gate, Gate, LifecycleExecutor, LifecycleExecutor, ServingRuntimeTest. Read the fixture, assertion and implementation contract together. **Symbols:** `Gate` (L48), `Gate` (L48), `LifecycleExecutor` (L82), `LifecycleExecutor` (L82), `ServingRuntimeTest` (L149), `ServingRuntimeTest` (L149), `SmallCallbackState` (L199), `JoiningThreads` (L206). |
| [`extension/llm/serving/test/text_generation_test.cpp#L39`](../../../../OSS/executorch/extension/llm/serving/test/text_generation_test.cpp#L39) | Test/support file: Gate, Gate, Tokenizer, Tokenizer, Executor. Read the fixture, assertion and implementation contract together. **Symbols:** `Gate` (L39), `Gate` (L39), `Tokenizer` (L69), `Tokenizer` (L69), `Executor` (L115), `Executor` (L115), `Events` (L198), `TextGenerationTest` (L271). |
| [`extension/llm/serving/test/text_output_test.cpp#L20`](../../../../OSS/executorch/extension/llm/serving/test/text_output_test.cpp#L20) | Test/support file: PieceTokenizer, PieceTokenizer. Read the fixture, assertion and implementation contract together. **Symbols:** `PieceTokenizer` (L20), `PieceTokenizer` (L20). |
| [`extension/llm/serving/types.h#L25`](../../../../OSS/executorch/extension/llm/serving/types.h#L25) | C/C++/CUDA implementation or interface: Tokenizer, Tokenizer, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL, ET_EXPERIMENTAL. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Tokenizer` (L25), `Tokenizer` (L25), `ET_EXPERIMENTAL` (L39), `ET_EXPERIMENTAL` (L43), `ET_EXPERIMENTAL` (L65), `ET_EXPERIMENTAL` (L72), `ET_EXPERIMENTAL` (L83), `ET_EXPERIMENTAL` (L89). |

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
