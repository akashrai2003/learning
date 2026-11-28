# Hiera model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/hiera.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/hiera.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Hiera` (L18), `Overview` (L21), `Resources` (L38), `HieraConfig` (L47), `HieraModel` (L51), `HieraForPreTraining` (L56). |
| [`src/transformers/models/hiera/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/hiera/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/hiera/configuration_hiera.py`#L25](../../../../OSS/transformers/src/transformers/models/hiera/configuration_hiera.py#L25) | Hiera model configuration; key declarations: HieraConfig **Declarations:** `HieraConfig` (L25). |
| [`src/transformers/models/hiera/convert_hiera_to_hf.py`#L40](../../../../OSS/transformers/src/transformers/models/hiera/convert_hiera_to_hf.py#L40) | Convert Hiera checkpoints from the original repository.

URL: https://github.com/facebookresearch/hiera; key declarations: create_rename_keys, remove_classification_head_, rename_key, prepare_img, get_labels_for_classifier, get_hiera_config, convert_hiera_checkpoint **Declarations:** `create_rename_keys` (L40), `remove_classification_head_` (L140), `rename_key` (L146), `prepare_img` (L152), `get_labels_for_classifier` (L159), `get_hiera_config` (L172), `convert_hiera_checkpoint` (L207). |
| [`src/transformers/models/hiera/modeling_hiera.py`#L48](../../../../OSS/transformers/src/transformers/models/hiera/modeling_hiera.py#L48) | PyTorch Hiera model.; key declarations: HieraEncoderOutput, HieraModelOutput, HieraForImageClassificationOutput, HieraForPreTrainingOutput, HieraPatchEmbeddings, HieraEmbeddings, HieraMaskUnitAttention, HieraMlp **Declarations:** `HieraEncoderOutput` (L48), `HieraModelOutput` (L70), `HieraForImageClassificationOutput` (L101), `HieraForPreTrainingOutput` (L120), `HieraPatchEmbeddings` (L145), `HieraEmbeddings` (L237), `HieraMaskUnitAttention` (L313), `HieraMlp` (L385), `HieraDropPath` (L400), `HieraLayer` (L424), `HieraStage` (L485), `undo_windowing` (L532) … 10 more top-level declarations. |
| [`tests/models/hiera/__init__.py`](../../../../OSS/transformers/tests/models/hiera/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/hiera/test_modeling_hiera.py`#L51](../../../../OSS/transformers/tests/models/hiera/test_modeling_hiera.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HieraModelTester` (L51), `HieraModelTest` (L209), `prepare_img` (L501), `HieraModelIntegrationTest` (L509), `HieraBackboneTest` (L610). |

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
