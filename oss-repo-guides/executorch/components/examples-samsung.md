# Examples / Samsung

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 23

## Component responsibility

This study unit covers `examples/samsung` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/samsung/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/samsung/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/samsung/README.md#L1`](../../../../OSS/executorch/examples/samsung/README.md#L1) | We set up `PYTHONPATH` because it's easier to develop and import executorch Python APIs. |
| [`examples/samsung/aot_compiler.py#L1`](../../../../OSS/executorch/examples/samsung/aot_compiler.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/samsung/build.sh#L1`](../../../../OSS/executorch/examples/samsung/build.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/samsung/executor_runner/enn_executor_runner.cpp#L64`](../../../../OSS/executorch/examples/samsung/executor_runner/enn_executor_runner.cpp#L64) | C/C++/CUDA implementation or interface: DataReader, DataReader. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `DataReader` (L64), `DataReader` (L64). |
| [`examples/samsung/scripts/deeplab_v3.py#L31`](../../../../OSS/executorch/examples/samsung/scripts/deeplab_v3.py#L31) | Python module: get_dataset. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L31). |
| [`examples/samsung/scripts/edsr.py#L29`](../../../../OSS/executorch/examples/samsung/scripts/edsr.py#L29) | Generate test data from B100 dataset for quantization model **Symbols:** `get_dataset` (L29), `SrResize` (L52), `__init__` (L53), `__call__` (L56), `SrUnsqueeze` (L62), `__call__` (L63). |
| [`examples/samsung/scripts/inception_v3.py#L28`](../../../../OSS/executorch/examples/samsung/scripts/inception_v3.py#L28) | Python module: get_dataset, get_data_loader. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L28), `get_data_loader` (L35). |
| [`examples/samsung/scripts/inception_v4.py#L28`](../../../../OSS/executorch/examples/samsung/scripts/inception_v4.py#L28) | Python module: get_dataset, get_data_loader. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L28), `get_data_loader` (L34). |
| [`examples/samsung/scripts/llm/llm.py#L60`](../../../../OSS/executorch/examples/samsung/scripts/llm/llm.py#L60) | Recursively rewrite Tensors in nested tuple/list/dict to CPU copies. **Symbols:** `_to_cpu` (L60), `get_device` (L77), `get_enn_partitioner` (L96), `update_metadata_with_genai_mode` (L115), `load_llm_model` (L134), `load_and_prepare_model` (L198), `export_prepared_model` (L348), `export_llm` (L392). |
| [`examples/samsung/scripts/llm/models/modeling_gemma3.py#L42`](../../../../OSS/executorch/examples/samsung/scripts/llm/models/modeling_gemma3.py#L42) | Python module: Gemma3Attention_ENN, forward, Gemma3DecoderLayer_ENN, __init__, forward, Gemma3TextModel_ENN. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Gemma3Attention_ENN` (L42), `forward` (L44), `Gemma3DecoderLayer_ENN` (L89), `__init__` (L90), `forward` (L99), `Gemma3TextModel_ENN` (L138), `__init__` (L141), `forward` (L169). |
| [`examples/samsung/scripts/llm/models/modeling_llama.py#L46`](../../../../OSS/executorch/examples/samsung/scripts/llm/models/modeling_llama.py#L46) | Python module: LlamaAttention_ENN, forward, LlamaDecoderLayer_ENN, __init__, forward, LlamaPreTrainedModel_ENN. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `LlamaAttention_ENN` (L46), `forward` (L48), `LlamaDecoderLayer_ENN` (L90), `__init__` (L91), `forward` (L104), `LlamaPreTrainedModel_ENN` (L132), `LlamaModel_ENN` (L150), `__init__` (L151). |
| [`examples/samsung/scripts/llm/util/util.py#L19`](../../../../OSS/executorch/examples/samsung/scripts/llm/util/util.py#L19) | Map any CUDA device (torch.device or str) to CPU, else return unchanged. **Symbols:** `replace_rms_norm_with_native_rms_norm` (L19), `_fix_device` (L36), `_fix_container` (L45), `removing_gpu_node_in_graph` (L61), `build_calib_dataset` (L103), `fuse_ln_linear` (L134), `fuse_layer_norms` (L165), `rotate_embeddings` (L217). |
| [`examples/samsung/scripts/mobilebert_finetune.py#L29`](../../../../OSS/executorch/examples/samsung/scripts/mobilebert_finetune.py#L29) | Python module: MobileBertFinetune, __init__, load_tokenizer, get_example_inputs, build_loader_from_dataset, get_finetune_mobilebert. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `MobileBertFinetune` (L29), `__init__` (L30), `load_tokenizer` (L33), `get_example_inputs` (L39), `build_loader_from_dataset` (L64), `get_finetune_mobilebert` (L120), `validate` (L206). |
| [`examples/samsung/scripts/mobilebert_finetune_QAT.py#L49`](../../../../OSS/executorch/examples/samsung/scripts/mobilebert_finetune_QAT.py#L49) | Transform attention mask for MobileBERT model. **Symbols:** `transform_attention_mask` (L49), `MobileBertFinetune` (L67), `__init__` (L68), `load_tokenizer` (L77), `load_CSV_dataset` (L82), `encode_labels` (L114), `preprocess_function` (L129), `preprocess_function` (L134). |
| [`examples/samsung/scripts/mobilenet_v2.py#L28`](../../../../OSS/executorch/examples/samsung/scripts/mobilenet_v2.py#L28) | Python module: get_dataset, get_data_loader. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L28), `get_data_loader` (L35). |
| [`examples/samsung/scripts/mobilenet_v3.py#L28`](../../../../OSS/executorch/examples/samsung/scripts/mobilenet_v3.py#L28) | Python module: get_dataset, get_data_loader. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L28), `get_data_loader` (L35). |
| [`examples/samsung/scripts/resnet18.py#L28`](../../../../OSS/executorch/examples/samsung/scripts/resnet18.py#L28) | Python module: get_dataset, get_data_loader. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L28), `get_data_loader` (L35). |
| [`examples/samsung/scripts/resnet50.py#L28`](../../../../OSS/executorch/examples/samsung/scripts/resnet50.py#L28) | Python module: get_dataset, get_data_loader. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L28), `get_data_loader` (L35). |
| [`examples/samsung/scripts/vit.py#L28`](../../../../OSS/executorch/examples/samsung/scripts/vit.py#L28) | Python module: get_dataset, get_data_loader. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L28), `get_data_loader` (L35). |
| [`examples/samsung/scripts/wav2letter.py#L29`](../../../../OSS/executorch/examples/samsung/scripts/wav2letter.py#L29) | Python module: DataManager, Encoder, __init__, encode, _get_voice_dataset, collate_fun. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `DataManager` (L29), `Encoder` (L30), `__init__` (L31), `encode` (L36), `_get_voice_dataset` (L40), `collate_fun` (L46), `_loader` (L85), `get_dataset` (L108). |
| [`examples/samsung/scripts/yolo26_validate.py#L69`](../../../../OSS/executorch/examples/samsung/scripts/yolo26_validate.py#L69) | Samsung device test script for YOLO26 model. **Symbols:** `get_calibration_data_from_folder` (L69), `_prepare_validation` (L90), `validate_yolo_on_device` (L118), `main` (L189), `transform_fn` (L202). |
| [`examples/samsung/utils.py#L7`](../../../../OSS/executorch/examples/samsung/utils.py#L7) | Serialize a single tensor to a .bin file. **Symbols:** `_save_tensor` (L7), `save_tensors` (L12), `_collect` (L20). |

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

**Coverage ledger:** 23 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
