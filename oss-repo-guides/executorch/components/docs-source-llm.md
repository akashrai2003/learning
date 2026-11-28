# Docs / Source / Llm

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 11

## Component responsibility

This study unit covers `docs/source/llm` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`docs/source/llm/build-run-llama3-qualcomm-ai-engine-direct-backend.md#L42`](../../../../OSS/executorch/docs/source/llm/build-run-llama3-qualcomm-ai-engine-direct-backend.md#L42) | 1. For Llama 3 tokenizer and checkpoint, please refer to [instructions](https://www.llama.com/models/llama-3) for further instructions on how to download `tokenizer.model`, `consolidated.00.pth` and `params.json`. **Symbols:** `Llama3_2_3B_Instruct` (L42). |
| [`docs/source/llm/export-custom-llm.md#L116`](../../../../OSS/executorch/docs/source/llm/export-custom-llm.md#L116) | model = GPT.from_pretrained('gpt2') **Symbols:** `forward` (L116). |
| [`docs/source/llm/export-llm-optimum.md#L1`](../../../../OSS/executorch/docs/source/llm/export-llm-optimum.md#L1) | - You need to export models beyond the limited set supported by `export_llm` |
| [`docs/source/llm/export-llm.md#L1`](../../../../OSS/executorch/docs/source/llm/export-llm.md#L1) | `export_llm` is ExecuTorch's high-level export API for LLMs. In this tutorial, we will focus on exporting Llama 3.2 1B using this API. `export_llm`'s arguments are specified either through CLI args or through a yaml conf |
| [`docs/source/llm/getting-started.md#L1`](../../../../OSS/executorch/docs/source/llm/getting-started.md#L1) | - [Exporting LLMs](export-llm.md) - Export using ExecuTorch's native `export_llm` API with advanced optimizations |
| [`docs/source/llm/llama-demo-ios.md#L1`](../../../../OSS/executorch/docs/source/llm/llama-demo-ios.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`docs/source/llm/llama.md#L1`](../../../../OSS/executorch/docs/source/llm/llama.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`docs/source/llm/run-on-android.md#L1`](../../../../OSS/executorch/docs/source/llm/run-on-android.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`docs/source/llm/run-on-ios.md#L1`](../../../../OSS/executorch/docs/source/llm/run-on-ios.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |
| [`docs/source/llm/run-with-c-plus-plus.md#L124`](../../../../OSS/executorch/docs/source/llm/run-with-c-plus-plus.md#L124) | python -m executorch.extension.llm.export.export_llm \ **Symbols:** `ET_EXPERIMENTAL` (L124). |
| [`docs/source/llm/working-with-llms.md#L1`](../../../../OSS/executorch/docs/source/llm/working-with-llms.md#L1) | Documentation contract or workflow; connect its guidance to the implementation, example and test. |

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

**Coverage ledger:** 11 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
