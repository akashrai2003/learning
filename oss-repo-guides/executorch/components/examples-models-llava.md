# Examples / Models / Llava

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 13

## Component responsibility

This study unit covers `examples/models/llava` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/llava/BUCK#L1`](../../../../OSS/executorch/examples/models/llava/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/llava/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/llava/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/llava/CMakePresets.json#L1`](../../../../OSS/executorch/examples/models/llava/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/llava/README.md#L1`](../../../../OSS/executorch/examples/models/llava/README.md#L1) | LLaVA is the first multi-modal LLM ExecuTorch supports. In this directory, we |
| [`examples/models/llava/__init__.py#L1`](../../../../OSS/executorch/examples/models/llava/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/llava/export_llava.py#L56`](../../../../OSS/executorch/examples/models/llava/export_llava.py#L56) | Create an LlmConfig from command line arguments for LLaVA export **Symbols:** `LlavaEdgeManager` (L56), `export` (L57), `export_text_model` (L72), `LlavaTextModel` (L73), `__init__` (L76), `forward` (L80), `export_image_encoder` (L138), `LlavaImageEncoder` (L139). |
| [`examples/models/llava/install_requirements.sh#L1`](../../../../OSS/executorch/examples/models/llava/install_requirements.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/llava/llava_via_xnnpack.gif`](../../../../OSS/executorch/examples/models/llava/llava_via_xnnpack.gif) | Binary or opaque artifact; identify its format, producer, consumer and owning test/tool rather than reading it as text. |
| [`examples/models/llava/main.cpp#L1`](../../../../OSS/executorch/examples/models/llava/main.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/llava/model.py#L39`](../../../../OSS/executorch/examples/models/llava/model.py#L39) | Read image into a tensor and resize the image so that it fits in **Symbols:** `prepare_image` (L39), `Llava` (L63), `__init__` (L64), `_translate_state_dict_for_text_model` (L106), `get_new_key` (L128), `_feature_select` (L143), `get_model` (L156), `embed_tokens` (L159). |
| [`examples/models/llava/targets.bzl#L3`](../../../../OSS/executorch/examples/models/llava/targets.bzl#L3) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `define_common_targets` (L3). |
| [`examples/models/llava/test/test_llava.py#L28`](../../../../OSS/executorch/examples/models/llava/test/test_llava.py#L28) | Test/support file: TestLlava, setUp, test_prefill_logits, test_generated_output, test_llava_export. Read the fixture, assertion and implementation contract together. **Symbols:** `TestLlava` (L28), `setUp` (L29), `test_prefill_logits` (L36), `test_generated_output` (L48), `test_llava_export` (L83). |
| [`examples/models/llava/test/test_pte.py#L23`](../../../../OSS/executorch/examples/models/llava/test/test_pte.py#L23) | Test/support file: main. Read the fixture, assertion and implementation contract together. **Symbols:** `main` (L23). |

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

**Coverage ledger:** 13 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
