# Uvdoc model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/uvdoc.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/uvdoc.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `UVDoc` (L18), `Overview` (L21), `Usage` (L25), `Single input inference` (L27), `Batched inference` (L60), `UVDocConfig` (L91). |
| [`src/transformers/models/uvdoc/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/uvdoc/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/uvdoc/configuration_uvdoc.py`#L34](../../../../OSS/transformers/src/transformers/models/uvdoc/configuration_uvdoc.py#L34) | resnet_head (`Sequence[list[int] \\| tuple[int, ...]]`, *optional*, defaults to `((3, 32), (32, 32))`):
    Configuration for the ResNet head layers in format [in_channels, out_channels].
resnet_configs (`Sequence[Sequence; key declarations: UVDocBackboneConfig, UVDocConfig **Declarations:** `UVDocBackboneConfig` (L34), `UVDocConfig` (L114). |
| [`src/transformers/models/uvdoc/image_processing_uvdoc.py`#L34](../../../../OSS/transformers/src/transformers/models/uvdoc/image_processing_uvdoc.py#L34) | Python implementation/support module; key declarations: UVDocImageProcessor **Declarations:** `UVDocImageProcessor` (L34). |
| [`src/transformers/models/uvdoc/modeling_uvdoc.py`#L37](../../../../OSS/transformers/src/transformers/models/uvdoc/modeling_uvdoc.py#L37) | Convolutional layer with batch normalization and activation.; key declarations: UVDocConvLayer, UVDocResidualBlock, UVDocResNetStage, UVDocResNet, UVDocBridgeBlock, UVDocPointPositions2D, UVDocPreTrainedModel, UVDocBridge **Declarations:** `UVDocConvLayer` (L37), `UVDocResidualBlock` (L74), `UVDocResNetStage` (L136), `UVDocResNet` (L163), `UVDocBridgeBlock` (L193), `UVDocPointPositions2D` (L213), `UVDocPreTrainedModel` (L245), `UVDocBridge` (L268), `UVDocBackbone` (L293), `UVDocHead` (L333), `UVDocModel` (L365). |
| [`src/transformers/models/uvdoc/modular_uvdoc.py`#L48](../../../../OSS/transformers/src/transformers/models/uvdoc/modular_uvdoc.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `UVDocBackboneConfig` (L48), `UVDocConfig` (L128), `UVDocImageProcessor` (L157), `UVDocConvLayer` (L268), `UVDocResidualBlock` (L297), `UVDocResNetStage` (L359), `UVDocResNet` (L386), `UVDocBridgeBlock` (L416), `UVDocPointPositions2D` (L436), `UVDocPreTrainedModel` (L468), `UVDocBridge` (L481), `UVDocBackbone` (L506) … 2 more top-level declarations. |
| [`tests/models/uvdoc/__init__.py`](../../../../OSS/transformers/tests/models/uvdoc/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/uvdoc/test_image_processing_uvdoc.py`#L24](../../../../OSS/transformers/tests/models/uvdoc/test_image_processing_uvdoc.py#L24) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UVDocImageProcessingTester` (L24), `UVDocImageProcessingTest` (L35). |
| [`tests/models/uvdoc/test_modeling_uvdoc.py`#L51](../../../../OSS/transformers/tests/models/uvdoc/test_modeling_uvdoc.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UVDocModelTester` (L51), `UVDocBackboneTester` (L142), `UVDocBackboneTest` (L211), `UVDocModelTest` (L228), `UVDocModelIntegrationTest` (L295). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
