# Owlv2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/owlv2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/owlv2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `OWLv2` (L18), `Overview` (L21), `Usage example` (L37), `Target image sizes (height, width) to rescale box predictions [batch_size, 2]` (L59), `Convert outputs (bounding boxes and class logits) to Pascal VOC format (xmin, ymin, xmax, ymax)` (L61), `Retrieve predictions for the first image for the corresponding text queries` (L65). |
| [`src/transformers/models/owlv2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/owlv2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/owlv2/configuration_owlv2.py`#L28](../../../../OSS/transformers/src/transformers/models/owlv2/configuration_owlv2.py#L28) | Generated/copy-linked implementation from `transformers.models.owlvit.configuration_owlvit.OwlViTTextConfig with OwlViT->Owlv2, owlvit-base-patch32->owlv2-base-patch16, owlvit->owlv2, OWL-ViT->OWLv2`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.owlvit.configuration_owlvit.OwlViTTextConfig with OwlViT->Owlv2, owlvit-base-patch32->owlv2-base-patch16, owlvit->owlv2, OWL-ViT->OWLv2`. **Declarations:** `Owlv2TextConfig` (L28), `Owlv2VisionConfig` (L67), `Owlv2Config` (L104). |
| [`src/transformers/models/owlv2/convert_owlv2_to_hf.py`#L46](../../../../OSS/transformers/src/transformers/models/owlv2/convert_owlv2_to_hf.py#L46) | Convert OWLv2 checkpoints from the original repository.

URL: https://github.com/google-research/scenic/tree/main/scenic/projects/owl_vit; key declarations: get_owlv2_config, flatten_nested_dict, create_rename_keys, rename_and_reshape_key, convert_owlv2_checkpoint **Declarations:** `get_owlv2_config` (L46), `flatten_nested_dict` (L96), `create_rename_keys` (L110), `rename_and_reshape_key` (L215), `convert_owlv2_checkpoint` (L236). |
| [`src/transformers/models/owlv2/image_processing_owlv2.py`#L39](../../../../OSS/transformers/src/transformers/models/owlv2/image_processing_owlv2.py#L39) | Computes the area of a set of bounding boxes, which are specified by its (x1, y1, x2, y2) coordinates.

Args:
    boxes (`torch.Tensor` of shape `(number_of_boxes, 4)`):
        Boxes for which the area will be computed.; key declarations: _upcast, box_area, box_iou, _scale_boxes, Owlv2ImageProcessor **Declarations:** `_upcast` (L39), `box_area` (L47), `box_iou` (L62), `_scale_boxes` (L78), `Owlv2ImageProcessor` (L110). |
| [`src/transformers/models/owlv2/image_processing_pil_owlv2.py`#L45](../../../../OSS/transformers/src/transformers/models/owlv2/image_processing_pil_owlv2.py#L45) | Computes the area of a set of bounding boxes, which are specified by its (x1, y1, x2, y2) coordinates.

Args:
    boxes (`torch.Tensor` of shape `(number_of_boxes, 4)`):
        Boxes for which the area will be computed.; key declarations: _upcast, box_area, box_iou, _preprocess_resize_output_shape, _clip_warp_output, _scale_boxes, Owlv2ImageProcessorPil **Declarations:** `_upcast` (L45), `box_area` (L55), `box_iou` (L71), `_preprocess_resize_output_shape` (L89), `_clip_warp_output` (L128), `_scale_boxes` (L158), `Owlv2ImageProcessorPil` (L190). |
| [`src/transformers/models/owlv2/modeling_owlv2.py`#L49](../../../../OSS/transformers/src/transformers/models/owlv2/modeling_owlv2.py#L49) | Generated/copy-linked implementation from `transformers.models.clip.modeling_clip.contrastive_loss with clip->owlv2`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.clip.modeling_clip.contrastive_loss with clip->owlv2`. **Declarations:** `contrastive_loss` (L49), `image_text_contrastive_loss` (L54), `Owlv2Output` (L62), `Owlv2ObjectDetectionOutput` (L104), `Owlv2ImageGuidedObjectDetectionOutput` (L161), `Owlv2VisionEmbeddings` (L207), `Owlv2TextEmbeddings` (L285), `eager_attention_forward` (L315), `Owlv2Attention` (L344), `Owlv2MLP` (L402), `Owlv2EncoderLayer` (L418), `Owlv2PreTrainedModel` (L453) … 9 more top-level declarations. |
| [`src/transformers/models/owlv2/modular_owlv2.py`#L50](../../../../OSS/transformers/src/transformers/models/owlv2/modular_owlv2.py#L50) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `_preprocess_resize_output_shape` (L50), `_clip_warp_output` (L89), `_scale_boxes` (L119), `Owlv2ImageProcessor` (L151), `Owlv2ImageProcessorPil` (L314). |
| [`src/transformers/models/owlv2/processing_owlv2.py`#L42](../../../../OSS/transformers/src/transformers/models/owlv2/processing_owlv2.py#L42) | Image/Text processor class for OWLv2; key declarations: DeprecatedOwlv2ImagesKwargs, DeprecatedOwlv2ProcessorKwargs, Owlv2Processor **Declarations:** `DeprecatedOwlv2ImagesKwargs` (L42), `DeprecatedOwlv2ProcessorKwargs` (L54), `Owlv2Processor` (L59). |
| [`tests/models/owlv2/__init__.py`](../../../../OSS/transformers/tests/models/owlv2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/owlv2/test_image_processing_owlv2.py`#L33](../../../../OSS/transformers/tests/models/owlv2/test_image_processing_owlv2.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Owlv2ImageProcessingTester` (L33), `Owlv2ImageProcessingTest` (L43). |
| [`tests/models/owlv2/test_modeling_owlv2.py`#L60](../../../../OSS/transformers/tests/models/owlv2/test_modeling_owlv2.py#L60) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.owlvit.test_modeling_owlvit.OwlViTVisionModelTester with OwlViT->Owlv2`. **Declarations:** `Owlv2VisionModelTester` (L60), `Owlv2VisionModelTest` (L134), `Owlv2TextModelTester` (L208), `Owlv2TextModelTest` (L291), `Owlv2ModelTester` (L334), `Owlv2ModelTest` (L412), `Owlv2ForObjectDetectionTester` (L512), `Owlv2ForObjectDetectionTest` (L590), `prepare_img` (L655), `Owlv2ModelIntegrationTest` (L663). |
| [`tests/models/owlv2/test_processing_owlv2.py`#L10](../../../../OSS/transformers/tests/models/owlv2/test_processing_owlv2.py#L10) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Owlv2ProcessorTest` (L10). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
