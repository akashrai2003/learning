# Sam3 Video model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam3_video.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sam3_video.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SAM3 Video` (L18), `Overview` (L27), `Usage example` (L41), `Video Segmentation and Tracking` (L43), `Pre-loaded Video Inference` (L45), `Load video frames` (L56). |
| [`src/transformers/models/sam3_video/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam3_video/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam3_video/configuration_sam3_video.py`#L28](../../../../OSS/transformers/src/transformers/models/sam3_video/configuration_sam3_video.py#L28) | SAM3 Video model configuration; key declarations: Sam3VideoConfig **Declarations:** `Sam3VideoConfig` (L28). |
| [`src/transformers/models/sam3_video/convert_sam3_video_to_hf.py`#L231](../../../../OSS/transformers/src/transformers/models/sam3_video/convert_sam3_video_to_hf.py#L231) | Convert SAM3 checkpoints from the original implementation to HuggingFace format.; key declarations: adapt_internal_ckpt, replace_keys, convert_old_keys_to_new_keys, split_qkv, load_original_state_dict, get_sam3_video_config, convert_sam3_checkpoint, main **Declarations:** `adapt_internal_ckpt` (L231), `replace_keys` (L359), `convert_old_keys_to_new_keys` (L441), `split_qkv` (L470), `load_original_state_dict` (L521), `get_sam3_video_config` (L539), `convert_sam3_checkpoint` (L568), `main` (L744). |
| [`src/transformers/models/sam3_video/modeling_sam3_video.py`#L43](../../../../OSS/transformers/src/transformers/models/sam3_video/modeling_sam3_video.py#L43) | Load cv_utils_kernel once on first use.; key declarations: _load_cv_utils_kernel_once, Sam3VideoInferenceCache, Sam3VideoInferenceSession, Sam3VideoSegmentationOutput, Sam3VideoPreTrainedModel, Sam3VideoModel, fast_diag_box_iou, mask_iou **Declarations:** `_load_cv_utils_kernel_once` (L43), `Sam3VideoInferenceCache` (L67), `Sam3VideoInferenceSession` (L119), `Sam3VideoSegmentationOutput` (L462), `Sam3VideoPreTrainedModel` (L490), `Sam3VideoModel` (L507), `fast_diag_box_iou` (L1845), `mask_iou` (L1862), `nms_masks` (L1885), `fill_holes_in_mask_scores` (L1927), `_get_connected_components_with_padding` (L1966). |
| [`src/transformers/models/sam3_video/processing_sam3_video.py`#L39](../../../../OSS/transformers/src/transformers/models/sam3_video/processing_sam3_video.py#L39) | Python implementation/support module; key declarations: Sam3VideoProcessor **Declarations:** `Sam3VideoProcessor` (L39). |
| [`tests/models/sam3_video/__init__.py`#L1](../../../../OSS/transformers/tests/models/sam3_video/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam3_video/test_modeling_sam3_video.py`#L36](../../../../OSS/transformers/tests/models/sam3_video/test_modeling_sam3_video.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_video` (L36), `Sam3VideoModelIntegrationTest` (L43). |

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
