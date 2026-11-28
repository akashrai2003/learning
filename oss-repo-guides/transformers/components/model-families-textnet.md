# Textnet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/textnet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/textnet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TextNet` (L18), `Overview` (L21), `Usage tips` (L32), `TextNetConfig` (L39), `TextNetImageProcessor` (L43), `TextNetImageProcessorPil` (L48). |
| [`src/transformers/models/textnet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/textnet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/textnet/configuration_textnet.py`#L25](../../../../OSS/transformers/src/transformers/models/textnet/configuration_textnet.py#L25) | TextNet model configuration; key declarations: TextNetConfig **Declarations:** `TextNetConfig` (L25). |
| [`src/transformers/models/textnet/convert_textnet_to_hf.py`#L43](../../../../OSS/transformers/src/transformers/models/textnet/convert_textnet_to_hf.py#L43) | Python implementation/support module; key declarations: prepare_config, convert_textnet_checkpoint **Declarations:** `prepare_config` (L43), `convert_textnet_checkpoint` (L116). |
| [`src/transformers/models/textnet/image_processing_pil_textnet.py`#L35](../../../../OSS/transformers/src/transformers/models/textnet/image_processing_pil_textnet.py#L35) | Image processor class for TextNet.; key declarations: TextNetImageProcessorKwargs, TextNetImageProcessorPil **Declarations:** `TextNetImageProcessorKwargs` (L35), `TextNetImageProcessorPil` (L45). |
| [`src/transformers/models/textnet/image_processing_textnet.py`#L34](../../../../OSS/transformers/src/transformers/models/textnet/image_processing_textnet.py#L34) | Image processor class for TextNet.; key declarations: TextNetImageProcessorKwargs, TextNetImageProcessor **Declarations:** `TextNetImageProcessorKwargs` (L34), `TextNetImageProcessor` (L44). |
| [`src/transformers/models/textnet/modeling_textnet.py`#L39](../../../../OSS/transformers/src/transformers/models/textnet/modeling_textnet.py#L39) | PyTorch TextNet model.; key declarations: TextNetConvLayer, TextNetRepConvLayer, TextNetStage, TextNetEncoder, TextNetPreTrainedModel, TextNetModel, TextNetForImageClassification, TextNetBackbone **Declarations:** `TextNetConvLayer` (L39), `TextNetRepConvLayer` (L73), `TextNetStage` (L163), `TextNetEncoder` (L187), `TextNetPreTrainedModel` (L217), `TextNetModel` (L224), `TextNetForImageClassification` (L271), `TextNetBackbone` (L341). |
| [`tests/models/textnet/__init__.py`](../../../../OSS/transformers/tests/models/textnet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/textnet/test_image_processing_textnet.py`#L23](../../../../OSS/transformers/tests/models/textnet/test_image_processing_textnet.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TextNetImageProcessingTester` (L23), `TextNetImageProcessingTest` (L35). |
| [`tests/models/textnet/test_modeling_textnet.py`#L40](../../../../OSS/transformers/tests/models/textnet/test_modeling_textnet.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TextNetConfigTester` (L40), `TextNetModelTester` (L48), `TextNetModelTest` (L198), `TextNetModelIntegrationTest` (L291), `TextNetBackboneTest` (L323). |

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
