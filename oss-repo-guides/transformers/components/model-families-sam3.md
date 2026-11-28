# Sam3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sam3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SAM3` (L18), `Overview` (L27), `Usage examples with 🤗 Transformers` (L39), `Text-Only Prompts` (L41), `Load image` (L54), `Segment using text prompt` (L58). |
| [`src/transformers/models/sam3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam3/configuration_sam3.py`#L25](../../../../OSS/transformers/src/transformers/models/sam3/configuration_sam3.py#L25) | SAM3 model configuration; key declarations: Sam3ViTConfig, Sam3VisionConfig, Sam3GeometryEncoderConfig, Sam3DETREncoderConfig, Sam3DETRDecoderConfig, Sam3MaskDecoderConfig, Sam3Config **Declarations:** `Sam3ViTConfig` (L25), `Sam3VisionConfig` (L68), `Sam3GeometryEncoderConfig` (L112), `Sam3DETREncoderConfig` (L134), `Sam3DETRDecoderConfig` (L156), `Sam3MaskDecoderConfig` (L179), `Sam3Config` (L197). |
| [`src/transformers/models/sam3/convert_sam3_to_hf.py`#L172](../../../../OSS/transformers/src/transformers/models/sam3/convert_sam3_to_hf.py#L172) | Convert SAM3 checkpoints from the original implementation to HuggingFace format.

Original repository: https://github.com/facebookresearch/segment-anything-3; key declarations: convert_old_keys_to_new_keys, split_qkv, load_original_state_dict, get_sam3_config, convert_sam3_checkpoint, main **Declarations:** `convert_old_keys_to_new_keys` (L172), `split_qkv` (L198), `load_original_state_dict` (L249), `get_sam3_config` (L267), `convert_sam3_checkpoint` (L296), `main` (L427). |
| [`src/transformers/models/sam3/image_processing_sam3.py`#L51](../../../../OSS/transformers/src/transformers/models/sam3/image_processing_sam3.py#L51) | mask_size (`dict[str, int]`, *optional*):
    The size `{"height": int, "width": int}` to resize the segmentation maps to.; key declarations: Sam3ImageProcessorKwargs, _compute_stability_score, _batched_mask_to_box, _is_box_near_crop_edge, _pad_masks, _generate_crop_boxes, _generate_per_layer_crops, _build_point_grid **Declarations:** `Sam3ImageProcessorKwargs` (L51), `_compute_stability_score` (L60), `_batched_mask_to_box` (L71), `_is_box_near_crop_edge` (L120), `_pad_masks` (L138), `_generate_crop_boxes` (L150), `_generate_per_layer_crops` (L202), `_build_point_grid` (L236), `_generate_crop_images` (L246), `_normalize_coordinates` (L269), `_rle_to_mask` (L297), `_post_process_for_mask_generation` (L311) … 3 more top-level declarations. |
| [`src/transformers/models/sam3/modeling_sam3.py`#L66](../../../../OSS/transformers/src/transformers/models/sam3/modeling_sam3.py#L66) | fpn_hidden_states (`tuple[torch.Tensor]`):
    Tuple of multi-level FPN feature maps.
fpn_position_encoding (`tuple[torch.Tensor]`):
    Tuple of position encodings for each FPN level.; key declarations: Sam3VisionEncoderOutput, Sam3GeometryEncoderOutput, Sam3DETREncoderOutput, Sam3DETRDecoderOutput, Sam3MaskDecoderOutput, Sam3ImageSegmentationOutput, inverse_sigmoid, concat_padded_sequences **Declarations:** `Sam3VisionEncoderOutput` (L66), `Sam3GeometryEncoderOutput` (L80), `Sam3DETREncoderOutput` (L94), `Sam3DETRDecoderOutput` (L120), `Sam3MaskDecoderOutput` (L143), `Sam3ImageSegmentationOutput` (L160), `inverse_sigmoid` (L208), `concat_padded_sequences` (L216), `box_cxcywh_to_xyxy` (L270), `Sam3MLP` (L277), `eager_attention_forward` (L294), `Sam3Attention` (L322) … 12 more top-level declarations. |
| [`src/transformers/models/sam3/modular_sam3.py`#L26](../../../../OSS/transformers/src/transformers/models/sam3/modular_sam3.py#L26) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `_scale_boxes` (L26), `Sam3ImageProcessor` (L54). |
| [`src/transformers/models/sam3/processing_sam3.py`#L35](../../../../OSS/transformers/src/transformers/models/sam3/processing_sam3.py#L35) | Processor class for SAM3.; key declarations: box_cxcywh_to_xyxy, box_cxcywh_to_xywh, box_xywh_to_xyxy, box_xywh_to_cxcywh, box_xyxy_to_xywh, box_xyxy_to_cxcywh, box_area, Sam3Processor **Declarations:** `box_cxcywh_to_xyxy` (L35), `box_cxcywh_to_xywh` (L41), `box_xywh_to_xyxy` (L47), `box_xywh_to_cxcywh` (L53), `box_xyxy_to_xywh` (L59), `box_xyxy_to_cxcywh` (L65), `box_area` (L71), `Sam3Processor` (L87). |
| [`tests/models/sam3/__init__.py`](../../../../OSS/transformers/tests/models/sam3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam3/test_image_processing_sam3.py`#L33](../../../../OSS/transformers/tests/models/sam3/test_image_processing_sam3.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam3ImageProcessingTester` (L33), `Sam3ImageProcessingTest` (L57). |
| [`tests/models/sam3/test_modeling_sam3.py`#L54](../../../../OSS/transformers/tests/models/sam3/test_modeling_sam3.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam3VisionModelTester` (L54), `Sam3VisionModelTest` (L140), `Sam3ModelTester` (L222), `Sam3ModelTest` (L395), `prepare_coco_cat_image` (L980), `prepare_coco_kitchen_image` (L988), `Sam3ModelIntegrationTest` (L997), `Sam3SinePositionEmbeddingTest` (L1564). |
| [`tests/models/sam3/test_processing_sam3.py`#L26](../../../../OSS/transformers/tests/models/sam3/test_processing_sam3.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam3ProcessorTest` (L26). |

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
