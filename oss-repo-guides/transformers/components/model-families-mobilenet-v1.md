# Mobilenet V1 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mobilenet_v1.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/mobilenet_v1.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MobileNet V1` (L24), `Notes` (L88), `MobileNetV1Config` (L107), `MobileNetV1ImageProcessor` (L111), `MobileNetV1ImageProcessorPil` (L116), `MobileNetV1Model` (L121). |
| [`src/transformers/models/mobilenet_v1/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mobilenet_v1/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mobilenet_v1/configuration_mobilenet_v1.py`#L24](../../../../OSS/transformers/src/transformers/models/mobilenet_v1/configuration_mobilenet_v1.py#L24) | MobileNetV1 model configuration; key declarations: MobileNetV1Config **Declarations:** `MobileNetV1Config` (L24). |
| [`src/transformers/models/mobilenet_v1/convert_original_tf_checkpoint_to_pytorch.py`#L39](../../../../OSS/transformers/src/transformers/models/mobilenet_v1/convert_original_tf_checkpoint_to_pytorch.py#L39) | Convert MobileNetV1 checkpoints from the tensorflow/models library.; key declarations: _build_tf_to_pytorch_map, load_tf_weights_in_mobilenet_v1, get_mobilenet_v1_config, prepare_img, convert_movilevit_checkpoint **Declarations:** `_build_tf_to_pytorch_map` (L39), `load_tf_weights_in_mobilenet_v1` (L86), `get_mobilenet_v1_config` (L142), `prepare_img` (L168), `convert_movilevit_checkpoint` (L176). |
| [`src/transformers/models/mobilenet_v1/image_processing_mobilenet_v1.py`#L26](../../../../OSS/transformers/src/transformers/models/mobilenet_v1/image_processing_mobilenet_v1.py#L26) | Image processor class for MobileNetV1.; key declarations: MobileNetV1ImageProcessor **Declarations:** `MobileNetV1ImageProcessor` (L26). |
| [`src/transformers/models/mobilenet_v1/image_processing_pil_mobilenet_v1.py`#L26](../../../../OSS/transformers/src/transformers/models/mobilenet_v1/image_processing_pil_mobilenet_v1.py#L26) | Image processor class for MobileNetV1.; key declarations: MobileNetV1ImageProcessorPil **Declarations:** `MobileNetV1ImageProcessorPil` (L26). |
| [`src/transformers/models/mobilenet_v1/modeling_mobilenet_v1.py`#L29](../../../../OSS/transformers/src/transformers/models/mobilenet_v1/modeling_mobilenet_v1.py#L29) | PyTorch MobileNetV1 model.; key declarations: apply_tf_padding, MobileNetV1ConvLayer, MobileNetV1PreTrainedModel, MobileNetV1Model, MobileNetV1ForImageClassification **Declarations:** `apply_tf_padding` (L29), `MobileNetV1ConvLayer` (L57), `MobileNetV1PreTrainedModel` (L124), `MobileNetV1Model` (L134), `MobileNetV1ForImageClassification` (L238). |
| [`tests/models/mobilenet_v1/__init__.py`](../../../../OSS/transformers/tests/models/mobilenet_v1/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mobilenet_v1/test_image_processing_mobilenet_v1.py`#L23](../../../../OSS/transformers/tests/models/mobilenet_v1/test_image_processing_mobilenet_v1.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MobileNetV1ImageProcessingTester` (L23), `MobileNetV1ImageProcessingTest` (L34). |
| [`tests/models/mobilenet_v1/test_modeling_mobilenet_v1.py`#L41](../../../../OSS/transformers/tests/models/mobilenet_v1/test_modeling_mobilenet_v1.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MobileNetV1ConfigTester` (L41), `MobileNetV1ModelTester` (L48), `MobileNetV1ModelTest` (L135), `prepare_img` (L214), `MobileNetV1ModelIntegrationTest` (L221). |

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
