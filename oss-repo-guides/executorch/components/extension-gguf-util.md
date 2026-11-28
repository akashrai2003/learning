# Extension / Gguf Util

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 6

## Component responsibility

This study unit covers `extension/gguf_util` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`extension/gguf_util/README.md#L1`](../../../../OSS/executorch/extension/gguf_util/README.md#L1) | This is an experimental feature to convert [GGUF format](https://github.com/ggerganov/ggml/blob/master/docs/gguf.md) to PTE file, which can be executed directly on ExecuTorch. |
| [`extension/gguf_util/convert_main.py#L13`](../../../../OSS/executorch/extension/gguf_util/convert_main.py#L13) | Python module: save_pte_program, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `save_pte_program` (L13), `main` (L18). |
| [`extension/gguf_util/converter.py#L10`](../../../../OSS/executorch/extension/gguf_util/converter.py#L10) | Convert a GGUF model into a PTE file, an ExecuTorch program. **Symbols:** `convert_to_pte` (L10). |
| [`extension/gguf_util/converters/llama_converter.py#L19`](../../../../OSS/executorch/extension/gguf_util/converters/llama_converter.py#L19) | Convert a GGUF model into an ExecuTorch program. **Symbols:** `_create_pt_model` (L19), `_convert_gguf_tensor_name_to_llama_nn` (L52), `_convert_to_state_dict` (L59), `_load_weights_into_nn` (L73), `_create_pte_program` (L93), `convert_to_pte` (L98). |
| [`extension/gguf_util/install_requirements.sh#L1`](../../../../OSS/executorch/extension/gguf_util/install_requirements.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`extension/gguf_util/load_gguf.py#L16`](../../../../OSS/executorch/extension/gguf_util/load_gguf.py#L16) | Load a GGUF file and return the model arguments and weights. **Symbols:** `AttentionArgs` (L16), `RopeArgs` (L23), `GGUFModelArgs` (L28), `GGUFWeights` (L39), `_get_metadata` (L43), `_build_model_args` (L66), `load_file` (L87). |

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
