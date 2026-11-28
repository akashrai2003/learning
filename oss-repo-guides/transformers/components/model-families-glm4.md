# Glm4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm4.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/glm4.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GLM-4-0414` (L18), `Overview` (L20), `Glm4Config` (L54), `Glm4Model` (L58), `Glm4ForCausalLM` (L63), `Glm4ForSequenceClassification` (L68). |
| [`src/transformers/models/glm4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm4/configuration_glm4.py`#L26](../../../../OSS/transformers/src/transformers/models/glm4/configuration_glm4.py#L26) | Example:

```python
>>> from transformers import Glm4Model, Glm4Config
>>> # Initializing a Glm4 glm4-4-9b-chat style configuration
>>> configuration = Glm4Config()
>>> # Initializing a model from the glm4-4-9b-chat styl; key declarations: Glm4Config **Declarations:** `Glm4Config` (L26). |
| [`src/transformers/models/glm4/convert_glm4_weights_to_hf.py`#L45](../../../../OSS/transformers/src/transformers/models/glm4/convert_glm4_weights_to_hf.py#L45) | Python implementation/support module; key declarations: load_weights, map_old_key_to_new, convert_state_dict, convert_config, convert_glm4_tokenizer, convert_glm4_model **Declarations:** `load_weights` (L45), `map_old_key_to_new` (L69), `convert_state_dict` (L83), `convert_config` (L109), `convert_glm4_tokenizer` (L141), `convert_glm4_model` (L161). |
| [`src/transformers/models/glm4/modeling_glm4.py`#L49](../../../../OSS/transformers/src/transformers/models/glm4/modeling_glm4.py#L49) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: Glm4MLP, Glm4DecoderLayer, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb, Glm4Attention, Glm4RotaryEmbedding **Declarations:** `Glm4MLP` (L49), `Glm4DecoderLayer` (L67), `repeat_kv` (L114), `eager_attention_forward` (L126), `rotate_half` (L151), `apply_rotary_pos_emb` (L158), `Glm4Attention` (L198), `Glm4RotaryEmbedding` (L264), `Glm4RMSNorm` (L313), `Glm4PreTrainedModel` (L334), `Glm4Model` (L352), `Glm4ForCausalLM` (L427) … 2 more top-level declarations. |
| [`src/transformers/models/glm4/modular_glm4.py`#L36](../../../../OSS/transformers/src/transformers/models/glm4/modular_glm4.py#L36) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Glm4MLP` (L36), `Glm4DecoderLayer` (L40), `Glm4Attention` (L87), `Glm4ForCausalLM` (L91), `Glm4ForSequenceClassification` (L116), `Glm4ForTokenClassification` (L120). |
| [`tests/models/glm4/__init__.py`](../../../../OSS/transformers/tests/models/glm4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm4/test_modeling_glm4.py`#L42](../../../../OSS/transformers/tests/models/glm4/test_modeling_glm4.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm4ModelTester` (L42), `Glm4ModelTest` (L55), `Glm4IntegrationTest` (L62). |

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
