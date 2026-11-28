# Eomt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/eomt.md`#L13](../../../../OSS/transformers/docs/source/en/model_doc/eomt.md#L13) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `EoMT` (L13), `Overview` (L16), `Architecture Info` (L28), `Usage Examples` (L41), `Semantic Segmentation` (L45), `Prepare the original image size in the format (height, width)` (L77). |
| [`src/transformers/models/eomt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/eomt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/eomt/configuration_eomt.py`#L28](../../../../OSS/transformers/src/transformers/models/eomt/configuration_eomt.py#L28) | layerscale_value (`float`, *optional*, defaults to 1.0):
    Initial value for the LayerScale parameter.
num_upscale_blocks (`int`, *optional*, defaults to 2):
    Number of upsampling blocks used in the decoder or segme; key declarations: EomtConfig **Declarations:** `EomtConfig` (L28). |
| [`src/transformers/models/eomt/convert_eomt_to_hf.py`#L69](../../../../OSS/transformers/src/transformers/models/eomt/convert_eomt_to_hf.py#L69) | Splits a qkv tensor into separate q, k, v tensors and updates the key accordingly.; key declarations: convert_old_keys_to_new_keys, split_qkv_tensor, convert_state_dict_to_hf, ensure_model_downloaded, load_model_state_dict, convert_model, main **Declarations:** `convert_old_keys_to_new_keys` (L69), `split_qkv_tensor` (L81), `convert_state_dict_to_hf` (L91), `ensure_model_downloaded` (L117), `load_model_state_dict` (L155), `convert_model` (L188), `main` (L285). |
| [`src/transformers/models/eomt/image_processing_eomt.py`#L42](../../../../OSS/transformers/src/transformers/models/eomt/image_processing_eomt.py#L42) | Image processor class for EoMT.; key declarations: EomtImageProcessorKwargs, convert_segmentation_map_to_binary_masks_fast, get_target_size, reorder_patches_and_offsets, remove_low_and_no_objects, check_segment_validity, compute_segments, EomtImageProcessor **Declarations:** `EomtImageProcessorKwargs` (L42), `convert_segmentation_map_to_binary_masks_fast` (L58), `get_target_size` (L89), `reorder_patches_and_offsets` (L97), `remove_low_and_no_objects` (L109), `check_segment_validity` (L137), `compute_segments` (L159), `EomtImageProcessor` (L214). |
| [`src/transformers/models/eomt/image_processing_pil_eomt.py`#L44](../../../../OSS/transformers/src/transformers/models/eomt/image_processing_pil_eomt.py#L44) | Image processor class for EoMT.; key declarations: convert_segmentation_map_to_binary_masks, check_segment_validity, EomtImageProcessorKwargs, compute_segments, get_target_size, remove_low_and_no_objects, EomtImageProcessorPil **Declarations:** `convert_segmentation_map_to_binary_masks` (L44), `check_segment_validity` (L82), `EomtImageProcessorKwargs` (L105), `compute_segments` (L121), `get_target_size` (L176), `remove_low_and_no_objects` (L185), `EomtImageProcessorPil` (L215). |
| [`src/transformers/models/eomt/modeling_eomt.py`#L61](../../../../OSS/transformers/src/transformers/models/eomt/modeling_eomt.py#L61) | loss (`torch.Tensor`, *optional*):
    The computed loss, returned when labels are present.
class_queries_logits (`torch.Tensor`):
    A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the propos; key declarations: EomtForUniversalSegmentationOutput, sample_point, pair_wise_dice_loss, pair_wise_sigmoid_cross_entropy_loss, EomtHungarianMatcher, dice_loss, sigmoid_cross_entropy_loss, EomtLoss **Declarations:** `EomtForUniversalSegmentationOutput` (L61), `sample_point` (L93), `pair_wise_dice_loss` (L125), `pair_wise_sigmoid_cross_entropy_loss` (L147), `EomtHungarianMatcher` (L175), `dice_loss` (L287), `sigmoid_cross_entropy_loss` (L317), `EomtLoss` (L337), `EomtPatchEmbeddings` (L649), `EomtEmbeddings` (L680), `eager_attention_forward` (L714), `EomtAttention` (L737) … 11 more top-level declarations. |
| [`src/transformers/models/eomt/modular_eomt.py`#L54](../../../../OSS/transformers/src/transformers/models/eomt/modular_eomt.py#L54) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `EomtConfig` (L54), `EomtForUniversalSegmentationOutput` (L147), `EomtLoss` (L178), `EomtPatchEmbeddings` (L182), `EomtEmbeddings` (L186), `EomtAttention` (L221), `EomtLayerScale` (L225), `EomtLayer` (L229), `EomtLayerNorm2d` (L233), `EomtScaleLayer` (L244), `EomtScaleBlock` (L269), `EomtMaskHead` (L281) … 2 more top-level declarations. |
| [`tests/models/eomt/__init__.py`](../../../../OSS/transformers/tests/models/eomt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/eomt/test_image_processing_eomt.py`#L41](../../../../OSS/transformers/tests/models/eomt/test_image_processing_eomt.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EomtImageProcessingTester` (L41), `EomtImageProcessingTest` (L81). |
| [`tests/models/eomt/test_modeling_eomt.py`#L32](../../../../OSS/transformers/tests/models/eomt/test_modeling_eomt.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EomtForUniversalSegmentationTester` (L32), `EomtForUniversalSegmentationTest` (L99), `EomtForUniversalSegmentationIntegrationTest` (L164). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
