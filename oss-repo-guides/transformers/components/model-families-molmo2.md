# Molmo2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/molmo2.md`#L23](../../../../OSS/transformers/docs/source/en/model_doc/molmo2.md#L23) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Molmo2` (L23), `Usage example` (L33), `Image-text-to-text generation` (L35), `In this captivating image, a snow leopard is captured ...` (L98), `Video pointing` (L104), `Molmo2Config` (L146). |
| [`src/transformers/models/molmo2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/molmo2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/molmo2/configuration_molmo2.py`#L30](../../../../OSS/transformers/src/transformers/models/molmo2/configuration_molmo2.py#L30) | image_size (`list[int]`, *optional*):
    Input image size as (height, width), `[378, 378]` when not provided.
num_position_embeddings (`int`, *optional*):
    Number of positional embeddings, one per image patch. Derive; key declarations: Molmo2VisionConfig, Molmo2AdapterConfig, Molmo2TextConfig, Molmo2Config **Declarations:** `Molmo2VisionConfig` (L30), `Molmo2AdapterConfig` (L75), `Molmo2TextConfig` (L111), `Molmo2Config` (L170). |
| [`src/transformers/models/molmo2/image_processing_molmo2.py`#L36](../../../../OSS/transformers/src/transformers/models/molmo2/image_processing_molmo2.py#L36) | max_crops (`int`, *optional*, defaults to 8):
    Maximum number of crops to use per image.
overlap_margins (`list[int]`, *optional*, defaults to `[4, 4]`):
    Overlap margins (in patches) for overlapping crop extractio; key declarations: Molmo2ImageProcessorKwargs, select_tiling, compute_crop_geometry, batch_pixels_to_patches, arange_for_pooling, resize_and_normalize_image, build_resized_image, Molmo2ImageProcessor **Declarations:** `Molmo2ImageProcessorKwargs` (L36), `select_tiling` (L54), `compute_crop_geometry` (L77), `batch_pixels_to_patches` (L97), `arange_for_pooling` (L108), `resize_and_normalize_image` (L132), `build_resized_image` (L158), `Molmo2ImageProcessor` (L193). |
| [`src/transformers/models/molmo2/modeling_molmo2.py`#L59](../../../../OSS/transformers/src/transformers/models/molmo2/modeling_molmo2.py#L59) | RoPE from the flat `rope_parameters`; `scaled=False` keeps the theta but skips the scaling, for the
layers outside `rope_scaling_layers`.; key declarations: Molmo2CausalLMOutputWithPast, Molmo2ModelOutputWithPast, Molmo2RotaryEmbedding, Molmo2RMSNorm, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, rotate_half **Declarations:** `Molmo2CausalLMOutputWithPast` (L59), `Molmo2ModelOutputWithPast` (L71), `Molmo2RotaryEmbedding` (L81), `Molmo2RMSNorm` (L134), `repeat_kv` (L154), `eager_attention_forward` (L166), `apply_rotary_pos_emb` (L192), `rotate_half` (L217), `Molmo2Attention` (L225), `Molmo2MLP` (L314), `Molmo2DecoderLayer` (L330), `Molmo2PreTrainedModel` (L384) … 9 more top-level declarations. |
| [`src/transformers/models/molmo2/modular_molmo2.py`#L96](../../../../OSS/transformers/src/transformers/models/molmo2/modular_molmo2.py#L96) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Molmo2VisionConfig` (L96), `Molmo2AdapterConfig` (L141), `Molmo2TextConfig` (L177), `Molmo2Config` (L236), `select_tiling` (L305), `compute_crop_geometry` (L328), `batch_pixels_to_patches` (L348), `arange_for_pooling` (L359), `resize_and_normalize_image` (L383), `build_resized_image` (L409), `Molmo2ImageProcessorKwargs` (L443), `Molmo2ImageProcessor` (L462) … 12 more top-level declarations. |
| [`src/transformers/models/molmo2/processing_molmo2.py`#L33](../../../../OSS/transformers/src/transformers/models/molmo2/processing_molmo2.py#L33) | Python implementation/support module; key declarations: Molmo2Processor **Declarations:** `Molmo2Processor` (L33). |
| [`src/transformers/models/molmo2/video_processing_molmo2.py`#L37](../../../../OSS/transformers/src/transformers/models/molmo2/video_processing_molmo2.py#L37) | patch_size (`int`, *optional*):
    Side length in pixels of each ViT patch for video frames.
pooling_size (`list[int]`, *optional*):
    `[pool_h, pool_w]` pooling window applied to video patch features.
max_fps (`int`,; key declarations: Molmo2VideoProcessorKwargs, batch_pixels_to_patches, arange_for_pooling, resize_and_normalize_image, build_resized_image, Molmo2VideoProcessor **Declarations:** `Molmo2VideoProcessorKwargs` (L37), `batch_pixels_to_patches` (L52), `arange_for_pooling` (L63), `resize_and_normalize_image` (L87), `build_resized_image` (L113), `Molmo2VideoProcessor` (L148). |
| [`tests/models/molmo2/__init__.py`](../../../../OSS/transformers/tests/models/molmo2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/molmo2/test_image_processing_molmo2.py`#L34](../../../../OSS/transformers/tests/models/molmo2/test_image_processing_molmo2.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Molmo2ImageProcessingTester` (L34), `Molmo2ImageProcessingTest` (L43). |
| [`tests/models/molmo2/test_modeling_molmo2.py`#L58](../../../../OSS/transformers/tests/models/molmo2/test_modeling_molmo2.py#L58) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Molmo2VisionText2TextModelTester` (L58), `Molmo2ModelTest` (L182), `Molmo2_4BIntegrationTest` (L315), `Molmo2_O7BIntegrationTest` (L433), `Molmo2_8BIntegrationTest` (L549). |
| [`tests/models/molmo2/test_processing_molmo2.py`#L30](../../../../OSS/transformers/tests/models/molmo2/test_processing_molmo2.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Molmo2ProcessorTest` (L30). |
| [`tests/models/molmo2/test_video_processing_molmo2.py`#L30](../../../../OSS/transformers/tests/models/molmo2/test_video_processing_molmo2.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Molmo2VideoProcessingTester` (L30), `Molmo2VideoProcessingTest` (L101). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
