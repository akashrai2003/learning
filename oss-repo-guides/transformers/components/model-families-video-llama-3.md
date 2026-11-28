# Video Llama 3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/video_llama_3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/video_llama_3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VideoLLaMA3` (L18), `Overview` (L24), `Usage example` (L40), `Single Media inference` (L42), `Load the model in half-precision on the available device(s)` (L50), `Inference: Generation of the output` (L73). |
| [`src/transformers/models/video_llama_3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/video_llama_3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/video_llama_3/configuration_video_llama_3.py`#L29](../../../../OSS/transformers/src/transformers/models/video_llama_3/configuration_video_llama_3.py#L29) | Example:

```python
>>> from transformers import VideoLlama3VisionConfig, VideoLlama3VisionModel

>>> # Initializing a VideoLlama3VisionConfig with google/video_llama_3-base-patch16-224 style configuration
>>> configurat; key declarations: VideoLlama3VisionConfig, VideoLlama3Config **Declarations:** `VideoLlama3VisionConfig` (L29), `VideoLlama3Config` (L65). |
| [`src/transformers/models/video_llama_3/image_processing_pil_video_llama_3.py`#L34](../../../../OSS/transformers/src/transformers/models/video_llama_3/image_processing_pil_video_llama_3.py#L34) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: VideoLlama3ImageProcessorKwargs, smart_resize, VideoLlama3ImageProcessorPil **Declarations:** `VideoLlama3ImageProcessorKwargs` (L34), `smart_resize` (L55), `VideoLlama3ImageProcessorPil` (L85). |
| [`src/transformers/models/video_llama_3/image_processing_video_llama_3.py`#L35](../../../../OSS/transformers/src/transformers/models/video_llama_3/image_processing_video_llama_3.py#L35) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: VideoLlama3ImageProcessorKwargs, smart_resize, VideoLlama3ImageProcessor **Declarations:** `VideoLlama3ImageProcessorKwargs` (L35), `smart_resize` (L56), `VideoLlama3ImageProcessor` (L86). |
| [`src/transformers/models/video_llama_3/modeling_video_llama_3.py`#L58](../../../../OSS/transformers/src/transformers/models/video_llama_3/modeling_video_llama_3.py#L58) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: VideoLlama3ModelOutputWithPast, VideoLlama3CausalLMOutputWithPast, VideoLlama3VisionRotaryEmbedding, VideoLlama3VisionEmbeddings, VideoLlama3VisionMLP, eager_attention_forward, rotate_half, repeat_kv **Declarations:** `VideoLlama3ModelOutputWithPast` (L58), `VideoLlama3CausalLMOutputWithPast` (L78), `VideoLlama3VisionRotaryEmbedding` (L96), `VideoLlama3VisionEmbeddings` (L156), `VideoLlama3VisionMLP` (L178), `eager_attention_forward` (L193), `rotate_half` (L218), `repeat_kv` (L225), `apply_rotary_pos_emb_vision` (L237), `VideoLlama3VisionAttention` (L251), `VideoLlama3VisionEncoderLayer` (L357), `VideoLlama3VisionEncoder` (L399) … 5 more top-level declarations. |
| [`src/transformers/models/video_llama_3/modular_video_llama_3.py`#L78](../../../../OSS/transformers/src/transformers/models/video_llama_3/modular_video_llama_3.py#L78) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VideoLlama3VisionConfig` (L78), `VideoLlama3Config` (L106), `VideoLlama3ModelOutputWithPast` (L128), `VideoLlama3CausalLMOutputWithPast` (L131), `VideoLlama3VisionRotaryEmbedding` (L134), `VideoLlama3VisionEmbeddings` (L138), `VideoLlama3VisionMLP` (L160), `VideoLlama3VisionAttention` (L164), `VideoLlama3VisionEncoderLayer` (L255), `VideoLlama3VisionEncoder` (L293), `VideoLlama3PreTrainedModel` (L324), `VideoLlama3VisionModel` (L329) … 9 more top-level declarations. |
| [`src/transformers/models/video_llama_3/processing_video_llama_3.py`#L29](../../../../OSS/transformers/src/transformers/models/video_llama_3/processing_video_llama_3.py#L29) | Python implementation/support module; key declarations: VideoLlama3Processor **Declarations:** `VideoLlama3Processor` (L29). |
| [`src/transformers/models/video_llama_3/video_processing_video_llama_3.py`#L35](../../../../OSS/transformers/src/transformers/models/video_llama_3/video_processing_video_llama_3.py#L35) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: VideoLlama3VideoProcessorInitKwargs, smart_resize, VideoLlama3VideoProcessor **Declarations:** `VideoLlama3VideoProcessorInitKwargs` (L35), `smart_resize` (L65), `VideoLlama3VideoProcessor` (L95). |
| [`tests/models/video_llama_3/__init__.py`](../../../../OSS/transformers/tests/models/video_llama_3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/video_llama_3/test_image_processing_video_llama_3.py`#L42](../../../../OSS/transformers/tests/models/video_llama_3/test_image_processing_video_llama_3.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoLlama3ImageProcessingTester` (L42), `VideoLlama3ImageProcessingTest` (L82). |
| [`tests/models/video_llama_3/test_modeling_video_llama_3.py`#L70](../../../../OSS/transformers/tests/models/video_llama_3/test_modeling_video_llama_3.py#L70) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_test_encoder_eager_matches_sdpa_inference` (L70), `VideoLlama3VisionModelTester` (L278), `VideoLlama3VisionModelTest` (L342), `VideoLlama3VisionText2TextModelTester` (L535), `VideoLlama3ModelTest` (L639), `VideoLlama3IntegrationTest` (L791). |
| [`tests/models/video_llama_3/test_processing_video_llama_3.py`#L30](../../../../OSS/transformers/tests/models/video_llama_3/test_processing_video_llama_3.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `prepare_images_inputs` (L30), `VideoLlama3ProcessorTest` (L40). |
| [`tests/models/video_llama_3/test_video_processing_video_llama_3.py`#L40](../../../../OSS/transformers/tests/models/video_llama_3/test_video_processing_video_llama_3.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoLlama3VideoProcessingTester` (L40), `VideoLlama3VideoProcessingTest` (L137). |

## Trace the architecture and its checkpoint contract

1. Begin with the family configuration class. Record `model_type`, defaults, derived fields, accepted config keys, and backward-compatibility behavior; compare with a real checkpoint `config.json` or processor/tokenizer metadata.
2. Follow the public Auto mapping from model type/architecture to class. Then follow the model class constructor, nested layer structure, `forward`, output dataclass, and cache/attention path. The common Auto selection path is in [`configuration_auto.py`](../../../../OSS/transformers/src/transformers/models/auto/configuration_auto.py#L288-L334) and [`auto_factory.py`](../../../../OSS/transformers/src/transformers/models/auto/auto_factory.py#L250-L330).
3. Trace checkpoint loading into parameter names and tensor transforms. Write down tied weights, shape/layout conversions, missing/unexpected keys, dtype/device placement, and whether the family uses a tokenizer, processor, image/audio/video processor, or multiple modalities.
4. Compare one test from this family with the model test harness. Identify its tiny config, fake inputs, expected output shapes, and which shared mixins add coverage. Model docs in this component describe the supported tasks, checkpoint examples and limitations.
5. If `modular_*.py` is assigned here, treat it as a generator source. The repository `AGENTS.md` says generated standalone model files may be rewritten by `make fix-repo`; inspect every generated file changed by the converter. `# Copied from` blocks similarly point to a source of truth.

### Contribution drills

- Draw the input/output tensor shapes for embedding, one transformer block, normalization and task head. State which dimensions are config-derived and which are checkpoint-derived.
- Map one checkpoint key to the destination module parameter, including any transpose/concatenation/sharding conversion. Find the test that protects this mapping.
- Change one config default on paper and list affected Auto mappings, docs, serialization, tests, generation/cache semantics and model variants before editing.
- For a modular model, modify a tiny behavior in the modular source on a scratch branch and predict every generated file that should change; never edit the clone for this learning guide.

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
