# Flava model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/flava.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/flava.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `FLAVA` (L18), `Overview` (L21), `FlavaConfig` (L40), `FlavaTextConfig` (L44), `FlavaImageConfig` (L48), `FlavaMultimodalConfig` (L52). |
| [`src/transformers/models/flava/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/flava/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/flava/configuration_flava.py`#L29](../../../../OSS/transformers/src/transformers/models/flava/configuration_flava.py#L29) | FLAVA model configurations; key declarations: FlavaImageConfig, FlavaTextConfig, FlavaMultimodalConfig, FlavaImageCodebookConfig, FlavaConfig **Declarations:** `FlavaImageConfig` (L29), `FlavaTextConfig` (L71), `FlavaMultimodalConfig` (L109), `FlavaImageCodebookConfig` (L147), `FlavaConfig` (L185). |
| [`src/transformers/models/flava/convert_dalle_to_flava_codebook.py`#L23](../../../../OSS/transformers/src/transformers/models/flava/convert_dalle_to_flava_codebook.py#L23) | Copy/paste/tweak model's weights to transformers design.; key declarations: rreplace, count_parameters, upgrade_state_dict, convert_dalle_checkpoint **Declarations:** `rreplace` (L23), `count_parameters` (L28), `upgrade_state_dict` (L33), `convert_dalle_checkpoint` (L56). |
| [`src/transformers/models/flava/convert_flava_original_pytorch_to_hf.py`#L24](../../../../OSS/transformers/src/transformers/models/flava/convert_flava_original_pytorch_to_hf.py#L24) | Copy/paste/tweak model's weights to transformers design.; key declarations: count_parameters, upgrade_state_dict, convert_flava_checkpoint **Declarations:** `count_parameters` (L24), `upgrade_state_dict` (L29), `convert_flava_checkpoint` (L61). |
| [`src/transformers/models/flava/image_processing_flava.py`#L51](../../../../OSS/transformers/src/transformers/models/flava/image_processing_flava.py#L51) | Image processor class for Flava.; key declarations: FlavaImageProcessorKwargs, FlavaMaskingGenerator, FlavaImageProcessor **Declarations:** `FlavaImageProcessorKwargs` (L51), `FlavaMaskingGenerator` (L136), `FlavaImageProcessor` (L213). |
| [`src/transformers/models/flava/image_processing_pil_flava.py`#L64](../../../../OSS/transformers/src/transformers/models/flava/image_processing_pil_flava.py#L64) | Image processor class for Flava.; key declarations: FlavaImageProcessorKwargs, FlavaMaskingGenerator, FlavaImageProcessorPil **Declarations:** `FlavaImageProcessorKwargs` (L64), `FlavaMaskingGenerator` (L150), `FlavaImageProcessorPil` (L227). |
| [`src/transformers/models/flava/modeling_flava.py`#L62](../../../../OSS/transformers/src/transformers/models/flava/modeling_flava.py#L62) | PyTorch FLAVA model.; key declarations: FlavaModelOutput, FlavaLosses, FlavaForPreTrainingOutput, FlavaImageEmbeddings, PatchEmbeddings, FlavaTextEmbeddings, FlavaSelfAttention, FlavaSelfOutput **Declarations:** `FlavaModelOutput` (L62), `FlavaLosses` (L98), `FlavaForPreTrainingOutput` (L142), `FlavaImageEmbeddings` (L234), `PatchEmbeddings` (L334), `FlavaTextEmbeddings` (L370), `FlavaSelfAttention` (L420), `FlavaSelfOutput` (L477), `FlavaAttention` (L495), `FlavaIntermediate` (L517), `FlavaOutput` (L534), `FlavaLayer` (L550) … 12 more top-level declarations. |
| [`src/transformers/models/flava/processing_flava.py`#L23](../../../../OSS/transformers/src/transformers/models/flava/processing_flava.py#L23) | Image/Text processor class for FLAVA; key declarations: FlavaProcessor **Declarations:** `FlavaProcessor` (L23). |
| [`tests/models/flava/__init__.py`](../../../../OSS/transformers/tests/models/flava/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/flava/test_image_processing_flava.py`#L37](../../../../OSS/transformers/tests/models/flava/test_image_processing_flava.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FlavaImageProcessingTester` (L37), `FlavaImageProcessingTest` (L66). |
| [`tests/models/flava/test_modeling_flava.py`#L68](../../../../OSS/transformers/tests/models/flava/test_modeling_flava.py#L68) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FlavaImageModelTester` (L68), `FlavaImageModelTest` (L144), `FlavaTextModelTester` (L311), `FlavaTextModelTest` (L400), `FlavaMultimodalModelTester` (L444), `FlavaMultimodalModelTest` (L522), `FlavaImageCodebookTester` (L585), `FlavaImageCodebookTest` (L631), `FlavaModelTester` (L706), `FlavaModelTest` (L837), `FlavaForPreTrainingTester` (L906), `FlavaForPreTrainingTest` (L1054) … 3 more top-level declarations. |
| [`tests/models/flava/test_processing_flava.py`#L36](../../../../OSS/transformers/tests/models/flava/test_processing_flava.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FlavaProcessorTest` (L36). |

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
