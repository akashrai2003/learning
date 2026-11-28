# Prompt Depth Anything model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/prompt_depth_anything.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/prompt_depth_anything.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Prompt Depth Anything` (L18), `Overview` (L20), `Usage example` (L33), `the prompt depth can be None, and the model will output a monocular relative depth.` (L53), `prepare image for the model` (L55), `interpolate to original size` (L61). |
| [`src/transformers/models/prompt_depth_anything/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/prompt_depth_anything/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/prompt_depth_anything/configuration_prompt_depth_anything.py`#L29](../../../../OSS/transformers/src/transformers/models/prompt_depth_anything/configuration_prompt_depth_anything.py#L29) | reassemble_hidden_size (`int`, *optional*, defaults to 384):
    The number of input channels of the reassemble layers.
reassemble_factors (`list[int]`, *optional*, defaults to `[4, 2, 1, 0.5]`):
    The up/downsampling ; key declarations: PromptDepthAnythingConfig **Declarations:** `PromptDepthAnythingConfig` (L29). |
| [`src/transformers/models/prompt_depth_anything/convert_prompt_depth_anything_to_hf.py`#L40](../../../../OSS/transformers/src/transformers/models/prompt_depth_anything/convert_prompt_depth_anything_to_hf.py#L40) | Convert Prompt Depth Anything checkpoints from the original repository. URL:
https://github.com/DepthAnything/PromptDA; key declarations: get_dpt_config, transform_qkv_weights, convert_old_keys_to_new_keys, convert_dpt_checkpoint **Declarations:** `get_dpt_config` (L40), `transform_qkv_weights` (L81), `convert_old_keys_to_new_keys` (L133), `convert_dpt_checkpoint` (L154). |
| [`src/transformers/models/prompt_depth_anything/image_processing_pil_prompt_depth_anything.py`#L43](../../../../OSS/transformers/src/transformers/models/prompt_depth_anything/image_processing_pil_prompt_depth_anything.py#L43) | Image processor class for PromptDepthAnything.; key declarations: _constrain_to_multiple_of, _get_resize_output_image_size, PromptDepthAnythingImageProcessorKwargs, PromptDepthAnythingImageProcessorPil **Declarations:** `_constrain_to_multiple_of` (L43), `_get_resize_output_image_size` (L56), `PromptDepthAnythingImageProcessorKwargs` (L83), `PromptDepthAnythingImageProcessorPil` (L102). |
| [`src/transformers/models/prompt_depth_anything/image_processing_prompt_depth_anything.py`#L44](../../../../OSS/transformers/src/transformers/models/prompt_depth_anything/image_processing_prompt_depth_anything.py#L44) | Image processor class for PromptDepthAnything.; key declarations: PromptDepthAnythingImageProcessorKwargs, _constrain_to_multiple_of, _get_resize_output_image_size, PromptDepthAnythingImageProcessor **Declarations:** `PromptDepthAnythingImageProcessorKwargs` (L44), `_constrain_to_multiple_of` (L62), `_get_resize_output_image_size` (L75), `PromptDepthAnythingImageProcessor` (L105). |
| [`src/transformers/models/prompt_depth_anything/modeling_prompt_depth_anything.py`#L33](../../../../OSS/transformers/src/transformers/models/prompt_depth_anything/modeling_prompt_depth_anything.py#L33) | ResidualConvUnit, pre-activate residual unit.

Args:
    config (`[PromptDepthAnythingConfig]`):
        Model configuration class defining the model architecture.; key declarations: PromptDepthAnythingLayer, PromptDepthAnythingPreActResidualLayer, PromptDepthAnythingFeatureFusionLayer, PromptDepthAnythingFeatureFusionStage, PromptDepthAnythingDepthEstimationHead, PromptDepthAnythingPreTrainedModel, PromptDepthAnythingReassembleLayer, PromptDepthAnythingReassembleStage **Declarations:** `PromptDepthAnythingLayer` (L33), `PromptDepthAnythingPreActResidualLayer` (L74), `PromptDepthAnythingFeatureFusionLayer` (L116), `PromptDepthAnythingFeatureFusionStage` (L163), `PromptDepthAnythingDepthEstimationHead` (L191), `PromptDepthAnythingPreTrainedModel` (L242), `PromptDepthAnythingReassembleLayer` (L250), `PromptDepthAnythingReassembleStage` (L272), `PromptDepthAnythingNeck` (L315), `PromptDepthAnythingForDepthEstimation` (L374). |
| [`src/transformers/models/prompt_depth_anything/modular_prompt_depth_anything.py`#L34](../../../../OSS/transformers/src/transformers/models/prompt_depth_anything/modular_prompt_depth_anything.py#L34) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PromptDepthAnythingConfig` (L34), `PromptDepthAnythingLayer` (L38), `PromptDepthAnythingFeatureFusionLayer` (L79), `PromptDepthAnythingFeatureFusionStage` (L114), `PromptDepthAnythingDepthEstimationHead` (L136), `PromptDepthAnythingPreTrainedModel` (L161), `PromptDepthAnythingReassembleLayer` (L169), `PromptDepthAnythingReassembleStage` (L191), `PromptDepthAnythingNeck` (L195), `PromptDepthAnythingForDepthEstimation` (L230). |
| [`tests/models/prompt_depth_anything/__init__.py`](../../../../OSS/transformers/tests/models/prompt_depth_anything/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/prompt_depth_anything/test_image_processing_prompt_depth_anything.py`#L25](../../../../OSS/transformers/tests/models/prompt_depth_anything/test_image_processing_prompt_depth_anything.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PromptDepthAnythingImageProcessingTester` (L25), `PromptDepthAnythingImageProcessingTest` (L35). |
| [`tests/models/prompt_depth_anything/test_modeling_prompt_depth_anything.py`#L41](../../../../OSS/transformers/tests/models/prompt_depth_anything/test_modeling_prompt_depth_anything.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PromptDepthAnythingModelTester` (L41), `PromptDepthAnythingModelTest` (L133), `prepare_img` (L218), `prepare_prompt_depth` (L224), `PromptDepthAnythingModelIntegrationTest` (L233). |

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
