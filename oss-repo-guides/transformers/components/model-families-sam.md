# Sam model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sam.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SAM` (L18), `Overview` (L21), `Resources` (L100), `SlimSAM` (L109), `Grounded SAM` (L115), `SamConfig` (L124). |
| [`src/transformers/models/sam/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam/configuration_sam.py`#L24](../../../../OSS/transformers/src/transformers/models/sam/configuration_sam.py#L24) | SAM model configuration; key declarations: SamPromptEncoderConfig, SamMaskDecoderConfig, SamVisionConfig, SamConfig **Declarations:** `SamPromptEncoderConfig` (L24), `SamMaskDecoderConfig` (L50), `SamVisionConfig` (L81), `SamConfig` (L146). |
| [`src/transformers/models/sam/convert_sam_to_hf.py`#L41](../../../../OSS/transformers/src/transformers/models/sam/convert_sam_to_hf.py#L41) | Convert SAM checkpoints from the original repository.

URL: https://github.com/facebookresearch/segment-anything.

Also supports converting the SlimSAM checkpoints from https://github.com/czg1225/SlimSAM/tree/master.; key declarations: get_config, replace_keys, convert_sam_checkpoint **Declarations:** `get_config` (L41), `replace_keys` (L107), `convert_sam_checkpoint` (L137). |
| [`src/transformers/models/sam/image_processing_pil_sam.py`#L50](../../../../OSS/transformers/src/transformers/models/sam/image_processing_pil_sam.py#L50) | Image processor class for SAM.; key declarations: get_resize_output_image_size, SamImageProcessorKwargs, SamImageProcessorPil, _compute_stability_score, _batched_mask_to_box, _is_box_near_crop_edge, _pad_masks, _generate_crop_boxes **Declarations:** `get_resize_output_image_size` (L50), `SamImageProcessorKwargs` (L68), `SamImageProcessorPil` (L82), `_compute_stability_score` (L476), `_batched_mask_to_box` (L487), `_is_box_near_crop_edge` (L536), `_pad_masks` (L554), `_generate_crop_boxes` (L566), `_generate_per_layer_crops` (L618), `_build_point_grid` (L652), `_generate_crop_images` (L662), `_normalize_coordinates` (L685) … 3 more top-level declarations. |
| [`src/transformers/models/sam/image_processing_sam.py`#L47](../../../../OSS/transformers/src/transformers/models/sam/image_processing_sam.py#L47) | Image processor class for SAM.; key declarations: SamImageProcessorKwargs, SamImageProcessor, _compute_stability_score, _batched_mask_to_box, _is_box_near_crop_edge, _pad_masks, _generate_crop_boxes, _generate_per_layer_crops **Declarations:** `SamImageProcessorKwargs` (L47), `SamImageProcessor` (L61), `_compute_stability_score` (L453), `_batched_mask_to_box` (L464), `_is_box_near_crop_edge` (L513), `_pad_masks` (L531), `_generate_crop_boxes` (L543), `_generate_per_layer_crops` (L595), `_build_point_grid` (L629), `_generate_crop_images` (L639), `_normalize_coordinates` (L662), `_rle_to_mask` (L690) … 2 more top-level declarations. |
| [`src/transformers/models/sam/modeling_sam.py`#L47](../../../../OSS/transformers/src/transformers/models/sam/modeling_sam.py#L47) | PyTorch SAM model.; key declarations: SamVisionEncoderOutput, SamImageSegmentationOutput, SamPatchEmbeddings, SamMLPBlock, SamLayerNorm, eager_attention_forward, SamAttention, SamTwoWayAttentionBlock **Declarations:** `SamVisionEncoderOutput` (L47), `SamImageSegmentationOutput` (L65), `SamPatchEmbeddings` (L97), `SamMLPBlock` (L132), `SamLayerNorm` (L147), `eager_attention_forward` (L173), `SamAttention` (L195), `SamTwoWayAttentionBlock` (L273), `SamTwoWayTransformer` (L351), `SamFeedForward` (L408), `SamMaskDecoder` (L432), `SamPositionalEmbedding` (L546) … 10 more top-level declarations. |
| [`src/transformers/models/sam/processing_sam.py`#L38](../../../../OSS/transformers/src/transformers/models/sam/processing_sam.py#L38) | Processor class for SAM.; key declarations: DeprecatedSamImagesKwargs, SamProcessorKwargs, SamProcessor **Declarations:** `DeprecatedSamImagesKwargs` (L38), `SamProcessorKwargs` (L80), `SamProcessor` (L93). |
| [`tests/models/sam/__init__.py`](../../../../OSS/transformers/tests/models/sam/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam/test_image_processing_sam.py`#L28](../../../../OSS/transformers/tests/models/sam/test_image_processing_sam.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SamImageProcessingTester` (L28), `SamImageProcessingTest` (L44). |
| [`tests/models/sam/test_modeling_sam.py`#L38](../../../../OSS/transformers/tests/models/sam/test_modeling_sam.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SamVisionModelTester` (L38), `SamVisionModelTest` (L152), `SamPromptEncoderTester` (L235), `SamMaskDecoderTester` (L269), `SamModelTester` (L318), `SamModelTest` (L479), `prepare_image` (L671), `prepare_dog_img` (L677), `SamModelIntegrationTest` (L684). |
| [`tests/models/sam/test_processing_sam.py`#L37](../../../../OSS/transformers/tests/models/sam/test_processing_sam.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SamProcessorTest` (L37). |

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
