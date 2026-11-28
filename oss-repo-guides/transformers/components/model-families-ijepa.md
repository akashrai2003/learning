# Ijepa model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/ijepa.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/ijepa.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `I-JEPA` (L25), `IJepaConfig` (L127), `IJepaModel` (L131), `IJepaForImageClassification` (L136). |
| [`src/transformers/models/ijepa/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/ijepa/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/ijepa/configuration_ijepa.py`#L24](../../../../OSS/transformers/src/transformers/models/ijepa/configuration_ijepa.py#L24) | I-JEPA model configuration; key declarations: IJepaConfig **Declarations:** `IJepaConfig` (L24). |
| [`src/transformers/models/ijepa/convert_ijepa_to_hf.py`#L66](../../../../OSS/transformers/src/transformers/models/ijepa/convert_ijepa_to_hf.py#L66) | Convert IJEPA checkpoints from the original repository.

URL: https://github.com/facebookresearch/ijepa; key declarations: convert_old_keys_to_new_keys, read_in_q_k_v, rename_key, prepare_img, get_ijepa_config, write_model, main **Declarations:** `convert_old_keys_to_new_keys` (L66), `read_in_q_k_v` (L94), `rename_key` (L112), `prepare_img` (L118), `get_ijepa_config` (L125), `write_model` (L150), `main` (L229). |
| [`src/transformers/models/ijepa/modeling_ijepa.py`#L25](../../../../OSS/transformers/src/transformers/models/ijepa/modeling_ijepa.py#L25) | This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial
`hidden_states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a
Transformer.; key declarations: IJepaPatchEmbeddings, IJepaEmbeddings, eager_attention_forward, IJepaAttention, IJepaMLP, IJepaLayer, IJepaPreTrainedModel, IJepaPooler **Declarations:** `IJepaPatchEmbeddings` (L25), `IJepaEmbeddings` (L55), `eager_attention_forward` (L141), `IJepaAttention` (L169), `IJepaMLP` (L218), `IJepaLayer` (L234), `IJepaPreTrainedModel` (L267), `IJepaPooler` (L298), `IJepaModel` (L314), `IJepaForImageClassification` (L383). |
| [`src/transformers/models/ijepa/modular_ijepa.py`#L13](../../../../OSS/transformers/src/transformers/models/ijepa/modular_ijepa.py#L13) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `IJepaEmbeddings` (L13), `IJepaPreTrainedModel` (L93), `IJepaModel` (L107), `IJepaForImageClassification` (L134). |
| [`tests/models/ijepa/__init__.py`](../../../../OSS/transformers/tests/models/ijepa/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/ijepa/test_modeling_ijepa.py`#L53](../../../../OSS/transformers/tests/models/ijepa/test_modeling_ijepa.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `IJepaModelTester` (L53), `IJepaModelTest` (L174), `prepare_img` (L239), `IJepaModelIntegrationTest` (L246). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
