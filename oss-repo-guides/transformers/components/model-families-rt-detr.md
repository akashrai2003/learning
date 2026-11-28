# Rt Detr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/rt_detr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/rt_detr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `RT-DETR` (L18), `Overview` (L21), `Usage tips` (L38), `Resources` (L75), `RTDetrConfig` (L84), `RTDetrResNetConfig` (L88). |
| [`src/transformers/models/rt_detr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/rt_detr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/rt_detr/configuration_rt_detr.py`#L25](../../../../OSS/transformers/src/transformers/models/rt_detr/configuration_rt_detr.py#L25) | RT-DETR model configuration; key declarations: RTDetrConfig **Declarations:** `RTDetrConfig` (L25). |
| [`src/transformers/models/rt_detr/configuration_rt_detr_resnet.py`#L25](../../../../OSS/transformers/src/transformers/models/rt_detr/configuration_rt_detr_resnet.py#L25) | RT-DETR ResNet model configuration; key declarations: RTDetrResNetConfig **Declarations:** `RTDetrResNetConfig` (L25). |
| [`src/transformers/models/rt_detr/convert_rt_detr_original_pytorch_checkpoint_to_hf.py`#L35](../../../../OSS/transformers/src/transformers/models/rt_detr/convert_rt_detr_original_pytorch_checkpoint_to_hf.py#L35) | Convert RT Detr checkpoints with Timm backbone; key declarations: get_rt_detr_config, create_rename_keys, rename_key, read_in_q_k_v, prepare_img, convert_rt_detr_checkpoint **Declarations:** `get_rt_detr_config` (L35), `create_rename_keys` (L87), `rename_key` (L492), `read_in_q_k_v` (L497), `prepare_img` (L536), `convert_rt_detr_checkpoint` (L544). |
| [`src/transformers/models/rt_detr/image_processing_pil_rt_detr.py`#L60](../../../../OSS/transformers/src/transformers/models/rt_detr/image_processing_pil_rt_detr.py#L60) | format (`str`, *optional*, defaults to `AnnotationFormat.COCO_DETECTION`):
    Data format of the annotations. One of "coco_detection" or "coco_panoptic".
do_convert_annotations (`bool`, *optional*, defaults to `True`):
; key declarations: RTDetrImageProcessorKwargs, prepare_coco_detection_annotation_pil, RTDetrImageProcessorPil **Declarations:** `RTDetrImageProcessorKwargs` (L60), `prepare_coco_detection_annotation_pil` (L74), `RTDetrImageProcessorPil` (L130). |
| [`src/transformers/models/rt_detr/image_processing_rt_detr.py`#L54](../../../../OSS/transformers/src/transformers/models/rt_detr/image_processing_rt_detr.py#L54) | format (`str`, *optional*, defaults to `AnnotationFormat.COCO_DETECTION`):
    Data format of the annotations. One of "coco_detection" or "coco_panoptic".
do_convert_annotations (`bool`, *optional*, defaults to `True`):
; key declarations: RTDetrImageProcessorKwargs, prepare_coco_detection_annotation, RTDetrImageProcessor **Declarations:** `RTDetrImageProcessorKwargs` (L54), `prepare_coco_detection_annotation` (L71), `RTDetrImageProcessor` (L131). |
| [`src/transformers/models/rt_detr/modeling_rt_detr.py`#L59](../../../../OSS/transformers/src/transformers/models/rt_detr/modeling_rt_detr.py#L59) | intermediate_hidden_states (`torch.Tensor` of shape `(batch_size, config.decoder_layers, num_queries, hidden_size)`):
    Stacked intermediate hidden states (output of each layer of the decoder).
intermediate_logits (`to; key declarations: RTDetrDecoderOutput, RTDetrModelOutput, RTDetrObjectDetectionOutput, RTDetrMLP, RTDetrFrozenBatchNorm2d, eager_attention_forward, RTDetrSelfAttention, replace_batch_norm **Declarations:** `RTDetrDecoderOutput` (L59), `RTDetrModelOutput` (L94), `RTDetrObjectDetectionOutput` (L152), `RTDetrMLP` (L224), `RTDetrFrozenBatchNorm2d` (L241), `eager_attention_forward` (L280), `RTDetrSelfAttention` (L308), `replace_batch_norm` (L374), `RTDetrConvEncoder` (L398), `RTDetrConvNormLayer` (L430), `RTDetrEncoderLayer` (L451), `RTDetrRepVggBlock` (L520) … 12 more top-level declarations. |
| [`src/transformers/models/rt_detr/modeling_rt_detr_resnet.py`#L38](../../../../OSS/transformers/src/transformers/models/rt_detr/modeling_rt_detr_resnet.py#L38) | Generated/copy-linked implementation from `transformers.models.resnet.modeling_resnet.ResNetConvLayer with ResNet->RTDetrResNet`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.resnet.modeling_resnet.ResNetConvLayer with ResNet->RTDetrResNet`. **Declarations:** `RTDetrResNetConvLayer` (L38), `RTDetrResNetEmbeddings` (L71), `RTDetrResNetShortCut` (L118), `RTDetrResNetBasicLayer` (L135), `RTDetrResNetBottleNeckLayer` (L179), `RTDetrResNetStage` (L234), `RTDetrResNetEncoder` (L272), `RTDetrResNetPreTrainedModel` (L315), `RTDetrResNetBackbone` (L348). |
| [`src/transformers/models/rt_detr/modular_rt_detr.py`#L69](../../../../OSS/transformers/src/transformers/models/rt_detr/modular_rt_detr.py#L69) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `prepare_coco_detection_annotation` (L69), `prepare_coco_detection_annotation_pil` (L128), `RTDetrImageProcessorKwargs` (L183), `RTDetrImageProcessor` (L197), `RTDetrImageProcessorPil` (L323), `RTDetrDecoderOutput` (L566), `RTDetrModelOutput` (L601), `RTDetrObjectDetectionOutput` (L659), `RTDetrMLP` (L731), `RTDetrFrozenBatchNorm2d` (L748), `RTDetrSelfAttention` (L752), `get_contrastive_denoising_training_group` (L756) … 12 more top-level declarations. |
| [`tests/models/rt_detr/__init__.py`](../../../../OSS/transformers/tests/models/rt_detr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/rt_detr/test_image_processing_rt_detr.py`#L39](../../../../OSS/transformers/tests/models/rt_detr/test_image_processing_rt_detr.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RTDetrImageProcessingTester` (L39), `RtDetrImageProcessingTest` (L67). |
| [`tests/models/rt_detr/test_modeling_rt_detr.py`#L62](../../../../OSS/transformers/tests/models/rt_detr/test_modeling_rt_detr.py#L62) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RTDetrModelTester` (L62), `RTDetrModelTest` (L224), `prepare_img` (L703), `RTDetrModelIntegrationTest` (L711). |
| [`tests/models/rt_detr/test_modeling_rt_detr_resnet.py`#L30](../../../../OSS/transformers/tests/models/rt_detr/test_modeling_rt_detr_resnet.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RTDetrResNetModelTester` (L30), `RTDetrResNetBackboneTest` (L91). |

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

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
