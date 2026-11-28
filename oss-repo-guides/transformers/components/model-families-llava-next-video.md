# Llava Next Video model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/llava_next_video.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/llava_next_video.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LLaVa-NeXT-Video` (L18), `Overview` (L25), `Usage tips` (L45), `Formatting Prompts with Chat Templates` (L60), `Note that the template simply formats your prompt, you still have to tokenize it and obtain pixel values for your visuals` (L108), `Usage example` (L114). |
| [`src/transformers/models/llava_next_video/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/llava_next_video/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/llava_next_video/configuration_llava_next_video.py`#L32](../../../../OSS/transformers/src/transformers/models/llava_next_video/configuration_llava_next_video.py#L32) | image_grid_pinpoints (`List`, *optional*, defaults to `[[336, 672], [672, 336], [672, 672], [1008, 336], [336, 1008]]`):
    A list of possible resolutions to use for processing high resolution images. Each item in the l; key declarations: LlavaNextVideoConfig **Declarations:** `LlavaNextVideoConfig` (L32). |
| [`src/transformers/models/llava_next_video/convert_llava_next_video_weights_to_hf.py`#L126](../../../../OSS/transformers/src/transformers/models/llava_next_video/convert_llava_next_video_weights_to_hf.py#L126) | Convert LLaVa-NeXT-Video checkpoints from the original repository.

URL: https://github.com/LLaVA-VL/LLaVA-NeXT/tree/inference; key declarations: load_original_state_dict, convert_state_dict_to_hf, convert_llava_to_hf **Declarations:** `load_original_state_dict` (L126), `convert_state_dict_to_hf` (L139), `convert_llava_to_hf` (L152). |
| [`src/transformers/models/llava_next_video/modeling_llava_next_video.py`#L51](../../../../OSS/transformers/src/transformers/models/llava_next_video/modeling_llava_next_video.py#L51) | Calculate the shape of the image patch grid after the preprocessing for images of any resolution.

Args:
    image_size (`tuple`):
        The size of the input image in the format (width, height).
    grid_pinpoints (`L; key declarations: LlavaNextVideoModelOutputWithPast, LlavaNextVideoCausalLMOutputWithPast, LlavaNextVideoPooler, LlavaNextVideoMultiModalProjector, LlavaNextVideoPreTrainedModel, get_anyres_image_grid_shape, image_size_to_num_patches, unpad_image **Declarations:** `LlavaNextVideoModelOutputWithPast` (L51), `LlavaNextVideoCausalLMOutputWithPast` (L61), `LlavaNextVideoPooler` (L71), `LlavaNextVideoMultiModalProjector` (L105), `LlavaNextVideoPreTrainedModel` (L128), `get_anyres_image_grid_shape` (L152), `image_size_to_num_patches` (L183), `unpad_image` (L220), `LlavaNextVideoModel` (L264), `LlavaNextVideoForConditionalGeneration` (L608). |
| [`src/transformers/models/llava_next_video/modular_llava_next_video.py`#L52](../../../../OSS/transformers/src/transformers/models/llava_next_video/modular_llava_next_video.py#L52) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LlavaNextVideoConfig` (L52), `LlavaNextVideoModelOutputWithPast` (L134), `LlavaNextVideoCausalLMOutputWithPast` (L144), `LlavaNextVideoPooler` (L154), `LlavaNextVideoMultiModalProjector` (L188), `LlavaNextVideoPreTrainedModel` (L192), `LlavaNextVideoModel` (L200), `LlavaNextVideoForConditionalGeneration` (L453). |
| [`src/transformers/models/llava_next_video/processing_llava_next_video.py`#L31](../../../../OSS/transformers/src/transformers/models/llava_next_video/processing_llava_next_video.py#L31) | Generated/copy-linked implementation from `transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_number_of_features`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.llava_next.processing_llava_next.LlavaNextProcessor._get_number_of_features`. **Declarations:** `LlavaNextVideoProcessor` (L31). |
| [`src/transformers/models/llava_next_video/video_processing_llava_next_video.py`#L22](../../../../OSS/transformers/src/transformers/models/llava_next_video/video_processing_llava_next_video.py#L22) | Video processor class for LLaVa-NeXT-Video.; key declarations: LlavaNextVideoVideoProcessor **Declarations:** `LlavaNextVideoVideoProcessor` (L22). |
| [`tests/models/llava_next_video/__init__.py`](../../../../OSS/transformers/tests/models/llava_next_video/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/llava_next_video/test_modeling_llava_next_video.py`#L60](../../../../OSS/transformers/tests/models/llava_next_video/test_modeling_llava_next_video.py#L60) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaNextVideoVisionText2TextModelTester` (L60), `LlavaNextVideoForConditionalGenerationModelTest` (L194), `LlavaNextVideoForConditionalGenerationIntegrationTest` (L333). |
| [`tests/models/llava_next_video/test_processing_llava_next_video.py`#L34](../../../../OSS/transformers/tests/models/llava_next_video/test_processing_llava_next_video.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `LlavaNextVideoProcessorTest` (L34). |
| [`tests/models/llava_next_video/test_video_processing_llava_next_video.py`#L29](../../../../OSS/transformers/tests/models/llava_next_video/test_video_processing_llava_next_video.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaNextVideoProcessingTester` (L29), `LlavaNextVideoProcessingTest` (L94). |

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

**Coverage note:** these 12 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
