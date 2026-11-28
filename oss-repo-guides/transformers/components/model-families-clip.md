# Clip model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/clip.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/clip.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `CLIP` (L25), `Notes` (L84), `CLIPConfig` (L88), `CLIPTextConfig` (L92), `CLIPVisionConfig` (L96), `CLIPTokenizer` (L100). |
| [`src/transformers/models/clip/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/clip/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/clip/configuration_clip.py`#L27](../../../../OSS/transformers/src/transformers/models/clip/configuration_clip.py#L27) | CLIP model configuration; key declarations: CLIPTextConfig, CLIPVisionConfig, CLIPConfig **Declarations:** `CLIPTextConfig` (L27), `CLIPVisionConfig` (L77), `CLIPConfig` (L122). |
| [`src/transformers/models/clip/convert_clip_original_pytorch_to_hf.py`#L23](../../../../OSS/transformers/src/transformers/models/clip/convert_clip_original_pytorch_to_hf.py#L23) | Copy/paste/tweak model's weights to transformers design.; key declarations: copy_attn_layer, copy_mlp, copy_linear, copy_layer, copy_layers, copy_encoder, copy_text_model_and_projection, copy_vison_model_and_projection **Declarations:** `copy_attn_layer` (L23), `copy_mlp` (L43), `copy_linear` (L48), `copy_layer` (L53), `copy_layers` (L65), `copy_encoder` (L70), `copy_text_model_and_projection` (L82), `copy_vison_model_and_projection` (L90), `convert_clip_checkpoint` (L108). |
| [`src/transformers/models/clip/image_processing_clip.py`#L23](../../../../OSS/transformers/src/transformers/models/clip/image_processing_clip.py#L23) | Image processor class for CLIP.; key declarations: CLIPImageProcessor **Declarations:** `CLIPImageProcessor` (L23). |
| [`src/transformers/models/clip/image_processing_pil_clip.py`#L23](../../../../OSS/transformers/src/transformers/models/clip/image_processing_pil_clip.py#L23) | Image processor class for CLIP.; key declarations: CLIPImageProcessorPil **Declarations:** `CLIPImageProcessorPil` (L23). |
| [`src/transformers/models/clip/modeling_clip.py`#L47](../../../../OSS/transformers/src/transformers/models/clip/modeling_clip.py#L47) | PyTorch CLIP model.; key declarations: contrastive_loss, image_text_contrastive_loss, _get_vector_norm, CLIPVisionModelOutput, CLIPTextModelOutput, CLIPOutput, CLIPVisionEmbeddings, CLIPTextEmbeddings **Declarations:** `contrastive_loss` (L47), `image_text_contrastive_loss` (L51), `_get_vector_norm` (L57), `CLIPVisionModelOutput` (L74), `CLIPTextModelOutput` (L92), `CLIPOutput` (L106), `CLIPVisionEmbeddings` (L138), `CLIPTextEmbeddings` (L221), `eager_attention_forward` (L259), `CLIPAttention` (L280), `CLIPMLP` (L338), `CLIPEncoderLayer` (L353) … 9 more top-level declarations. |
| [`src/transformers/models/clip/processing_clip.py`#L23](../../../../OSS/transformers/src/transformers/models/clip/processing_clip.py#L23) | Image/Text processor class for CLIP; key declarations: CLIPProcessor **Declarations:** `CLIPProcessor` (L23). |
| [`src/transformers/models/clip/tokenization_clip.py`#L28](../../../../OSS/transformers/src/transformers/models/clip/tokenization_clip.py#L28) | Tokenization classes for CLIP.; key declarations: CLIPTokenizer **Declarations:** `CLIPTokenizer` (L28). |
| [`tests/models/clip/__init__.py`](../../../../OSS/transformers/tests/models/clip/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/clip/test_image_processing_clip.py`#L23](../../../../OSS/transformers/tests/models/clip/test_image_processing_clip.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CLIPImageProcessingTester` (L23), `CLIPImageProcessingTest` (L34). |
| [`tests/models/clip/test_modeling_clip.py`#L70](../../../../OSS/transformers/tests/models/clip/test_modeling_clip.py#L70) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CLIPVisionModelTester` (L70), `CLIPModelTesterMixin` (L160), `CLIPVisionModelTest` (L199), `CLIPTextModelTester` (L290), `CLIPTextModelTest` (L376), `CLIPModelTester` (L445), `CLIPModelTest` (L509), `CLIPForImageClassificationModelTester` (L638), `CLIPForImageClassificationModelTest` (L661), `prepare_img` (L705), `CLIPModelIntegrationTest` (L713). |
| [`tests/models/clip/test_processing_clip.py`#L28](../../../../OSS/transformers/tests/models/clip/test_processing_clip.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CLIPProcessorTest` (L28). |
| [`tests/models/clip/test_tokenization_clip.py`#L10](../../../../OSS/transformers/tests/models/clip/test_tokenization_clip.py#L10) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CLIPTokenizationTest` (L10). |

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
