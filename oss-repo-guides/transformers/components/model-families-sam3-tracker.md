# Sam3 Tracker model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam3_tracker.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/sam3_tracker.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `SAM3 Tracker` (L20), `Overview` (L29), `Usage example` (L43), `Automatic Mask Generation with Pipeline` (L45), `Basic Image Segmentation` (L61), `Single Point Click` (L63). |
| [`src/transformers/models/sam3_tracker/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam3_tracker/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam3_tracker/configuration_sam3_tracker.py`#L31](../../../../OSS/transformers/src/transformers/models/sam3_tracker/configuration_sam3_tracker.py#L31) | mask_input_channels (`int`, *optional*, defaults to 16):
    The number of channels to be fed to the `MaskDecoder` module.
num_point_embeddings (`int`, *optional*, defaults to 4):
    The number of point embeddings to be; key declarations: Sam3TrackerPromptEncoderConfig, Sam3TrackerMaskDecoderConfig, Sam3TrackerConfig **Declarations:** `Sam3TrackerPromptEncoderConfig` (L31), `Sam3TrackerMaskDecoderConfig` (L57), `Sam3TrackerConfig` (L96). |
| [`src/transformers/models/sam3_tracker/modeling_sam3_tracker.py`#L48](../../../../OSS/transformers/src/transformers/models/sam3_tracker/modeling_sam3_tracker.py#L48) | iou_scores (`torch.Tensor` of shape `(batch_size, point_batch_size, num_masks)`):
    The Intersection over Union (IoU) scores of the predicted masks.
pred_masks (`torch.Tensor` of shape `(batch_size, point_batch_size, n; key declarations: Sam3TrackerImageSegmentationOutput, Sam3TrackerFeedForward, Sam3TrackerPreTrainedModel, Sam3TrackerPositionalEmbedding, Sam3TrackerMaskEmbedding, Sam3TrackerPromptEncoder, eager_attention_forward, Sam3TrackerAttention **Declarations:** `Sam3TrackerImageSegmentationOutput` (L48), `Sam3TrackerFeedForward` (L80), `Sam3TrackerPreTrainedModel` (L116), `Sam3TrackerPositionalEmbedding` (L143), `Sam3TrackerMaskEmbedding` (L168), `Sam3TrackerPromptEncoder` (L195), `eager_attention_forward` (L290), `Sam3TrackerAttention` (L312), `Sam3TrackerTwoWayAttentionBlock` (L383), `Sam3TrackerTwoWayTransformer` (L460), `Sam3TrackerLayerNorm` (L517), `Sam3TrackerMaskDecoder` (L543) … 2 more top-level declarations. |
| [`src/transformers/models/sam3_tracker/modular_sam3_tracker.py`#L48](../../../../OSS/transformers/src/transformers/models/sam3_tracker/modular_sam3_tracker.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Sam3TrackerPromptEncoderConfig` (L48), `Sam3TrackerProcessor` (L64), `Sam3TrackerMaskDecoderConfig` (L70), `Sam3TrackerConfig` (L76), `Sam3TrackerImageSegmentationOutput` (L123), `Sam3TrackerFeedForward` (L127), `Sam3TrackerPreTrainedModel` (L137), `Sam3TrackerPositionalEmbedding` (L147), `Sam3TrackerMaskEmbedding` (L151), `Sam3TrackerPromptEncoder` (L155), `Sam3TrackerAttention` (L159), `Sam3TrackerTwoWayAttentionBlock` (L163) … 4 more top-level declarations. |
| [`src/transformers/models/sam3_tracker/processing_sam3_tracker.py`#L36](../../../../OSS/transformers/src/transformers/models/sam3_tracker/processing_sam3_tracker.py#L36) | Python implementation/support module; key declarations: Sam3TrackerProcessor **Declarations:** `Sam3TrackerProcessor` (L36). |
| [`tests/models/sam3_tracker/__init__.py`](../../../../OSS/transformers/tests/models/sam3_tracker/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam3_tracker/test_modeling_sam3_tracker.py`#L53](../../../../OSS/transformers/tests/models/sam3_tracker/test_modeling_sam3_tracker.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam3TrackerPromptEncoderTester` (L53), `Sam3TrackerMaskDecoderTester` (L89), `Sam3TrackerModelTester` (L137), `Sam3TrackerModelTest` (L241), `prepare_image` (L493), `prepare_groceries_image` (L499), `prepare_dog_img` (L505), `prepare_video` (L511), `Sam3TrackerModelIntegrationTest` (L518). |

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
