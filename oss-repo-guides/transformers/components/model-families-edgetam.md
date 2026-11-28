# Edgetam model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/edgetam.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/edgetam.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `EdgeTAM` (L24), `Overview` (L26), `Usage example` (L39), `Automatic Mask Generation with Pipeline` (L41), `Basic Image Segmentation` (L57), `Single Point Click` (L59). |
| [`src/transformers/models/edgetam/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/edgetam/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/edgetam/configuration_edgetam.py`#L29](../../../../OSS/transformers/src/transformers/models/edgetam/configuration_edgetam.py#L29) | backbone_channel_list (`List[int]`, *optional*, defaults to `[384, 192, 96, 48]`):
    The list of channel dimensions for the backbone.
backbone_feature_sizes (`List[List[int]]`, *optional*, defaults to `[[256, 256], [12; key declarations: EdgeTamVisionConfig, EdgeTamPromptEncoderConfig, EdgeTamMaskDecoderConfig, EdgeTamConfig **Declarations:** `EdgeTamVisionConfig` (L29), `EdgeTamPromptEncoderConfig` (L88), `EdgeTamMaskDecoderConfig` (L113), `EdgeTamConfig` (L152). |
| [`src/transformers/models/edgetam/convert_edgetam_to_hf.py`#L42](../../../../OSS/transformers/src/transformers/models/edgetam/convert_edgetam_to_hf.py#L42) | Convert SAM checkpoints from the original repository.

URL: https://github.com/facebookresearch/segment-anything-2.; key declarations: get_config, replace_keys, convert_edgetam_checkpoint **Declarations:** `get_config` (L42), `replace_keys` (L111), `convert_edgetam_checkpoint` (L192). |
| [`src/transformers/models/edgetam/modeling_edgetam.py`#L57](../../../../OSS/transformers/src/transformers/models/edgetam/modeling_edgetam.py#L57) | LayerNorm that supports two data formats: channels_last (default) or channels_first.
The ordering of the dimensions in the inputs. channels_last corresponds to inputs with shape (batch_size, height,
width, channels) whil; key declarations: EdgeTamLayerNorm, EdgeTamVisionEncoderOutput, eager_attention_forward, EdgeTamAttention, EdgeTamTwoWayAttentionBlock, EdgeTamFeedForward, EdgeTamPreTrainedModel, EdgeTamSinePositionEmbedding **Declarations:** `EdgeTamLayerNorm` (L57), `EdgeTamVisionEncoderOutput` (L85), `eager_attention_forward` (L101), `EdgeTamAttention` (L123), `EdgeTamTwoWayAttentionBlock` (L194), `EdgeTamFeedForward` (L271), `EdgeTamPreTrainedModel` (L302), `EdgeTamSinePositionEmbedding` (L321), `EdgeTamVisionNeck` (L398), `EdgeTamVisionModel` (L455), `EdgeTamImageSegmentationOutput` (L503), `EdgeTamPositionalEmbedding` (L535) … 5 more top-level declarations. |
| [`src/transformers/models/edgetam/modular_edgetam.py`#L42](../../../../OSS/transformers/src/transformers/models/edgetam/modular_edgetam.py#L42) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `EdgeTamVisionConfig` (L42), `EdgeTamPromptEncoderConfig` (L101), `EdgeTamMaskDecoderConfig` (L107), `EdgeTamConfig` (L113), `EdgeTamLayerNorm` (L152), `EdgeTamVisionEncoderOutput` (L156), `EdgeTamAttention` (L160), `EdgeTamTwoWayAttentionBlock` (L164), `EdgeTamFeedForward` (L168), `EdgeTamPreTrainedModel` (L173), `EdgeTamVisionModel` (L190), `EdgeTamModel` (L228). |
| [`tests/models/edgetam/__init__.py`](../../../../OSS/transformers/tests/models/edgetam/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/edgetam/test_modeling_edgetam.py`#L55](../../../../OSS/transformers/tests/models/edgetam/test_modeling_edgetam.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EdgeTamPromptEncoderTester` (L55), `EdgeTamMaskDecoderTester` (L89), `EdgeTamModelTester` (L135), `EdgeTamModelTest` (L227), `prepare_image` (L434), `prepare_groceries_image` (L440), `prepare_dog_img` (L446), `prepare_video` (L452), `EdgeTamModelIntegrationTest` (L459). |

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
