# Sam2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sam2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SAM2` (L18), `Overview` (L27), `Usage example` (L47), `Automatic Mask Generation with Pipeline` (L49), `Basic Image Segmentation` (L65), `Single Point Click` (L67). |
| [`src/transformers/models/sam2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam2/configuration_sam2.py`#L25](../../../../OSS/transformers/src/transformers/models/sam2/configuration_sam2.py#L25) | SAM2 model configuration; key declarations: Sam2HieraDetConfig, Sam2VisionConfig, Sam2PromptEncoderConfig, Sam2MaskDecoderConfig, Sam2Config **Declarations:** `Sam2HieraDetConfig` (L25), `Sam2VisionConfig` (L103), `Sam2PromptEncoderConfig` (L156), `Sam2MaskDecoderConfig` (L181), `Sam2Config` (L220). |
| [`src/transformers/models/sam2/convert_sam2_to_hf.py`#L42](../../../../OSS/transformers/src/transformers/models/sam2/convert_sam2_to_hf.py#L42) | Convert SAM checkpoints from the original repository.

URL: https://github.com/facebookresearch/segment-anything-2.; key declarations: get_config, replace_keys, convert_sam2_checkpoint **Declarations:** `get_config` (L42), `replace_keys` (L137), `convert_sam2_checkpoint` (L218). |
| [`src/transformers/models/sam2/image_processing_sam2.py`#L48](../../../../OSS/transformers/src/transformers/models/sam2/image_processing_sam2.py#L48) | mask_size (`dict[str, int]`, *optional*):
    The size `{"height": int, "width": int}` to resize the segmentation maps to.; key declarations: Sam2ImageProcessorKwargs, _compute_stability_score, _batched_mask_to_box, _is_box_near_crop_edge, _pad_masks, _generate_crop_boxes, _generate_per_layer_crops, _build_point_grid **Declarations:** `Sam2ImageProcessorKwargs` (L48), `_compute_stability_score` (L57), `_batched_mask_to_box` (L68), `_is_box_near_crop_edge` (L117), `_pad_masks` (L135), `_generate_crop_boxes` (L147), `_generate_per_layer_crops` (L199), `_build_point_grid` (L233), `_generate_crop_images` (L243), `_normalize_coordinates` (L266), `_rle_to_mask` (L294), `_post_process_for_mask_generation` (L308) … 2 more top-level declarations. |
| [`src/transformers/models/sam2/modeling_sam2.py`#L56](../../../../OSS/transformers/src/transformers/models/sam2/modeling_sam2.py#L56) | last_hidden_state (`torch.Tensor` of shape `(batch_size, height, width, hidden_size)`):
    Sequence of hidden-states at the output of the last layer of the model.
fpn_hidden_states (`tuple(torch.Tensor)`):
    Tuple of ; key declarations: Sam2VisionEncoderOutput, Sam2ImageSegmentationOutput, Sam2PatchEmbeddings, Sam2SinePositionEmbedding, Sam2VisionNeck, eager_attention_forward, do_pool, Sam2MultiScaleAttention **Declarations:** `Sam2VisionEncoderOutput` (L56), `Sam2ImageSegmentationOutput` (L74), `Sam2PatchEmbeddings` (L106), `Sam2SinePositionEmbedding` (L139), `Sam2VisionNeck` (L216), `eager_attention_forward` (L268), `do_pool` (L290), `Sam2MultiScaleAttention` (L301), `Sam2FeedForward` (L367), `window_partition` (L397), `window_unpartition` (L428), `Sam2MultiScaleBlock` (L457) … 12 more top-level declarations. |
| [`src/transformers/models/sam2/modular_sam2.py`#L74](../../../../OSS/transformers/src/transformers/models/sam2/modular_sam2.py#L74) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Sam2ImageProcessorKwargs` (L74), `Sam2ImageProcessor` (L84), `Sam2VisionEncoderOutput` (L268), `Sam2ImageSegmentationOutput` (L286), `Sam2PatchEmbeddings` (L318), `Sam2SinePositionEmbedding` (L351), `Sam2VisionNeck` (L355), `do_pool` (L407), `Sam2MultiScaleAttention` (L418), `Sam2FeedForward` (L484), `Sam2MultiScaleBlock` (L514), `Sam2HieraDetModelOutput` (L612) … 12 more top-level declarations. |
| [`src/transformers/models/sam2/processing_sam2.py`#L37](../../../../OSS/transformers/src/transformers/models/sam2/processing_sam2.py#L37) | Processor class for SAM2.; key declarations: Sam2Processor **Declarations:** `Sam2Processor` (L37). |
| [`tests/models/sam2/__init__.py`](../../../../OSS/transformers/tests/models/sam2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam2/test_image_processing_sam2.py`#L27](../../../../OSS/transformers/tests/models/sam2/test_image_processing_sam2.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam2ImageProcessingTester` (L27), `Sam2ImageProcessingTest` (L38). |
| [`tests/models/sam2/test_modeling_sam2.py`#L57](../../../../OSS/transformers/tests/models/sam2/test_modeling_sam2.py#L57) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam2VisionModelTester` (L57), `Sam2VisionModelTest` (L127), `Sam2PromptEncoderTester` (L272), `Sam2MaskDecoderTester` (L306), `Sam2ModelTester` (L352), `Sam2ModelTest` (L438), `prepare_image` (L717), `prepare_groceries_image` (L723), `prepare_dog_img` (L729), `prepare_video` (L735), `Sam2ModelIntegrationTest` (L742). |
| [`tests/models/sam2/test_processing_sam2.py`#L37](../../../../OSS/transformers/tests/models/sam2/test_processing_sam2.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam2ProcessorTest` (L37). |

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
