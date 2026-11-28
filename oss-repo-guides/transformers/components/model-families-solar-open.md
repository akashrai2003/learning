# Solar Open model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/solar_open.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/solar_open.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SolarOpen` (L25), `Overview` (L27), `Usage Tips` (L41), `Load model and tokenizer` (L59), `Prepare input` (L67), `Generate response` (L78). |
| [`src/transformers/models/solar_open/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/solar_open/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/solar_open/configuration_solar_open.py`#L30](../../../../OSS/transformers/src/transformers/models/solar_open/configuration_solar_open.py#L30) | n_group (`int`, *optional*, defaults to 1):
    Number of groups for routed experts.; key declarations: SolarOpenConfig **Declarations:** `SolarOpenConfig` (L30). |
| [`src/transformers/models/solar_open/modeling_solar_open.py`#L44](../../../../OSS/transformers/src/transformers/models/solar_open/modeling_solar_open.py#L44) | Collection of expert weights stored as 3D tensors.; key declarations: SolarOpenDecoderLayer, SolarOpenMLP, SolarOpenTopkRouter, SolarOpenExperts, SolarOpenMoE, rotate_half, apply_rotary_pos_emb, repeat_kv **Declarations:** `SolarOpenDecoderLayer` (L44), `SolarOpenMLP` (L87), `SolarOpenTopkRouter` (L103), `SolarOpenExperts` (L145), `SolarOpenMoE` (L184), `rotate_half` (L208), `apply_rotary_pos_emb` (L216), `repeat_kv` (L241), `eager_attention_forward` (L253), `SolarOpenAttention` (L279), `SolarOpenRMSNorm` (L346), `SolarOpenPreTrainedModel` (L367) … 3 more top-level declarations. |
| [`src/transformers/models/solar_open/modular_solar_open.py`#L35](../../../../OSS/transformers/src/transformers/models/solar_open/modular_solar_open.py#L35) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SolarOpenConfig` (L35), `SolarOpenDecoderLayer` (L70), `SolarOpenMoE` (L76), `SolarOpenAttention` (L80), `SolarOpenRMSNorm` (L86), `SolarOpenPreTrainedModel` (L90), `SolarOpenModel` (L94), `SolarOpenForCausalLM` (L98). |
| [`tests/models/solar_open/__init__.py`](../../../../OSS/transformers/tests/models/solar_open/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/solar_open/test_modeling_solar_open.py`#L37](../../../../OSS/transformers/tests/models/solar_open/test_modeling_solar_open.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SolarOpenModelTester` (L37), `SolarOpenModelTest` (L55), `SolarOpenIntegrationTest` (L77). |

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
