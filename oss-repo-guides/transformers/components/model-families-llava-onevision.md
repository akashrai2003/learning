# Llava Onevision model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 15

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/llava_onevision.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/llava_onevision.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LLaVA-OneVision` (L18), `Overview` (L25), `Formatting Prompts with Chat Templates` (L56), `Note that the template simply formats your prompt, you still have to tokenize it and obtain pixel values for your images` (L98), `Usage example` (L108), `Single image inference` (L110). |
| [`src/transformers/models/llava_onevision/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/llava_onevision/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/llava_onevision/configuration_llava_onevision.py`#L26](../../../../OSS/transformers/src/transformers/models/llava_onevision/configuration_llava_onevision.py#L26) | image_grid_pinpoints (`List`, *optional*):
    A list of possible resolutions to use for processing high resolution images. Each item in the list should be a tuple or list
    of the form `(height, width)`.
vision_aspect; key declarations: LlavaOnevisionConfig **Declarations:** `LlavaOnevisionConfig` (L26). |
| [`src/transformers/models/llava_onevision/convert_llava_onevision_weights_to_hf.py`#L62](../../../../OSS/transformers/src/transformers/models/llava_onevision/convert_llava_onevision_weights_to_hf.py#L62) | Convert LLaVa-Onevision checkpoints from the original repository.

URL: https://github.com/LLaVA-VL/LLaVA-NeXT/tree/main; key declarations: load_original_state_dict, convert_state_dict_to_hf, load_image, convert_llava_to_hf **Declarations:** `load_original_state_dict` (L62), `convert_state_dict_to_hf` (L79), `load_image` (L92), `convert_llava_to_hf` (L99). |
| [`src/transformers/models/llava_onevision/image_processing_llava_onevision.py`#L42](../../../../OSS/transformers/src/transformers/models/llava_onevision/image_processing_llava_onevision.py#L42) | image_grid_pinpoints (`list[list[int]]`, *optional*):
    A list of possible resolutions to use for processing high resolution images. The best resolution is selected
    based on the original size of the image. Can be o; key declarations: LlavaOnevisionImageProcessorKwargs, LlavaOnevisionImageProcessor **Declarations:** `LlavaOnevisionImageProcessorKwargs` (L42), `LlavaOnevisionImageProcessor` (L54). |
| [`src/transformers/models/llava_onevision/image_processing_pil_llava_onevision.py`#L39](../../../../OSS/transformers/src/transformers/models/llava_onevision/image_processing_pil_llava_onevision.py#L39) | image_grid_pinpoints (`list[list[int]]`, *optional*):
    A list of possible resolutions to use for processing high resolution images. The best resolution is selected
    based on the original size of the image. Can be o; key declarations: LlavaOnevisionImageProcessorKwargs, LlavaOnevisionImageProcessorPil **Declarations:** `LlavaOnevisionImageProcessorKwargs` (L39), `LlavaOnevisionImageProcessorPil` (L51). |
| [`src/transformers/models/llava_onevision/modeling_llava_onevision.py`#L51](../../../../OSS/transformers/src/transformers/models/llava_onevision/modeling_llava_onevision.py#L51) | Calculate the shape of the image patch grid after the preprocessing for images of any resolution.

Args:
    image_size (`tuple`):
        The size of the input image in the format (width, height).
    grid_pinpoints (`L; key declarations: LlavaOnevisionModelOutputWithPast, LlavaOnevisionCausalLMOutputWithPast, LlavaOnevisionPreTrainedModel, LlavaOnevisionMultiModalProjector, get_anyres_image_grid_shape, image_size_to_num_patches, unpad_image, LlavaOnevisionModel **Declarations:** `LlavaOnevisionModelOutputWithPast` (L51), `LlavaOnevisionCausalLMOutputWithPast` (L61), `LlavaOnevisionPreTrainedModel` (L72), `LlavaOnevisionMultiModalProjector` (L96), `get_anyres_image_grid_shape` (L118), `image_size_to_num_patches` (L149), `unpad_image` (L186), `LlavaOnevisionModel` (L230), `LlavaOnevisionForConditionalGeneration` (L589). |
| [`src/transformers/models/llava_onevision/modular_llava_onevision.py`#L62](../../../../OSS/transformers/src/transformers/models/llava_onevision/modular_llava_onevision.py#L62) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LlavaOnevisionImageProcessorKwargs` (L62), `LlavaOnevisionImageProcessor` (L66), `LlavaOnevisionImageProcessorPil` (L224), `LlavaOnevisionModelOutputWithPast` (L391), `LlavaOnevisionCausalLMOutputWithPast` (L395), `LlavaOnevisionPreTrainedModel` (L399), `LlavaOnevisionModel` (L403), `LlavaOnevisionForConditionalGeneration` (L706). |
| [`src/transformers/models/llava_onevision/processing_llava_onevision.py`#L30](../../../../OSS/transformers/src/transformers/models/llava_onevision/processing_llava_onevision.py#L30) | Processor class for LLaVa-Onevision.; key declarations: LlavaOnevisionProcessor **Declarations:** `LlavaOnevisionProcessor` (L30). |
| [`src/transformers/models/llava_onevision/video_processing_llava_onevision.py`#L22](../../../../OSS/transformers/src/transformers/models/llava_onevision/video_processing_llava_onevision.py#L22) | Video processor class for LLaVa-Onevision.; key declarations: LlavaOnevisionVideoProcessor **Declarations:** `LlavaOnevisionVideoProcessor` (L22). |
| [`tests/models/llava_onevision/__init__.py`](../../../../OSS/transformers/tests/models/llava_onevision/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/llava_onevision/test_image_processing_llava_onevision.py`#L33](../../../../OSS/transformers/tests/models/llava_onevision/test_image_processing_llava_onevision.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaOnevisionImageProcessingTester` (L33), `LlavaOnevisionImageProcessingTest` (L46). |
| [`tests/models/llava_onevision/test_modeling_llava_onevision.py`#L59](../../../../OSS/transformers/tests/models/llava_onevision/test_modeling_llava_onevision.py#L59) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaOnevisionVisionText2TextModelTester` (L59), `LlavaOnevisionForConditionalGenerationModelTest` (L182), `LlavaOnevisionForConditionalGenerationIntegrationTest` (L317). |
| [`tests/models/llava_onevision/test_processing_llava_onevision.py`#L32](../../../../OSS/transformers/tests/models/llava_onevision/test_processing_llava_onevision.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `LlavaOnevisionProcessorTest` (L32). |
| [`tests/models/llava_onevision/test_video_processing_llava_onevision.py`#L29](../../../../OSS/transformers/tests/models/llava_onevision/test_video_processing_llava_onevision.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaOnevisionVideoProcessingTester` (L29), `LlavaOnevisionVideoProcessingTest` (L87). |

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

**Coverage note:** these 15 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
