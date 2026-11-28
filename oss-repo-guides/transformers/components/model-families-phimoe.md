# Phimoe model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/phimoe.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/phimoe.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PhiMoE` (L18), `Overview` (L25), `Summary` (L29), `Usage tips` (L37), `How to use PhiMoE` (L42), `PhimoeConfig` (L100). |
| [`src/transformers/models/phimoe/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/phimoe/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/phimoe/configuration_phimoe.py`#L26](../../../../OSS/transformers/src/transformers/models/phimoe/configuration_phimoe.py#L26) | PyTorch Phi-MoE model.; key declarations: PhimoeConfig **Declarations:** `PhimoeConfig` (L26). |
| [`src/transformers/models/phimoe/modeling_phimoe.py`#L45](../../../../OSS/transformers/src/transformers/models/phimoe/modeling_phimoe.py#L45) | Rotates half the hidden dims of the input.; key declarations: PhimoeRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, PhimoeAttention, PhimoeMultiplier, PhimoeExperts **Declarations:** `PhimoeRotaryEmbedding` (L45), `rotate_half` (L99), `apply_rotary_pos_emb` (L107), `repeat_kv` (L132), `eager_attention_forward` (L144), `PhimoeAttention` (L170), `PhimoeMultiplier` (L238), `PhimoeExperts` (L301), `sparsemixer` (L340), `PhimoeTopKRouter` (L463), `PhimoeSparseMoeBlock` (L483), `PhimoeDecoderLayer` (L519) … 5 more top-level declarations. |
| [`src/transformers/models/phimoe/modular_phimoe.py`#L40](../../../../OSS/transformers/src/transformers/models/phimoe/modular_phimoe.py#L40) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PhimoeRotaryEmbedding` (L40), `PhimoeAttention` (L74), `PhimoeMultiplier` (L78), `sparsemixer` (L140), `PhimoeExperts` (L263), `PhimoeTopKRouter` (L267), `PhimoeSparseMoeBlock` (L287), `PhimoeDecoderLayer` (L323), `PhimoePreTrainedModel` (L334), `PhimoeModel` (L342), `PhimoeForCausalLM` (L348), `PhimoeForSequenceClassification` (L393). |
| [`tests/models/phimoe/__init__.py`](../../../../OSS/transformers/tests/models/phimoe/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/phimoe/test_modeling_phimoe.py`#L89](../../../../OSS/transformers/tests/models/phimoe/test_modeling_phimoe.py#L89) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PhimoeModelTester` (L89), `PhimoeModelTest` (L95), `PhimoeIntegrationTest` (L116). |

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
