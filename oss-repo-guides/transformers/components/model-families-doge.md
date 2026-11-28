# Doge model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/doge.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/doge.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Doge` (L18), `Overview` (L20), `Usage` (L30), `DogeConfig` (L89), `DogeModel` (L93), `DogeForCausalLM` (L98). |
| [`src/transformers/models/doge/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/doge/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/doge/configuration_doge.py`#L31](../../../../OSS/transformers/src/transformers/models/doge/configuration_doge.py#L31) | keep_window_size (`int`, *optional*, defaults to 2048):
    The window size of tokens that are not dynamically masked, and dynamic masking is only performed when the sequence length exceeds this value.
is_moe (`bool`, *o; key declarations: DogeConfig **Declarations:** `DogeConfig` (L31). |
| [`src/transformers/models/doge/convert_doge_weights_to_hf.py`#L49](../../../../OSS/transformers/src/transformers/models/doge/convert_doge_weights_to_hf.py#L49) | Python implementation/support module; key declarations: load_weights, map_old_key_to_new, convert_state_dict, convert_doge_model **Declarations:** `load_weights` (L49), `map_old_key_to_new` (L69), `convert_state_dict` (L83), `convert_doge_model` (L94). |
| [`src/transformers/models/doge/modeling_doge.py`#L55](../../../../OSS/transformers/src/transformers/models/doge/modeling_doge.py#L55) | Rotates half the hidden dims of the input.; key declarations: DogeRMSNorm, DogeRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, flex_attention_forward, DogeAttention **Declarations:** `DogeRMSNorm` (L55), `DogeRotaryEmbedding` (L75), `rotate_half` (L121), `apply_rotary_pos_emb` (L129), `repeat_kv` (L154), `eager_attention_forward` (L166), `flex_attention_forward` (L191), `DogeAttention` (L241), `DogeMLP` (L364), `DogeCDMoE` (L380), `DogeDecoderLayer` (L439), `DogePreTrainedModel` (L492) … 4 more top-level declarations. |
| [`src/transformers/models/doge/modular_doge.py`#L62](../../../../OSS/transformers/src/transformers/models/doge/modular_doge.py#L62) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DogeConfig` (L62), `DogeRMSNorm` (L140), `DogeRotaryEmbedding` (L144), `flex_attention_forward` (L148), `DogeAttention` (L198), `DogeMLP` (L321), `DogeCDMoE` (L325), `DogeDecoderLayer` (L384), `DogePreTrainedModel` (L436), `DogeModel` (L458), `load_balancing_loss_func` (L517), `DogeForCausalLM` (L623) … 1 more top-level declarations. |
| [`tests/models/doge/__init__.py`](../../../../OSS/transformers/tests/models/doge/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/doge/test_modeling_doge.py`#L45](../../../../OSS/transformers/tests/models/doge/test_modeling_doge.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DogeModelTester` (L45), `DogeModelTest` (L256), `DogeIntegrationTest` (L395). |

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
