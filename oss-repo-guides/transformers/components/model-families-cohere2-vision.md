# Cohere2 Vision model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/cohere2_vision.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/cohere2_vision.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Command A Vision` (L18), `Overview` (L26), `Usage tips` (L34), `Format message with the Command-A-Vision chat template` (L53), `Cohere2VisionConfig` (L120), `Cohere2VisionForConditionalGeneration` (L124). |
| [`src/transformers/models/cohere2_vision/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/cohere2_vision/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/cohere2_vision/configuration_cohere2_vision.py`#L25](../../../../OSS/transformers/src/transformers/models/cohere2_vision/configuration_cohere2_vision.py#L25) | downsample_factor (`int`, *optional*, defaults to 2):
    The factor by which to downsample the input image.
alignment_intermediate_size (`int`, *optional*, defaults to 36864):
    The size of the intermediate layer for ; key declarations: Cohere2VisionConfig **Declarations:** `Cohere2VisionConfig` (L25). |
| [`src/transformers/models/cohere2_vision/image_processing_cohere2_vision.py`#L35](../../../../OSS/transformers/src/transformers/models/cohere2_vision/image_processing_cohere2_vision.py#L35) | crop_to_patches (`bool`, *optional*, defaults to `False`):
    Whether to crop the image to patches. Can be overridden by the `crop_to_patches` parameter in the
    `preprocess` method.
min_patches (`int`, *optional*, de; key declarations: Cohere2VisionImageProcessorKwargs, get_all_supported_aspect_ratios, get_optimal_tiled_canvas, Cohere2VisionImageProcessor **Declarations:** `Cohere2VisionImageProcessorKwargs` (L35), `get_all_supported_aspect_ratios` (L54), `get_optimal_tiled_canvas` (L83), `Cohere2VisionImageProcessor` (L110). |
| [`src/transformers/models/cohere2_vision/modeling_cohere2_vision.py`#L44](../../../../OSS/transformers/src/transformers/models/cohere2_vision/modeling_cohere2_vision.py#L44) | Python implementation/support module; key declarations: Cohere2VisionMultiModalProjector, Cohere2VisionModelOutputWithPast, Cohere2VisionCausalLMOutputWithPast, Cohere2VisionPreTrainedModel, Cohere2VisionModel, Cohere2VisionForConditionalGeneration **Declarations:** `Cohere2VisionMultiModalProjector` (L44), `Cohere2VisionModelOutputWithPast` (L85), `Cohere2VisionCausalLMOutputWithPast` (L97), `Cohere2VisionPreTrainedModel` (L108), `Cohere2VisionModel` (L126), `Cohere2VisionForConditionalGeneration` (L228). |
| [`src/transformers/models/cohere2_vision/modular_cohere2_vision.py`#L45](../../../../OSS/transformers/src/transformers/models/cohere2_vision/modular_cohere2_vision.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Cohere2VisionMultiModalProjector` (L45), `Cohere2VisionModelOutputWithPast` (L84), `Cohere2VisionCausalLMOutputWithPast` (L88), `Cohere2VisionPreTrainedModel` (L92), `Cohere2VisionModel` (L96), `Cohere2VisionForConditionalGeneration` (L159), `get_all_supported_aspect_ratios` (L246), `get_optimal_tiled_canvas` (L275), `Cohere2VisionImageProcessorKwargs` (L301), `Cohere2VisionImageProcessor` (L316). |
| [`src/transformers/models/cohere2_vision/processing_cohere2_vision.py`#L22](../../../../OSS/transformers/src/transformers/models/cohere2_vision/processing_cohere2_vision.py#L22) | Python implementation/support module; key declarations: Cohere2VisionProcessor **Declarations:** `Cohere2VisionProcessor` (L22). |
| [`tests/models/cohere2_vision/__init__.py`](../../../../OSS/transformers/tests/models/cohere2_vision/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/cohere2_vision/test_image_processing_cohere2_vision.py`#L32](../../../../OSS/transformers/tests/models/cohere2_vision/test_image_processing_cohere2_vision.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cohere2VisionImageProcessingTester` (L32), `Cohere2VisionProcessingTest` (L42). |
| [`tests/models/cohere2_vision/test_modeling_cohere2_vision.py`#L53](../../../../OSS/transformers/tests/models/cohere2_vision/test_modeling_cohere2_vision.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cohere2VisionText2TextModelTester` (L53), `Cohere2ModelTest` (L144), `Cohere2IntegrationTest` (L176), `Cohere2MoeVisionIntegrationTest` (L480). |
| [`tests/models/cohere2_vision/test_processing_cohere2_vision.py`#L30](../../../../OSS/transformers/tests/models/cohere2_vision/test_processing_cohere2_vision.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cohere2VisionProcessorTest` (L30). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
