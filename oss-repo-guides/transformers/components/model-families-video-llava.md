# Video Llava model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/video_llava.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/video_llava.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Video-LLaVA` (L18), `Overview` (L25), `Usage tips` (L50), `Usage example` (L66), `Single Media Mode` (L68), `Load the model in half-precision` (L99). |
| [`src/transformers/models/video_llava/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/video_llava/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/video_llava/configuration_video_llava.py`#L29](../../../../OSS/transformers/src/transformers/models/video_llava/configuration_video_llava.py#L29) | VideoLlava model configuration; key declarations: VideoLlavaConfig **Declarations:** `VideoLlavaConfig` (L29). |
| [`src/transformers/models/video_llava/convert_video_llava_weights_to_hf.py`#L62](../../../../OSS/transformers/src/transformers/models/video_llava/convert_video_llava_weights_to_hf.py#L62) | Python implementation/support module; key declarations: convert_state_dict_to_hf, convert_video_llava_llama_to_hf, main **Declarations:** `convert_state_dict_to_hf` (L62), `convert_video_llava_llama_to_hf` (L75), `main` (L131). |
| [`src/transformers/models/video_llava/image_processing_video_llava.py`#L48](../../../../OSS/transformers/src/transformers/models/video_llava/image_processing_video_llava.py#L48) | Image processor class for Video-LLaVA.; key declarations: VideoLlavaImageProcessorKwargs, VideoLlavaImageProcessor **Declarations:** `VideoLlavaImageProcessorKwargs` (L48), `VideoLlavaImageProcessor` (L58). |
| [`src/transformers/models/video_llava/modeling_video_llava.py`#L46](../../../../OSS/transformers/src/transformers/models/video_llava/modeling_video_llava.py#L46) | Generated/copy-linked implementation from `transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->VideoLlava`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.llava.modeling_llava.LlavaMultiModalProjector with Llava->VideoLlava`. **Declarations:** `VideoLlavaModelOutputWithPast` (L46), `VideoLlavaCausalLMOutputWithPast` (L66), `VideoLlavaMultiModalProjector` (L85), `VideoLlavaPreTrainedModel` (L108), `VideoLlavaModel` (L134), `VideoLlavaForConditionalGeneration` (L346). |
| [`src/transformers/models/video_llava/processing_video_llava.py`#L27](../../../../OSS/transformers/src/transformers/models/video_llava/processing_video_llava.py#L27) | Processor class for VideoLlava.; key declarations: VideoLlavaProcessor **Declarations:** `VideoLlavaProcessor` (L27). |
| [`src/transformers/models/video_llava/video_processing_video_llava.py`#L22](../../../../OSS/transformers/src/transformers/models/video_llava/video_processing_video_llava.py#L22) | Video processor class for Video-LLaVA.; key declarations: VideoLlavaVideoProcessor **Declarations:** `VideoLlavaVideoProcessor` (L22). |
| [`tests/models/video_llava/__init__.py`](../../../../OSS/transformers/tests/models/video_llava/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/video_llava/test_image_processing_video_llava.py`#L33](../../../../OSS/transformers/tests/models/video_llava/test_image_processing_video_llava.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoLlavaImageProcessingTester` (L33), `VideoLlavaImageProcessingTest` (L44). |
| [`tests/models/video_llava/test_modeling_video_llava.py`#L52](../../../../OSS/transformers/tests/models/video_llava/test_modeling_video_llava.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoLlavaVisionText2TextModelTester` (L52), `VideoLlavaForConditionalGenerationModelTest` (L185), `VideoLlavaForConditionalGenerationIntegrationTest` (L414). |
| [`tests/models/video_llava/test_video_processing_video_llava.py`#L29](../../../../OSS/transformers/tests/models/video_llava/test_video_processing_video_llava.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoLlavaVideoProcessingTester` (L29), `VideoLlavaVideoProcessingTest` (L98). |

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
