# Sam3 Lite Text model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam3_lite_text.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/sam3_lite_text.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `SAM3-LiteText` (L21), `Overview` (L24), `Usage` (L45), `Sam3LiteTextConfig` (L78), `Sam3LiteTextTextConfig` (L82), `Sam3LiteTextGeometryEncoderConfig` (L86). |
| [`src/transformers/models/sam3_lite_text/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam3_lite_text/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam3_lite_text/configuration_sam3_lite_text.py`#L30](../../../../OSS/transformers/src/transformers/models/sam3_lite_text/configuration_sam3_lite_text.py#L30) | roi_size (`int`, *optional*, defaults to 7):
    ROI size for box pooling operations.; key declarations: Sam3LiteTextGeometryEncoderConfig, Sam3LiteTextDETREncoderConfig, Sam3LiteTextDETRDecoderConfig, Sam3LiteTextMaskDecoderConfig, Sam3LiteTextTextConfig, Sam3LiteTextConfig **Declarations:** `Sam3LiteTextGeometryEncoderConfig` (L30), `Sam3LiteTextDETREncoderConfig` (L52), `Sam3LiteTextDETRDecoderConfig` (L74), `Sam3LiteTextMaskDecoderConfig` (L97), `Sam3LiteTextTextConfig` (L115), `Sam3LiteTextConfig` (L145). |
| [`src/transformers/models/sam3_lite_text/convert_sam3_lite_text_to_hf.py`#L188](../../../../OSS/transformers/src/transformers/models/sam3_lite_text/convert_sam3_lite_text_to_hf.py#L188) | Convert EfficientSAM3 LiteText checkpoints to Hugging Face format.; key declarations: convert_old_keys_to_new_keys, split_qkv, load_original_state_dict, _infer_text_config, get_sam3_lite_text_config, convert_sam3_lite_text_checkpoint, main **Declarations:** `convert_old_keys_to_new_keys` (L188), `split_qkv` (L205), `load_original_state_dict` (L233), `_infer_text_config` (L247), `get_sam3_lite_text_config` (L275), `convert_sam3_lite_text_checkpoint` (L283), `main` (L433). |
| [`src/transformers/models/sam3_lite_text/modeling_sam3_lite_text.py`#L60](../../../../OSS/transformers/src/transformers/models/sam3_lite_text/modeling_sam3_lite_text.py#L60) | last_hidden_state (`torch.Tensor` of shape `(batch_size, sequence_length, hidden_size)`):
    Full sequence of hidden states from the text encoder.
pooler_output (`torch.Tensor` of shape `(batch_size, projection_dim)`):
; key declarations: Sam3LiteTextTextEncoderOutput, Sam3LiteTextTextPositionEmbedding, Sam3LiteTextMobileOneBlock, Sam3LiteTextConvMLP, Sam3LiteTextConvolutionalFeedForward, Sam3LiteTextLayerScaledResidual, Sam3LiteTextRepMixer, Sam3LiteTextRepMixerBlock **Declarations:** `Sam3LiteTextTextEncoderOutput` (L60), `Sam3LiteTextTextPositionEmbedding` (L73), `Sam3LiteTextMobileOneBlock` (L91), `Sam3LiteTextConvMLP` (L115), `Sam3LiteTextConvolutionalFeedForward` (L131), `Sam3LiteTextLayerScaledResidual` (L152), `Sam3LiteTextRepMixer` (L163), `Sam3LiteTextRepMixerBlock` (L177), `eager_attention_forward` (L197), `Sam3LiteTextTextAttention` (L220), `Sam3LiteTextTextMLP` (L279), `Sam3LiteTextTextEncoderLayer` (L294) … 12 more top-level declarations. |
| [`src/transformers/models/sam3_lite_text/modular_sam3_lite_text.py`#L45](../../../../OSS/transformers/src/transformers/models/sam3_lite_text/modular_sam3_lite_text.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Sam3LiteTextGeometryEncoderConfig` (L45), `Sam3LiteTextDETREncoderConfig` (L51), `Sam3LiteTextDETRDecoderConfig` (L57), `Sam3LiteTextMaskDecoderConfig` (L63), `Sam3LiteTextTextConfig` (L69), `Sam3LiteTextConfig` (L99), `Sam3LiteTextTextEncoderOutput` (L155), `Sam3LiteTextTextPositionEmbedding` (L168), `Sam3LiteTextMobileOneBlock` (L186), `Sam3LiteTextConvMLP` (L210), `Sam3LiteTextConvolutionalFeedForward` (L220), `Sam3LiteTextLayerScaledResidual` (L241) … 9 more top-level declarations. |
| [`tests/models/sam3_lite_text/__init__.py`](../../../../OSS/transformers/tests/models/sam3_lite_text/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam3_lite_text/test_modeling_sam3_lite_text.py`#L52](../../../../OSS/transformers/tests/models/sam3_lite_text/test_modeling_sam3_lite_text.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam3LiteTextModelTester` (L52), `Sam3LiteTextModelTest` (L232), `prepare_coco_cat_image` (L770), `prepare_coco_kitchen_image` (L778), `Sam3LiteTextModelIntegrationTest` (L788). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
