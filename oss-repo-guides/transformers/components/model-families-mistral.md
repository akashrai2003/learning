# Mistral model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mistral.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/mistral.md#L26) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Mistral` (L26), `specify how to quantize the model` (L99), `MistralConfig` (L138), `MistralCommonBackend` (L142), `MistralModel` (L146), `MistralForCausalLM` (L151). |
| [`src/transformers/models/mistral/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mistral/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mistral/configuration_mistral.py`#L28](../../../../OSS/transformers/src/transformers/models/mistral/configuration_mistral.py#L28) | Mistral model configuration; key declarations: MistralConfig **Declarations:** `MistralConfig` (L28). |
| [`src/transformers/models/mistral/convert_mistral_weights_to_hf.py`#L51](../../../../OSS/transformers/src/transformers/models/mistral/convert_mistral_weights_to_hf.py#L51) | Map of a key of the original state dict to the equivalent key in HF format; key declarations: map_old_key_to_new, read_json, permute_for_rope, convert_state_dict, get_concat_dim, convert_state_dict_sharded, convert_config, convert_and_write_model **Declarations:** `map_old_key_to_new` (L51), `read_json` (L62), `permute_for_rope` (L67), `convert_state_dict` (L75), `get_concat_dim` (L102), `convert_state_dict_sharded` (L114), `convert_config` (L162), `convert_and_write_model` (L194), `convert_and_write_tokenizer` (L223), `main` (L243). |
| [`src/transformers/models/mistral/modeling_mistral.py`#L35](../../../../OSS/transformers/src/transformers/models/mistral/modeling_mistral.py#L35) | Rotates half the hidden dims of the input.; key declarations: MistralMLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, MistralAttention, MistralRMSNorm, MistralDecoderLayer **Declarations:** `MistralMLP` (L35), `rotate_half` (L51), `apply_rotary_pos_emb` (L59), `repeat_kv` (L84), `eager_attention_forward` (L96), `MistralAttention` (L122), `MistralRMSNorm` (L183), `MistralDecoderLayer` (L203), `MistralPreTrainedModel` (L246), `MistralRotaryEmbedding` (L263), `MistralModel` (L310), `MistralForCausalLM` (L385) … 3 more top-level declarations. |
| [`src/transformers/models/mistral/modular_mistral.py`#L37](../../../../OSS/transformers/src/transformers/models/mistral/modular_mistral.py#L37) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MistralMLP` (L37), `MistralAttention` (L45), `MistralDecoderLayer` (L97), `MistralPreTrainedModel` (L104), `MistralModel` (L111), `MistralForCausalLM` (L169), `MistralForTokenClassification` (L173), `MistralForSequenceClassification` (L177), `MistralForQuestionAnswering` (L181). |
| [`tests/models/mistral/__init__.py`](../../../../OSS/transformers/tests/models/mistral/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mistral/test_modeling_mistral.py`#L49](../../../../OSS/transformers/tests/models/mistral/test_modeling_mistral.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MistralModelTester` (L49), `MistralModelTest` (L55), `MistralIntegrationTest` (L73), `Mask4DTestHard` (L304). |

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
