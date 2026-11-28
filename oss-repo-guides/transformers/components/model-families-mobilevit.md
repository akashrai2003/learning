# Mobilevit model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mobilevit.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/mobilevit.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with  the License. You may obtain a copy of the License at **Headings:** `MobileViT` (L14), `Notes` (L85), `MobileViTConfig` (L94), `MobileViTImageProcessor` (L98), `MobileViTImageProcessorPil` (L104), `MobileViTModel` (L110). |
| [`src/transformers/models/mobilevit/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mobilevit/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mobilevit/configuration_mobilevit.py`#L24](../../../../OSS/transformers/src/transformers/models/mobilevit/configuration_mobilevit.py#L24) | MobileViT model configuration; key declarations: MobileViTConfig **Declarations:** `MobileViTConfig` (L24). |
| [`src/transformers/models/mobilevit/convert_mlcvnets_to_pytorch.py`#L39](../../../../OSS/transformers/src/transformers/models/mobilevit/convert_mlcvnets_to_pytorch.py#L39) | Convert MobileViT checkpoints from the ml-cvnets library.; key declarations: get_mobilevit_config, rename_key, convert_state_dict, prepare_img, convert_movilevit_checkpoint **Declarations:** `get_mobilevit_config` (L39), `rename_key` (L73), `convert_state_dict` (L152), `prepare_img` (L188), `convert_movilevit_checkpoint` (L196). |
| [`src/transformers/models/mobilevit/image_processing_mobilevit.py`#L44](../../../../OSS/transformers/src/transformers/models/mobilevit/image_processing_mobilevit.py#L44) | Image processor class for MobileViT.; key declarations: MobileVitImageProcessorKwargs, MobileViTImageProcessor **Declarations:** `MobileVitImageProcessorKwargs` (L44), `MobileViTImageProcessor` (L59). |
| [`src/transformers/models/mobilevit/image_processing_pil_mobilevit.py`#L49](../../../../OSS/transformers/src/transformers/models/mobilevit/image_processing_pil_mobilevit.py#L49) | Image processor class for MobileViT.; key declarations: MobileVitImageProcessorKwargs, MobileViTImageProcessorPil **Declarations:** `MobileVitImageProcessorKwargs` (L49), `MobileViTImageProcessorPil` (L64). |
| [`src/transformers/models/mobilevit/modeling_mobilevit.py`#L41](../../../../OSS/transformers/src/transformers/models/mobilevit/modeling_mobilevit.py#L41) | PyTorch MobileViT model.; key declarations: make_divisible, MobileViTConvLayer, MobileViTInvertedResidual, MobileViTMobileNetLayer, MobileViTSelfAttention, MobileViTSelfOutput, MobileViTAttention, MobileViTIntermediate **Declarations:** `make_divisible` (L41), `MobileViTConvLayer` (L54), `MobileViTInvertedResidual` (L118), `MobileViTMobileNetLayer` (L166), `MobileViTSelfAttention` (L189), `MobileViTSelfOutput` (L235), `MobileViTAttention` (L247), `MobileViTIntermediate` (L259), `MobileViTOutput` (L274), `MobileViTTransformerLayer` (L287), `MobileViTTransformer` (L306), `MobileViTLayer` (L325) … 8 more top-level declarations. |
| [`tests/models/mobilevit/__init__.py`](../../../../OSS/transformers/tests/models/mobilevit/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mobilevit/test_image_processing_mobilevit.py`#L36](../../../../OSS/transformers/tests/models/mobilevit/test_image_processing_mobilevit.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MobileViTImageProcessingTester` (L36), `MobileViTImageProcessingTest` (L68). |
| [`tests/models/mobilevit/test_modeling_mobilevit.py`#L41](../../../../OSS/transformers/tests/models/mobilevit/test_modeling_mobilevit.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MobileViTConfigTester` (L41), `MobileViTModelTester` (L49), `MobileViTModelTest` (L164), `prepare_img` (L267), `MobileViTModelIntegrationTest` (L274). |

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
