# Mobilenet V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mobilenet_v2.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/mobilenet_v2.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MobileNet V2` (L24), `Notes` (L85), `MobileNetV2Config` (L105), `MobileNetV2ImageProcessor` (L109), `MobileNetV2ImageProcessorPil` (L115), `MobileNetV2Model` (L121). |
| [`src/transformers/models/mobilenet_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mobilenet_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mobilenet_v2/configuration_mobilenet_v2.py`#L24](../../../../OSS/transformers/src/transformers/models/mobilenet_v2/configuration_mobilenet_v2.py#L24) | MobileNetV2 model configuration; key declarations: MobileNetV2Config **Declarations:** `MobileNetV2Config` (L24). |
| [`src/transformers/models/mobilenet_v2/convert_original_tf_checkpoint_to_pytorch.py`#L40](../../../../OSS/transformers/src/transformers/models/mobilenet_v2/convert_original_tf_checkpoint_to_pytorch.py#L40) | Convert MobileNetV2 checkpoints from the tensorflow/models library.; key declarations: _build_tf_to_pytorch_map, load_tf_weights_in_mobilenet_v2, get_mobilenet_v2_config, prepare_img, convert_movilevit_checkpoint **Declarations:** `_build_tf_to_pytorch_map` (L40), `load_tf_weights_in_mobilenet_v2` (L152), `get_mobilenet_v2_config` (L209), `prepare_img` (L246), `convert_movilevit_checkpoint` (L254). |
| [`src/transformers/models/mobilenet_v2/image_processing_mobilenet_v2.py`#L37](../../../../OSS/transformers/src/transformers/models/mobilenet_v2/image_processing_mobilenet_v2.py#L37) | Image processor class for MobileNetV2.; key declarations: MobileNetV2ImageProcessorKwargs, MobileNetV2ImageProcessor **Declarations:** `MobileNetV2ImageProcessorKwargs` (L37), `MobileNetV2ImageProcessor` (L49). |
| [`src/transformers/models/mobilenet_v2/image_processing_pil_mobilenet_v2.py`#L45](../../../../OSS/transformers/src/transformers/models/mobilenet_v2/image_processing_pil_mobilenet_v2.py#L45) | Image processor class for MobileNetV2.; key declarations: MobileNetV2ImageProcessorKwargs, MobileNetV2ImageProcessorPil **Declarations:** `MobileNetV2ImageProcessorKwargs` (L45), `MobileNetV2ImageProcessorPil` (L57). |
| [`src/transformers/models/mobilenet_v2/modeling_mobilenet_v2.py`#L34](../../../../OSS/transformers/src/transformers/models/mobilenet_v2/modeling_mobilenet_v2.py#L34) | PyTorch MobileNetV2 model.; key declarations: make_divisible, apply_depth_multiplier, apply_tf_padding, MobileNetV2ConvLayer, MobileNetV2InvertedResidual, MobileNetV2Stem, MobileNetV2PreTrainedModel, MobileNetV2Model **Declarations:** `make_divisible` (L34), `apply_depth_multiplier` (L47), `apply_tf_padding` (L51), `MobileNetV2ConvLayer` (L86), `MobileNetV2InvertedResidual` (L155), `MobileNetV2Stem` (L202), `MobileNetV2PreTrainedModel` (L250), `MobileNetV2Model` (L260), `MobileNetV2ForImageClassification` (L374), `MobileNetV2DeepLabV3Plus` (L428), `MobileNetV2ForSemanticSegmentation` (L508). |
| [`tests/models/mobilenet_v2/__init__.py`](../../../../OSS/transformers/tests/models/mobilenet_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mobilenet_v2/test_image_processing_mobilenet_v2.py`#L36](../../../../OSS/transformers/tests/models/mobilenet_v2/test_image_processing_mobilenet_v2.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MobileNetV2ImageProcessingTester` (L36), `MobileNetV2ImageProcessingTest` (L68). |
| [`tests/models/mobilenet_v2/test_modeling_mobilenet_v2.py`#L41](../../../../OSS/transformers/tests/models/mobilenet_v2/test_modeling_mobilenet_v2.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MobileNetV2ConfigTester` (L41), `MobileNetV2ModelTester` (L48), `MobileNetV2ModelTest` (L176), `prepare_img` (L267), `MobileNetV2ModelIntegrationTest` (L274). |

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
