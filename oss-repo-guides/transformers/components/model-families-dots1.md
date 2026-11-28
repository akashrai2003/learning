# Dots1 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/dots1.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/dots1.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `dots.llm1` (L25), `Dots1Config` (L66), `Dots1Model` (L70), `Dots1ForCausalLM` (L75). |
| [`src/transformers/models/dots1/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/dots1/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/dots1/configuration_dots1.py`#L29](../../../../OSS/transformers/src/transformers/models/dots1/configuration_dots1.py#L29) | n_group (`int`, *optional*, defaults to 1):
    Number of groups for routed experts.
first_k_dense_replace (`int`, *optional*, defaults to 0):
    Number of dense layers at the beginning of the model before the first MoE; key declarations: Dots1Config **Declarations:** `Dots1Config` (L29). |
| [`src/transformers/models/dots1/modeling_dots1.py`#L46](../../../../OSS/transformers/src/transformers/models/dots1/modeling_dots1.py#L46) | Rotates half the hidden dims of the input.; key declarations: Dots1RMSNorm, Dots1RotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Dots1Attention, Dots1MLP **Declarations:** `Dots1RMSNorm` (L46), `Dots1RotaryEmbedding` (L66), `rotate_half` (L112), `apply_rotary_pos_emb` (L120), `repeat_kv` (L145), `eager_attention_forward` (L157), `Dots1Attention` (L183), `Dots1MLP` (L256), `Dots1TopkRouter` (L272), `Dots1Experts` (L314), `Dots1MoE` (L353), `Dots1DecoderLayer` (L377) … 3 more top-level declarations. |
| [`src/transformers/models/dots1/modular_dots1.py`#L47](../../../../OSS/transformers/src/transformers/models/dots1/modular_dots1.py#L47) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Dots1Config` (L47), `Dots1RMSNorm` (L144), `Dots1RotaryEmbedding` (L148), `Dots1Attention` (L152), `Dots1MLP` (L156), `Dots1TopkRouter` (L160), `Dots1MoE` (L164), `Dots1DecoderLayer` (L168), `Dots1PreTrainedModel` (L172), `Dots1Model` (L176), `Dots1ForCausalLM` (L239). |
| [`tests/models/dots1/__init__.py`](../../../../OSS/transformers/tests/models/dots1/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/dots1/test_modeling_dots1.py`#L41](../../../../OSS/transformers/tests/models/dots1/test_modeling_dots1.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Dots1ModelTester` (L41), `Dots1ModelTest` (L55), `Dots1IntegrationTest` (L60). |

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
