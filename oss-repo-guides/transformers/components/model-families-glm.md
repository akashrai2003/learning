# Glm model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/glm.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GLM-4` (L18), `Overview` (L26), `Usage tips` (L55), `GlmConfig` (L83), `GlmModel` (L87), `GlmForCausalLM` (L92). |
| [`src/transformers/models/glm/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm/configuration_glm.py`#L26](../../../../OSS/transformers/src/transformers/models/glm/configuration_glm.py#L26) | Example:

```python
>>> from transformers import GlmModel, GlmConfig
>>> # Initializing a Glm glm-4-9b-chat style configuration
>>> configuration = GlmConfig()
>>> # Initializing a model from the glm-4-9b-chat style conf; key declarations: GlmConfig **Declarations:** `GlmConfig` (L26). |
| [`src/transformers/models/glm/convert_glm_weights_to_hf.py`#L40](../../../../OSS/transformers/src/transformers/models/glm/convert_glm_weights_to_hf.py#L40) | Python implementation/support module; key declarations: load_weights, map_old_key_to_new, convert_state_dict, convert_config, convert_glm_tokenizer, convert_glm_model **Declarations:** `load_weights` (L40), `map_old_key_to_new` (L64), `convert_state_dict` (L78), `convert_config` (L104), `convert_glm_tokenizer` (L136), `convert_glm_model` (L156). |
| [`src/transformers/models/glm/modeling_glm.py`#L48](../../../../OSS/transformers/src/transformers/models/glm/modeling_glm.py#L48) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: GlmMLP, GlmRotaryEmbedding, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb, GlmAttention, GlmRMSNorm **Declarations:** `GlmMLP` (L48), `GlmRotaryEmbedding` (L66), `repeat_kv` (L114), `eager_attention_forward` (L126), `rotate_half` (L151), `apply_rotary_pos_emb` (L158), `GlmAttention` (L198), `GlmRMSNorm` (L265), `GlmDecoderLayer` (L285), `GlmPreTrainedModel` (L330), `GlmModel` (L348), `GlmForCausalLM` (L423) … 2 more top-level declarations. |
| [`src/transformers/models/glm/modular_glm.py`#L37](../../../../OSS/transformers/src/transformers/models/glm/modular_glm.py#L37) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GlmMLP` (L37), `GlmRotaryEmbedding` (L41), `rotate_half` (L63), `apply_rotary_pos_emb` (L70), `GlmAttention` (L111), `GlmForCausalLM` (L117), `GlmForSequenceClassification` (L121), `GlmForTokenClassification` (L125). |
| [`tests/models/glm/__init__.py`](../../../../OSS/transformers/tests/models/glm/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm/test_modeling_glm.py`#L42](../../../../OSS/transformers/tests/models/glm/test_modeling_glm.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GlmModelTester` (L42), `GlmModelTest` (L55), `GlmIntegrationTest` (L61). |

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
