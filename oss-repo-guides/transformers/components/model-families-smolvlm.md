# Smolvlm model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/smolvlm.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/smolvlm.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SmolVLM` (L18), `Overview` (L25), `Usage tips` (L35), `Usage example` (L54), `Single Media inference` (L56), `Video` (L93). |
| [`src/transformers/models/smolvlm/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/smolvlm/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/smolvlm/configuration_smolvlm.py`#L35](../../../../OSS/transformers/src/transformers/models/smolvlm/configuration_smolvlm.py#L35) | Example:

```python
>>> from transformers.models.smolvlm.modeling_smolvlm import SmolVLMVisionTransformer
>>> from transformers.models.smolvlm.configuration_smolvlm import SmolVLMVisionConfig

>>> # Initializing a SmolVL; key declarations: SmolVLMVisionConfig, SmolVLMConfig **Declarations:** `SmolVLMVisionConfig` (L35), `SmolVLMConfig` (L71). |
| [`src/transformers/models/smolvlm/image_processing_pil_smolvlm.py`#L42](../../../../OSS/transformers/src/transformers/models/smolvlm/image_processing_pil_smolvlm.py#L42) | do_image_splitting (`bool`, *optional*, defaults to `True`):
    Whether to split the image into sub-images concatenated with the original image. They are split into patches
    such that each patch has a size of `max_im; key declarations: SmolVLMImageProcessorKwargs, _make_pixel_mask, _resize_output_size_rescale_to_max_len, _resize_output_size_scale_below_upper_bound, get_max_height_width, get_num_channels, get_resize_output_image_size, SmolVLMImageProcessorPil **Declarations:** `SmolVLMImageProcessorKwargs` (L42), `_make_pixel_mask` (L58), `_resize_output_size_rescale_to_max_len` (L71), `_resize_output_size_scale_below_upper_bound` (L109), `get_max_height_width` (L140), `get_num_channels` (L154), `get_resize_output_image_size` (L165), `SmolVLMImageProcessorPil` (L190). |
| [`src/transformers/models/smolvlm/image_processing_smolvlm.py`#L44](../../../../OSS/transformers/src/transformers/models/smolvlm/image_processing_smolvlm.py#L44) | do_image_splitting (`bool`, *optional*, defaults to `True`):
    Whether to split the image into sub-images concatenated with the original image. They are split into patches
    such that each patch has a size of `max_im; key declarations: SmolVLMImageProcessorKwargs, _resize_output_size_rescale_to_max_len, _resize_output_size_scale_below_upper_bound, get_resize_output_image_size, get_max_height_width, get_num_channels, get_device_from_images, SmolVLMImageProcessor **Declarations:** `SmolVLMImageProcessorKwargs` (L44), `_resize_output_size_rescale_to_max_len` (L63), `_resize_output_size_scale_below_upper_bound` (L100), `get_resize_output_image_size` (L131), `get_max_height_width` (L155), `get_num_channels` (L169), `get_device_from_images` (L180), `SmolVLMImageProcessor` (L191). |
| [`src/transformers/models/smolvlm/modeling_smolvlm.py`#L55](../../../../OSS/transformers/src/transformers/models/smolvlm/modeling_smolvlm.py#L55) | This is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of variable
resolution.

The modifications are adapted from [Patch n' Pack: NaViT, a Vision Transformer for any Aspect Ratio ; key declarations: SmolVLMPreTrainedModel, SmolVLMVisionEmbeddings, eager_attention_forward, SmolVLMVisionAttention, SmolVLMVisionMLP, SmolVLMEncoderLayer, SmolVLMEncoder, SmolVLMVisionTransformer **Declarations:** `SmolVLMPreTrainedModel` (L55), `SmolVLMVisionEmbeddings` (L67), `eager_attention_forward` (L140), `SmolVLMVisionAttention` (L163), `SmolVLMVisionMLP` (L222), `SmolVLMEncoderLayer` (L237), `SmolVLMEncoder` (L271), `SmolVLMVisionTransformer` (L310), `SmolVLMBaseModelOutputWithPast` (L380), `SmolVLMSimpleMLP` (L390), `SmolVLMConnector` (L401), `SmolVLMModel` (L429) … 2 more top-level declarations. |
| [`src/transformers/models/smolvlm/modular_smolvlm.py`#L46](../../../../OSS/transformers/src/transformers/models/smolvlm/modular_smolvlm.py#L46) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SmolVLMVisionConfig` (L46), `SmolVLMPreTrainedModel` (L67), `SmolVLMVisionTransformer` (L71), `SmolVLMConfig` (L77), `SmolVLMImageProcessor` (L96), `SmolVLMImageProcessorPil` (L100), `SmolVLMBaseModelOutputWithPast` (L104), `SmolVLMModel` (L108), `SmolVLMForConditionalGeneration` (L272). |
| [`src/transformers/models/smolvlm/processing_smolvlm.py`#L48](../../../../OSS/transformers/src/transformers/models/smolvlm/processing_smolvlm.py#L48) | Processor class for SmolVLM.; key declarations: _prompt_split_image, _prompt_single_image, get_image_prompt_string, SmolVLMProcessor **Declarations:** `_prompt_split_image` (L48), `_prompt_single_image` (L69), `get_image_prompt_string` (L79), `SmolVLMProcessor` (L95). |
| [`src/transformers/models/smolvlm/video_processing_smolvlm.py`#L48](../../../../OSS/transformers/src/transformers/models/smolvlm/video_processing_smolvlm.py#L48) | Get the maximum height and width across all videos in a batch.; key declarations: get_max_height_width, get_resize_output_image_size, SmolVLMVideoProcessorInitKwargs, SmolVLMVideoProcessor **Declarations:** `get_max_height_width` (L48), `get_resize_output_image_size` (L60), `SmolVLMVideoProcessorInitKwargs` (L100), `SmolVLMVideoProcessor` (L111). |
| [`tests/models/smolvlm/__init__.py`](../../../../OSS/transformers/tests/models/smolvlm/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/smolvlm/test_image_processing_smolvlm.py`#L34](../../../../OSS/transformers/tests/models/smolvlm/test_image_processing_smolvlm.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SmolVLMImageProcessingTester` (L34), `SmolVLMImageProcessingTest` (L114). |
| [`tests/models/smolvlm/test_modeling_smolvlm.py`#L57](../../../../OSS/transformers/tests/models/smolvlm/test_modeling_smolvlm.py#L57) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SmolVLMVisionText2TextModelTester` (L57), `SmolVLMModelTest` (L169), `SmolVLMForConditionalGenerationModelTest` (L208), `SmolVLMForConditionalGenerationIntegrationTest` (L258). |
| [`tests/models/smolvlm/test_processing_smolvlm.py`#L28](../../../../OSS/transformers/tests/models/smolvlm/test_processing_smolvlm.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SmolVLMProcessorTest` (L28). |
| [`tests/models/smolvlm/test_video_processing_smolvlm.py`#L29](../../../../OSS/transformers/tests/models/smolvlm/test_video_processing_smolvlm.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SmolVLMVideoProcessingTester` (L29), `SmolVLMVideoProcessingTest` (L94). |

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
