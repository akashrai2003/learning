# Focalnet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/focalnet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/focalnet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `FocalNet` (L18), `Overview` (L21), `FocalNetConfig` (L35), `FocalNetModel` (L39), `FocalNetForMaskedImageModeling` (L44), `FocalNetForImageClassification` (L49). |
| [`src/transformers/models/focalnet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/focalnet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/focalnet/configuration_focalnet.py`#L25](../../../../OSS/transformers/src/transformers/models/focalnet/configuration_focalnet.py#L25) | FocalNet model configuration; key declarations: FocalNetConfig **Declarations:** `FocalNetConfig` (L25). |
| [`src/transformers/models/focalnet/convert_focalnet_to_hf_format.py`#L30](../../../../OSS/transformers/src/transformers/models/focalnet/convert_focalnet_to_hf_format.py#L30) | Convert FocalNet checkpoints from the original repository. URL: https://github.com/microsoft/FocalNet/tree/main; key declarations: get_focalnet_config, rename_key, convert_focalnet_checkpoint **Declarations:** `get_focalnet_config` (L30), `rename_key` (L90), `convert_focalnet_checkpoint` (L123). |
| [`src/transformers/models/focalnet/modeling_focalnet.py`#L43](../../../../OSS/transformers/src/transformers/models/focalnet/modeling_focalnet.py#L43) | PyTorch FocalNet model.; key declarations: FocalNetEncoderOutput, FocalNetModelOutput, FocalNetMaskedImageModelingOutput, FocalNetImageClassifierOutput, FocalNetEmbeddings, FocalNetPatchEmbeddings, FocalNetModulation, FocalNetMlp **Declarations:** `FocalNetEncoderOutput` (L43), `FocalNetModelOutput` (L64), `FocalNetMaskedImageModelingOutput` (L88), `FocalNetImageClassifierOutput` (L114), `FocalNetEmbeddings` (L134), `FocalNetPatchEmbeddings` (L174), `FocalNetModulation` (L245), `FocalNetMlp` (L316), `FocalNetDropPath` (L336), `FocalNetLayer` (L360), `FocalNetStage` (L429), `FocalNetEncoder` (L495) … 5 more top-level declarations. |
| [`tests/models/focalnet/__init__.py`](../../../../OSS/transformers/tests/models/focalnet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/focalnet/test_modeling_focalnet.py`#L48](../../../../OSS/transformers/tests/models/focalnet/test_modeling_focalnet.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FocalNetModelTester` (L48), `FocalNetModelTest` (L206), `FocalNetModelIntegrationTest` (L370), `FocalNetBackboneTest` (L406). |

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

**Coverage note:** these 7 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
