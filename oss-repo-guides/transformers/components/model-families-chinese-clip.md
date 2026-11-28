# Chinese Clip model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/chinese_clip.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/chinese_clip.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Chinese-CLIP` (L18), `Overview` (L21), `Usage example` (L32), `Squirtle, Bulbasaur, Charmander, Pikachu in English` (L48), `compute image feature` (L51), `compute text features` (L56). |
| [`src/transformers/models/chinese_clip/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/chinese_clip/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/chinese_clip/configuration_chinese_clip.py`#L31](../../../../OSS/transformers/src/transformers/models/chinese_clip/configuration_chinese_clip.py#L31) | type_vocab_size (`int`, *optional*, defaults to 2):
    The vocabulary size of the `token_type_ids` passed when calling [`ChineseCLIPModel`].

Example:

```python
>>> from transformers import ChineseCLIPTextConfig, Chine; key declarations: ChineseCLIPTextConfig, ChineseCLIPVisionConfig, ChineseCLIPConfig **Declarations:** `ChineseCLIPTextConfig` (L31), `ChineseCLIPVisionConfig` (L82), `ChineseCLIPConfig` (L126). |
| [`src/transformers/models/chinese_clip/convert_chinese_clip_original_pytorch_to_hf.py`#L22](../../../../OSS/transformers/src/transformers/models/chinese_clip/convert_chinese_clip_original_pytorch_to_hf.py#L22) | Copy/paste/tweak model's weights to transformers design.; key declarations: copy_attn_layer, copy_mlp, copy_linear, copy_layer, copy_layers, copy_text_model_and_projection, copy_vision_model_and_projection, convert_chinese_clip_checkpoint **Declarations:** `copy_attn_layer` (L22), `copy_mlp` (L42), `copy_linear` (L47), `copy_layer` (L52), `copy_layers` (L64), `copy_text_model_and_projection` (L69), `copy_vision_model_and_projection` (L78), `convert_chinese_clip_checkpoint` (L96). |
| [`src/transformers/models/chinese_clip/image_processing_chinese_clip.py`#L22](../../../../OSS/transformers/src/transformers/models/chinese_clip/image_processing_chinese_clip.py#L22) | Image processor class for Chinese-CLIP.; key declarations: ChineseCLIPImageProcessor **Declarations:** `ChineseCLIPImageProcessor` (L22). |
| [`src/transformers/models/chinese_clip/image_processing_pil_chinese_clip.py`#L22](../../../../OSS/transformers/src/transformers/models/chinese_clip/image_processing_pil_chinese_clip.py#L22) | Image processor class for Chinese-CLIP.; key declarations: ChineseCLIPImageProcessorPil **Declarations:** `ChineseCLIPImageProcessorPil` (L22). |
| [`src/transformers/models/chinese_clip/modeling_chinese_clip.py`#L44](../../../../OSS/transformers/src/transformers/models/chinese_clip/modeling_chinese_clip.py#L44) | loss (`torch.Tensor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):
    Contrastive loss for image-text similarity.
logits_per_image (`torch.Tensor` of shape `(image_batch_size, text_batch_size)`):
; key declarations: ChineseCLIPOutput, ChineseCLIPTextEmbeddings, ChineseCLIPVisionEmbeddings, eager_attention_forward, ChineseCLIPTextSelfAttention, ChineseCLIPTextSelfOutput, ChineseCLIPTextAttention, ChineseCLIPVisionAttention **Declarations:** `ChineseCLIPOutput` (L44), `ChineseCLIPTextEmbeddings` (L76), `ChineseCLIPVisionEmbeddings` (L132), `eager_attention_forward` (L215), `ChineseCLIPTextSelfAttention` (L237), `ChineseCLIPTextSelfOutput` (L292), `ChineseCLIPTextAttention` (L306), `ChineseCLIPVisionAttention` (L328), `ChineseCLIPTextIntermediate` (L386), `ChineseCLIPTextOutput` (L401), `ChineseCLIPVisionMLP` (L415), `ChineseCLIPTextLayer` (L430) … 11 more top-level declarations. |
| [`src/transformers/models/chinese_clip/modular_chinese_clip.py`#L56](../../../../OSS/transformers/src/transformers/models/chinese_clip/modular_chinese_clip.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `ChineseCLIPTextConfig` (L56), `ChineseCLIPVisionConfig` (L95), `ChineseCLIPConfig` (L114), `ChineseCLIPOutput` (L142), `ChineseCLIPTextEmbeddings` (L146), `ChineseCLIPVisionEmbeddings` (L150), `ChineseCLIPTextSelfAttention` (L154), `ChineseCLIPTextSelfOutput` (L160), `ChineseCLIPTextAttention` (L164), `ChineseCLIPVisionAttention` (L168), `ChineseCLIPTextIntermediate` (L172), `ChineseCLIPTextOutput` (L176) … 10 more top-level declarations. |
| [`src/transformers/models/chinese_clip/processing_chinese_clip.py`#L23](../../../../OSS/transformers/src/transformers/models/chinese_clip/processing_chinese_clip.py#L23) | Image/Text processor class for Chinese-CLIP; key declarations: ChineseCLIPProcessor **Declarations:** `ChineseCLIPProcessor` (L23). |
| [`tests/models/chinese_clip/__init__.py`](../../../../OSS/transformers/tests/models/chinese_clip/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/chinese_clip/test_image_processing_chinese_clip.py`#L23](../../../../OSS/transformers/tests/models/chinese_clip/test_image_processing_chinese_clip.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ChineseCLIPImageProcessingTester` (L23), `ChineseCLIPImageProcessingTest` (L34), `ChineseCLIPImageProcessingTestFourChannels` (L48). |
| [`tests/models/chinese_clip/test_modeling_chinese_clip.py`#L57](../../../../OSS/transformers/tests/models/chinese_clip/test_modeling_chinese_clip.py#L57) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ChineseCLIPTextModelTester` (L57), `ChineseCLIPVisionModelTester` (L218), `ChineseCLIPTextModelTest` (L293), `ChineseCLIPVisionModelTest` (L380), `ChineseCLIPModelTester` (L441), `ChineseCLIPModelTest` (L521), `prepare_img` (L569), `ChineseCLIPModelIntegrationTest` (L577). |
| [`tests/models/chinese_clip/test_processing_chinese_clip.py`#L30](../../../../OSS/transformers/tests/models/chinese_clip/test_processing_chinese_clip.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ChineseCLIPProcessorTest` (L30). |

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
