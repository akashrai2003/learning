# Examples / Models / Gemma4

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 31

## Component responsibility

This study unit covers `examples/models/gemma4` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/models/gemma4/BUCK#L1`](../../../../OSS/executorch/examples/models/gemma4/BUCK#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/gemma4/CMakeLists.txt#L1`](../../../../OSS/executorch/examples/models/gemma4/CMakeLists.txt#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/models/gemma4/CMakePresets.json#L1`](../../../../OSS/executorch/examples/models/gemma4/CMakePresets.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/gemma4/README.md#L1`](../../../../OSS/executorch/examples/models/gemma4/README.md#L1) | buck2 run fbcode//executorch/examples/models/gemma4:export_gemma4 -- \ |
| [`examples/models/gemma4/__init__.py#L1`](../../../../OSS/executorch/examples/models/gemma4/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/gemma4/config/e2b_config.json#L1`](../../../../OSS/executorch/examples/models/gemma4/config/e2b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/gemma4/config/e4b_config.json#L1`](../../../../OSS/executorch/examples/models/gemma4/config/e4b_config.json#L1) | Build, backend, test or model configuration; identify the code that reads it and the precedence/default rules. |
| [`examples/models/gemma4/e2e_runner.cpp#L1`](../../../../OSS/executorch/examples/models/gemma4/e2e_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/gemma4/export_gemma4.py#L39`](../../../../OSS/executorch/examples/models/gemma4/export_gemma4.py#L39) | Export Gemma 4 E2B/E4B as a single .pte with 4 methods: **Symbols:** `_export_speech_transform` (L39), `_HFAudioEncoderWithProjection` (L97), `__init__` (L105), `forward` (L110), `_patch_hf_audio_for_export` (L130), `_load_hf_conditional_model` (L164), `_load_hf_audio_encoder` (L227), `_export_audio_encoder` (L244). |
| [`examples/models/gemma4/image_utils.h#L32`](../../../../OSS/executorch/examples/models/gemma4/image_utils.h#L32) | C/C++/CUDA implementation or interface: ImageData. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `ImageData` (L32). |
| [`examples/models/gemma4/image_utils.py#L27`](../../../../OSS/executorch/examples/models/gemma4/image_utils.py#L27) | Image preprocessing for Gemma 4 vision encoder. **Symbols:** `preprocess_image` (L27), `_get_aspect_ratio_preserving_size` (L84), `_patchify` (L113), `_compute_position_ids` (L128), `_pad_to_length` (L136), `compute_vision_num_tokens` (L153). |
| [`examples/models/gemma4/quant_utils.py#L19`](../../../../OSS/executorch/examples/models/gemma4/quant_utils.py#L19) | Shared quantization and export utilities for Gemma 4. **Symbols:** `parse_quantize` (L19), `apply_linear_quantization` (L41), `apply_embedding_quantization` (L65). |
| [`examples/models/gemma4/run_gemma4.py#L62`](../../../../OSS/executorch/examples/models/gemma4/run_gemma4.py#L62) | Gemma 4 E2B/E4B inference runner for ExecuTorch. **Symbols:** `pad_to_valid_frames` (L62), `load_audio` (L67), `_parse_args` (L75), `_run_audio_pipeline` (L108), `_run_vision_pipeline` (L155), `_build_prompt_ids` (L183), `_build_inputs_embeds` (L205), `_log_perf_summary` (L230). |
| [`examples/models/gemma4/runner/gemma4_runner.cpp#L1`](../../../../OSS/executorch/examples/models/gemma4/runner/gemma4_runner.cpp#L1) | C/C++/CUDA implementation or interface. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. |
| [`examples/models/gemma4/runner/gemma4_runner.h#L38`](../../../../OSS/executorch/examples/models/gemma4/runner/gemma4_runner.h#L38) | C/C++/CUDA implementation or interface: Gemma4Runner, Gemma4Runner. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Gemma4Runner` (L38), `Gemma4Runner` (L38). |
| [`examples/models/gemma4/runner/gemma4_stats.h#L29`](../../../../OSS/executorch/examples/models/gemma4/runner/gemma4_stats.h#L29) | C/C++/CUDA implementation or interface: Gemma4Stats. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `Gemma4Stats` (L29). |
| [`examples/models/gemma4/runner/generation_config.h#L21`](../../../../OSS/executorch/examples/models/gemma4/runner/generation_config.h#L21) | C/C++/CUDA implementation or interface: GenerationConfig. Follow the caller, allocation/ownership, dispatch/build rule and correctness test. **Symbols:** `GenerationConfig` (L21). |
| [`examples/models/gemma4/speech_transform.py#L31`](../../../../OSS/executorch/examples/models/gemma4/speech_transform.py#L31) | Speech transform module for Gemma 4. **Symbols:** `create_mel_filterbank` (L31), `Gemma4SpeechTransformModel` (L58), `__init__` (L70), `forward` (L105). |
| [`examples/models/gemma4/targets.bzl#L8`](../../../../OSS/executorch/examples/models/gemma4/targets.bzl#L8) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. **Symbols:** `_get_torchao_lowbit_deps` (L8), `define_common_targets` (L18). |
| [`examples/models/gemma4/tests/BUCK#L1`](../../../../OSS/executorch/examples/models/gemma4/tests/BUCK#L1) | Test/support file: fixtures or test setup. Read the fixture, assertion and implementation contract together. |
| [`examples/models/gemma4/tests/targets.bzl#L4`](../../../../OSS/executorch/examples/models/gemma4/tests/targets.bzl#L4) | Test/support file: define_common_targets. Read the fixture, assertion and implementation contract together. **Symbols:** `define_common_targets` (L4). |
| [`examples/models/gemma4/tests/test_speech_transform.py#L22`](../../../../OSS/executorch/examples/models/gemma4/tests/test_speech_transform.py#L22) | Test/support file: TestSpeechTransform, setUp, _run_hf, _run_custom, _assert_equivalence. Read the fixture, assertion and implementation contract together. **Symbols:** `TestSpeechTransform` (L22), `setUp` (L25), `_run_hf` (L30), `_run_custom` (L43), `_assert_equivalence` (L48), `test_short_audio_equivalence` (L67), `test_long_audio_equivalence` (L71), `test_max_audio_equivalence` (L75). |
| [`examples/models/gemma4/text_decoder/__init__.py#L1`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/__init__.py#L1) | Python module. Trace callers, graph/state ownership, errors, and the nearest test. |
| [`examples/models/gemma4/text_decoder/convert_weights.py#L29`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/convert_weights.py#L29) | Weight conversion from HuggingFace Gemma 4 to custom ExecuTorch format. **Symbols:** `_download_manifold_file` (L29), `_list_manifold_dir` (L52), `_load_safetensors_weights` (L71), `_get_weight_mapping` (L129), `convert_hf_to_custom` (L226), `verify_conversion` (L282). |
| [`examples/models/gemma4/text_decoder/gemma4_attention.py#L30`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/gemma4_attention.py#L30) | Gemma 4 Attention module. **Symbols:** `rotate_half` (L30), `apply_rotary_emb` (L37), `apply_rotary_emb_single` (L63), `Gemma4KVCache` (L77), `__init__` (L88), `update` (L107), `Gemma4Attention` (L132), `__init__` (L140). |
| [`examples/models/gemma4/text_decoder/gemma4_config.py#L63`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/gemma4_config.py#L63) | Gemma 4 configuration for ExecuTorch export. **Symbols:** `Gemma4Config` (L63), `from_json` (L125), `from_config` (L196), `from_e2b_config` (L202), `num_self_decoder_layers` (L207), `num_cross_decoder_layers` (L212), `get_layer_type` (L216), `is_sliding_attention` (L225). |
| [`examples/models/gemma4/text_decoder/gemma4_cross_decoder.py#L24`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/gemma4_cross_decoder.py#L24) | Gemma 4 Cross-Decoder. **Symbols:** `Gemma4CrossDecoder` (L24), `__init__` (L34), `forward` (L49). |
| [`examples/models/gemma4/text_decoder/gemma4_decoder_layer.py#L25`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/gemma4_decoder_layer.py#L25) | Gemma 4 Decoder Layer. **Symbols:** `Gemma4MLP` (L25), `__init__` (L35), `forward` (L41), `Gemma4DecoderLayer` (L47), `__init__` (L61), `forward` (L123). |
| [`examples/models/gemma4/text_decoder/gemma4_model.py#L26`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/gemma4_model.py#L26) | Gemma 4 Model wrapper for ExecuTorch export. **Symbols:** `Gemma4Model` (L26), `__init__` (L41), `_load_checkpoint` (L66), `_init_missing_parameters` (L86), `_init_random_weights` (L94), `init_fn` (L98), `get_eager_model` (L108), `get_example_inputs` (L112). |
| [`examples/models/gemma4/text_decoder/gemma4_self_decoder.py#L27`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/gemma4_self_decoder.py#L27) | Gemma 4 Self-Decoder. **Symbols:** `Gemma4SelfDecoder` (L27), `__init__` (L37), `_compute_per_layer_inputs` (L79), `forward` (L159). |
| [`examples/models/gemma4/text_decoder/gemma4_transformer.py#L28`](../../../../OSS/executorch/examples/models/gemma4/text_decoder/gemma4_transformer.py#L28) | Gemma 4 Text Transformer. **Symbols:** `scaled_tanh` (L28), `Gemma4TextModel` (L33), `__init__` (L43), `_share_masks` (L74), `forward` (L103), `Gemma4ForCausalLM` (L150), `__init__` (L157), `forward` (L162). |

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

**Coverage ledger:** 31 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
