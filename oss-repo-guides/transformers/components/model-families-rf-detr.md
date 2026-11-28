# Rf Detr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/rf_detr.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/rf_detr.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `RF-DETR` (L24), `prepare image for the model` (L88), `Visualizing results with supervision` (L106), `Resources` (L194), `RfDetrConfig` (L199), `RfDetrDinov2Config` (L203). |
| [`src/transformers/models/rf_detr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/rf_detr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/rf_detr/configuration_rf_detr.py`#L30](../../../../OSS/transformers/src/transformers/models/rf_detr/configuration_rf_detr.py#L30) | layerscale_value (`float`, *optional*, defaults to 1.0):
    Initial value to use for layer scale.
drop_path_rate (`float`, *optional*, defaults to 0.0):
    Stochastic depth rate per sample (when applied in the main pat; key declarations: RfDetrDinov2Config, RfDetrConfig **Declarations:** `RfDetrDinov2Config` (L30), `RfDetrConfig` (L103). |
| [`src/transformers/models/rf_detr/convert_rf_detr_weights_to_hf.py`#L136](../../../../OSS/transformers/src/transformers/models/rf_detr/convert_rf_detr_weights_to_hf.py#L136) | Convert RF-DETR checkpoints to transformers format.; key declarations: get_model_config, convert_rf_detr_checkpoint, main **Declarations:** `get_model_config` (L136), `convert_rf_detr_checkpoint` (L163), `main` (L245). |
| [`src/transformers/models/rf_detr/image_processing_rf_detr.py`#L55](../../../../OSS/transformers/src/transformers/models/rf_detr/image_processing_rf_detr.py#L55) | format (`str`, *optional*, defaults to `AnnotationFormat.COCO_DETECTION`):
    Data format of the annotations. One of "coco_detection" or "coco_panoptic".
do_convert_annotations (`bool`, *optional*, defaults to `True`):
; key declarations: RfDetrImageProcessorKwargs, binary_mask_to_rle, convert_segmentation_to_rle, convert_coco_poly_to_mask, prepare_coco_detection_annotation, RfDetrImageProcessor **Declarations:** `RfDetrImageProcessorKwargs` (L55), `binary_mask_to_rle` (L72), `convert_segmentation_to_rle` (L96), `convert_coco_poly_to_mask` (L118), `prepare_coco_detection_annotation` (L153), `RfDetrImageProcessor` (L218). |
| [`src/transformers/models/rf_detr/modeling_rf_detr.py`#L44](../../../../OSS/transformers/src/transformers/models/rf_detr/modeling_rf_detr.py#L44) | This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial
`hidden_states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a
Transformer.; key declarations: RfDetrDinov2PatchEmbeddings, RfDetrDinov2Embeddings, eager_attention_forward, RfDetrDinov2Attention, RfDetrDinov2LayerScale, RfDetrDinov2MLP, RfDetrDinov2SwiGLUFFN, RfDetrDinov2DropPath **Declarations:** `RfDetrDinov2PatchEmbeddings` (L44), `RfDetrDinov2Embeddings` (L75), `eager_attention_forward` (L193), `RfDetrDinov2Attention` (L221), `RfDetrDinov2LayerScale` (L270), `RfDetrDinov2MLP` (L279), `RfDetrDinov2SwiGLUFFN` (L296), `RfDetrDinov2DropPath` (L312), `RfDetrDinov2Layer` (L336), `RfDetrDinov2PreTrainedModel` (L413), `RfDetrDinov2Encoder` (L448), `RfDetrDinov2Backbone` (L472) … 12 more top-level declarations. |
| [`src/transformers/models/rf_detr/modular_rf_detr.py`#L87](../../../../OSS/transformers/src/transformers/models/rf_detr/modular_rf_detr.py#L87) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `RfDetrImageProcessor` (L87), `RfDetrDinov2Config` (L400), `RfDetrConfig` (L451), `RfDetrDinov2Embeddings` (L552), `RfDetrDinov2Layer` (L655), `RfDetrDinov2PreTrainedModel` (L722), `RfDetrDinov2Encoder` (L726), `RfDetrDinov2Backbone` (L732), `RfDetrLayerNorm` (L824), `RfDetrConvNormLayer` (L828), `RfDetrC2FLayer` (L849), `RfDetrScaleProjector` (L853) … 11 more top-level declarations. |
| [`tests/models/rf_detr/__init__.py`](../../../../OSS/transformers/tests/models/rf_detr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/rf_detr/test_modeling_rf_detr.py`#L48](../../../../OSS/transformers/tests/models/rf_detr/test_modeling_rf_detr.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_img` (L48), `RfDetrModelTester` (L53), `RfDetrModelTest` (L201), `RfDetrModelIntegrationTest` (L444), `RfDetrDinov2ModelTester` (L621), `RfDetrDinov2BackboneTest` (L698). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
