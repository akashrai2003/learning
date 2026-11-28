# Bailing Hybrid model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/bailing_hybrid.md`#L15](../../../../OSS/transformers/docs/source/en/model_doc/bailing_hybrid.md#L15) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Ling 3` (L15), `Overview` (L17), `BailingHybridConfig` (L50), `BailingHybridModel` (L54), `BailingHybridForCausalLM` (L59). |
| [`src/transformers/models/bailing_hybrid/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/bailing_hybrid/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/bailing_hybrid/configuration_bailing_hybrid.py`#L31](../../../../OSS/transformers/src/transformers/models/bailing_hybrid/configuration_bailing_hybrid.py#L31) | q_lora_rank (`int`, *optional*, defaults to `None`):
    Low-rank dimension of the query projection in MLA layers. When unset, queries use a single projection.
n_group (`int`, *optional*, defaults to 8):
    Number of ex; key declarations: BailingHybridConfig **Declarations:** `BailingHybridConfig` (L31). |
| [`src/transformers/models/bailing_hybrid/modeling_bailing_hybrid.py`#L55](../../../../OSS/transformers/src/transformers/models/bailing_hybrid/modeling_bailing_hybrid.py#L55) | Collection of expert weights stored as 3D tensors.; key declarations: BailingHybridRMSNorm, BailingHybridRMSNormGated, BailingHybridRotaryEmbedding, BailingHybridExperts, BailingHybridMLP, repeat_kv, eager_attention_forward, apply_rotary_pos_emb_interleave **Declarations:** `BailingHybridRMSNorm` (L55), `BailingHybridRMSNormGated` (L77), `BailingHybridRotaryEmbedding` (L99), `BailingHybridExperts` (L146), `BailingHybridMLP` (L185), `repeat_kv` (L201), `eager_attention_forward` (L213), `apply_rotary_pos_emb_interleave` (L238), `BailingHybridAttention` (L277), `BailingHybridForgetGate` (L410), `apply_mask_to_padding_states` (L434), `causal_conv1d_update` (L447) … 12 more top-level declarations. |
| [`src/transformers/models/bailing_hybrid/modular_bailing_hybrid.py`#L63](../../../../OSS/transformers/src/transformers/models/bailing_hybrid/modular_bailing_hybrid.py#L63) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `BailingHybridConfig` (L63), `BailingHybridRMSNorm` (L190), `BailingHybridRMSNormGated` (L194), `BailingHybridRotaryEmbedding` (L198), `BailingHybridExperts` (L202), `BailingHybridMLP` (L206), `BailingHybridAttention` (L210), `BailingHybridForgetGate` (L272), `BailingHybridDeltaAttention` (L296), `BailingHybridTopkRouter` (L425), `BailingHybridMoE` (L429), `BailingHybridDecoderLayer` (L433) … 3 more top-level declarations. |
| [`tests/models/bailing_hybrid/__init__.py`#L1](../../../../OSS/transformers/tests/models/bailing_hybrid/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/bailing_hybrid/test_modeling_bailing_hybrid.py`#L45](../../../../OSS/transformers/tests/models/bailing_hybrid/test_modeling_bailing_hybrid.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BailingHybridModelTester` (L45), `BailingHybridModelTest` (L73), `BailingHybridIntegrationTest` (L297). |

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
