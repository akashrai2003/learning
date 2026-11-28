# Yolos model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/yolos.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/yolos.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `YOLOS` (L24), `Notes` (L97), `Resources` (L101), `YolosConfig` (L105), `YolosImageProcessor` (L109), `YolosImageProcessorPil` (L114). |
| [`src/transformers/models/yolos/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/yolos/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/yolos/configuration_yolos.py`#L24](../../../../OSS/transformers/src/transformers/models/yolos/configuration_yolos.py#L24) | YOLOS model configuration; key declarations: YolosConfig **Declarations:** `YolosConfig` (L24). |
| [`src/transformers/models/yolos/convert_yolos_to_pytorch.py`#L34](../../../../OSS/transformers/src/transformers/models/yolos/convert_yolos_to_pytorch.py#L34) | Convert YOLOS checkpoints from the original repository. URL: https://github.com/hustvl/YOLOS; key declarations: get_yolos_config, read_in_q_k_v, rename_key, convert_state_dict, prepare_img, convert_yolos_checkpoint **Declarations:** `get_yolos_config` (L34), `read_in_q_k_v` (L70), `rename_key` (L88), `convert_state_dict` (L125), `prepare_img` (L150), `convert_yolos_checkpoint` (L158). |
| [`src/transformers/models/yolos/image_processing_pil_yolos.py`#L50](../../../../OSS/transformers/src/transformers/models/yolos/image_processing_pil_yolos.py#L50) | format (`str`, *optional*, defaults to `AnnotationFormat.COCO_DETECTION`):
    Data format of the annotations. One of "coco_detection" or "coco_panoptic".
do_convert_annotations (`bool`, *optional*, defaults to `True`):
; key declarations: YolosImageProcessorKwargs, convert_coco_poly_to_mask, prepare_coco_detection_annotation, masks_to_boxes, rgb_to_id, prepare_coco_panoptic_annotation, get_size_with_aspect_ratio_yolos, YolosImageProcessorPil **Declarations:** `YolosImageProcessorKwargs` (L50), `convert_coco_poly_to_mask` (L65), `prepare_coco_detection_annotation` (L100), `masks_to_boxes` (L160), `rgb_to_id` (L197), `prepare_coco_panoptic_annotation` (L208), `get_size_with_aspect_ratio_yolos` (L249), `YolosImageProcessorPil` (L291). |
| [`src/transformers/models/yolos/image_processing_yolos.py`#L42](../../../../OSS/transformers/src/transformers/models/yolos/image_processing_yolos.py#L42) | format (`str`, *optional*, defaults to `AnnotationFormat.COCO_DETECTION`):
    Data format of the annotations. One of "coco_detection" or "coco_panoptic".
do_convert_annotations (`bool`, *optional*, defaults to `True`):
; key declarations: YolosImageProcessorKwargs, convert_coco_poly_to_mask, prepare_coco_detection_annotation, masks_to_boxes, rgb_to_id, prepare_coco_panoptic_annotation, get_size_with_aspect_ratio_yolos, YolosImageProcessor **Declarations:** `YolosImageProcessorKwargs` (L42), `convert_coco_poly_to_mask` (L60), `prepare_coco_detection_annotation` (L95), `masks_to_boxes` (L159), `rgb_to_id` (L196), `prepare_coco_panoptic_annotation` (L207), `get_size_with_aspect_ratio_yolos` (L256), `YolosImageProcessor` (L298). |
| [`src/transformers/models/yolos/modeling_yolos.py`#L43](../../../../OSS/transformers/src/transformers/models/yolos/modeling_yolos.py#L43) | PyTorch YOLOS model.; key declarations: YolosObjectDetectionOutput, YolosEmbeddings, InterpolateInitialPositionEmbeddings, InterpolateMidPositionEmbeddings, YolosPatchEmbeddings, eager_attention_forward, YolosSelfAttention, YolosSelfOutput **Declarations:** `YolosObjectDetectionOutput` (L43), `YolosEmbeddings` (L76), `InterpolateInitialPositionEmbeddings` (L118), `InterpolateMidPositionEmbeddings` (L147), `YolosPatchEmbeddings` (L187), `eager_attention_forward` (L221), `YolosSelfAttention` (L250), `YolosSelfOutput` (L306), `YolosAttention` (L324), `YolosIntermediate` (L341), `YolosOutput` (L357), `YolosLayer` (L371) … 6 more top-level declarations. |
| [`src/transformers/models/yolos/modular_yolos.py`#L19](../../../../OSS/transformers/src/transformers/models/yolos/modular_yolos.py#L19) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `get_size_with_aspect_ratio_yolos` (L19), `YolosImageProcessor` (L60), `YolosImageProcessorPil` (L169). |
| [`tests/models/yolos/__init__.py`](../../../../OSS/transformers/tests/models/yolos/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/yolos/test_image_processing_yolos.py`#L40](../../../../OSS/transformers/tests/models/yolos/test_image_processing_yolos.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `YolosImageProcessingTester` (L40), `YolosImageProcessingTest` (L97). |
| [`tests/models/yolos/test_modeling_yolos.py`#L42](../../../../OSS/transformers/tests/models/yolos/test_modeling_yolos.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `YolosModelTester` (L42), `YolosModelTest` (L155), `prepare_img` (L320), `YolosModelIntegrationTest` (L327). |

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
