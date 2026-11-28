# Examples / Models / Qwen3 5

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 10

## Component responsibility

This study unit covers `examples/models/qwen3_5` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/qwen3_5/BUCK#L1`](../../../../OSS/executorch/examples/models/qwen3_5/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/qwen3_5/README.md#L1`](../../../../OSS/executorch/examples/models/qwen3_5/README.md#L1) | [Qwen3.5](https://huggingface.co/collections/Qwen/qwen35) support in ExecuTorch is exported through the Llama example pipeline with a hybrid layer layout: |
| [`examples/models/qwen3_5/__init__.py#L9`](../../../../OSS/executorch/examples/models/qwen3_5/__init__.py#L9) | Python module: __getattr__, Qwen3_5Model, __init__. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `__getattr__` (L9), `Qwen3_5Model` (L13), `__init__` (L14). |
| [`examples/models/qwen3_5/config/0_8b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen3_5/config/0_8b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3_5/config/2b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen3_5/config/2b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3_5/config/4b_config.json#L1`](../../../../OSS/executorch/examples/models/qwen3_5/config/4b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3_5/config/qwen3_5_xnnpack_fp32.yaml#L1`](../../../../OSS/executorch/examples/models/qwen3_5/config/qwen3_5_xnnpack_fp32.yaml#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/qwen3_5/convert_weights.py#L47`](../../../../OSS/executorch/examples/models/qwen3_5/convert_weights.py#L47) | Python module: _load_checkpoint_from_safetensors, load_checkpoint, qwen_3_5_to_meta, convert_weights, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_load_checkpoint_from_safetensors` (L47), `load_checkpoint` (L77), `qwen_3_5_to_meta` (L95), `convert_weights` (L139), `main` (L149). |
| [`examples/models/qwen3_5/tests/__init__.py#L1`](../../../../OSS/executorch/examples/models/qwen3_5/tests/__init__.py#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`examples/models/qwen3_5/tests/test_convert_weights.py#L7`](../../../../OSS/executorch/examples/models/qwen3_5/tests/test_convert_weights.py#L7) | Test/support file: Qwen35ConvertWeightsTest, test_maps_full_and_linear_attention_weights, test_raises_on_unexpected_text_key, test_ignores_known_non_text_keys, test_maps_multimodal_language_model_keys. Read the fixture, assertion and implementation contract together. **Symbols:** `Qwen35ConvertWeightsTest` (L7), `test_maps_full_and_linear_attention_weights` (L8), `test_raises_on_unexpected_text_key` (L42), `test_ignores_known_non_text_keys` (L54), `test_maps_multimodal_language_model_keys` (L67), `test_ignores_linear_attention_conv1d_bias` (L80), `test_ignores_rotary_emb_inv_freq` (L94). |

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
