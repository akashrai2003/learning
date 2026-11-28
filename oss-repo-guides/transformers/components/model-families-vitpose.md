# Vitpose model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vitpose.md`#L15](../../../../OSS/transformers/docs/source/en/model_doc/vitpose.md#L15) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ViTPose` (L15), `Detect humans in the image` (L40), `Human label refers 0 index in COCO dataset` (L54), `Convert boxes from VOC (x1, y1, x2, y2) to COCO (x1, y1, w, h) format` (L58), `Detect keypoints for each person found` (L62), `pip install torchao` (L109). |
| [`src/transformers/models/vitpose/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vitpose/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vitpose/configuration_vitpose.py`#L25](../../../../OSS/transformers/src/transformers/models/vitpose/configuration_vitpose.py#L25) | VitPose model configuration; key declarations: VitPoseConfig **Declarations:** `VitPoseConfig` (L25). |
| [`src/transformers/models/vitpose/convert_vitpose_to_hf.py`#L62](../../../../OSS/transformers/src/transformers/models/vitpose/convert_vitpose_to_hf.py#L62) | Convert VitPose checkpoints from the original repository.

URL: https://github.com/vitae-transformer/vitpose

Notebook to get the original logits: https://colab.research.google.com/drive/1QDX_2POTpl6JaZAV2WIFjuiqDsDwiqMZ; key declarations: get_config, convert_old_keys_to_new_keys, prepare_img, write_model, main **Declarations:** `get_config` (L62), `convert_old_keys_to_new_keys` (L163), `prepare_img` (L182), `write_model` (L190), `main` (L399). |
| [`src/transformers/models/vitpose/image_processing_pil_vitpose.py`#L49](../../../../OSS/transformers/src/transformers/models/vitpose/image_processing_pil_vitpose.py#L49) | Image processor class for VitPose.; key declarations: VitPoseImageProcessorKwargs, box_to_center_and_scale, coco_to_pascal_voc, get_keypoint_predictions, get_warp_matrix, post_dark_unbiased_data_processing, scipy_warp_affine, transform_preds **Declarations:** `VitPoseImageProcessorKwargs` (L49), `box_to_center_and_scale` (L63), `coco_to_pascal_voc` (L108), `get_keypoint_predictions` (L129), `get_warp_matrix` (L163), `post_dark_unbiased_data_processing` (L201), `scipy_warp_affine` (L262), `transform_preds` (L289), `VitPoseImageProcessorPil` (L338). |
| [`src/transformers/models/vitpose/image_processing_vitpose.py`#L54](../../../../OSS/transformers/src/transformers/models/vitpose/image_processing_vitpose.py#L54) | Image processor class for VitPose.; key declarations: VitPoseImageProcessorKwargs, box_to_center_and_scale, get_warp_matrix, scipy_warp_affine, get_keypoint_predictions, post_dark_unbiased_data_processing, transform_preds, coco_to_pascal_voc **Declarations:** `VitPoseImageProcessorKwargs` (L54), `box_to_center_and_scale` (L67), `get_warp_matrix` (L111), `scipy_warp_affine` (L148), `get_keypoint_predictions` (L174), `post_dark_unbiased_data_processing` (L207), `transform_preds` (L267), `coco_to_pascal_voc` (L315), `VitPoseImageProcessor` (L336). |
| [`src/transformers/models/vitpose/modeling_vitpose.py`#L42](../../../../OSS/transformers/src/transformers/models/vitpose/modeling_vitpose.py#L42) | PyTorch VitPose model.; key declarations: VitPoseEstimatorOutput, VitPosePreTrainedModel, flip_back, VitPoseSimpleDecoder, VitPoseClassicDecoder, VitPoseForPoseEstimation **Declarations:** `VitPoseEstimatorOutput` (L42), `VitPosePreTrainedModel` (L61), `flip_back` (L77), `VitPoseSimpleDecoder` (L119), `VitPoseClassicDecoder` (L146), `VitPoseForPoseEstimation` (L189). |
| [`tests/models/vitpose/__init__.py`](../../../../OSS/transformers/tests/models/vitpose/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vitpose/test_image_processing_vitpose.py`#L37](../../../../OSS/transformers/tests/models/vitpose/test_image_processing_vitpose.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VitPoseImageProcessingTester` (L37), `VitPoseImageProcessingTest` (L52). |
| [`tests/models/vitpose/test_modeling_vitpose.py`#L42](../../../../OSS/transformers/tests/models/vitpose/test_modeling_vitpose.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VitPoseModelTester` (L42), `VitPoseModelTest` (L153), `prepare_img` (L238), `VitPoseModelIntegrationTest` (L246). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
