# Olmo model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/olmo.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/olmo.md#L26) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `OLMo` (L26), `OlmoConfig` (L112), `OlmoModel` (L116), `OlmoForCausalLM` (L121), `OlmoForSequenceClassification` (L126). |
| [`src/transformers/models/olmo/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/olmo/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/olmo/configuration_olmo.py`#L30](../../../../OSS/transformers/src/transformers/models/olmo/configuration_olmo.py#L30) | OLMo model configuration; key declarations: OlmoConfig **Declarations:** `OlmoConfig` (L30). |
| [`src/transformers/models/olmo/convert_olmo_weights_to_hf.py`#L51](../../../../OSS/transformers/src/transformers/models/olmo/convert_olmo_weights_to_hf.py#L51) | Python implementation/support module; key declarations: compute_intermediate_size, read_json, write_json, write_model, _write_tokenizer, main **Declarations:** `compute_intermediate_size` (L51), `read_json` (L55), `write_json` (L60), `write_model` (L65), `_write_tokenizer` (L186), `main` (L212). |
| [`src/transformers/models/olmo/modeling_olmo.py`#L49](../../../../OSS/transformers/src/transformers/models/olmo/modeling_olmo.py#L49) | LayerNorm but with no learnable weight or bias.; key declarations: OlmoLayerNorm, OlmoMLP, OlmoRotaryEmbedding, rotate_half, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, OlmoAttention **Declarations:** `OlmoLayerNorm` (L49), `OlmoMLP` (L63), `OlmoRotaryEmbedding` (L79), `rotate_half` (L124), `repeat_kv` (L131), `eager_attention_forward` (L143), `apply_rotary_pos_emb` (L169), `OlmoAttention` (L196), `OlmoDecoderLayer` (L273), `OlmoPreTrainedModel` (L317), `OlmoModel` (L335), `OlmoForCausalLM` (L410) … 1 more top-level declarations. |
| [`src/transformers/models/olmo/modular_olmo.py`#L49](../../../../OSS/transformers/src/transformers/models/olmo/modular_olmo.py#L49) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `OlmoLayerNorm` (L49), `OlmoMLP` (L63), `OlmoRotaryEmbedding` (L73), `apply_rotary_pos_emb` (L84), `OlmoAttention` (L110), `OlmoDecoderLayer` (L162), `OlmoModel` (L170), `OlmoForCausalLM` (L179), `OlmoForSequenceClassification` (L183). |
| [`tests/models/olmo/__init__.py`](../../../../OSS/transformers/tests/models/olmo/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/olmo/test_modeling_olmo.py`#L50](../../../../OSS/transformers/tests/models/olmo/test_modeling_olmo.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OlmoModelTester` (L50), `OlmoModelTest` (L149), `OlmoIntegrationTest` (L186). |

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
