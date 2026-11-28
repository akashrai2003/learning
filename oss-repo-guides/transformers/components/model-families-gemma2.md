# Gemma2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gemma2.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/gemma2.md#L26) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Gemma2` (L26), `Gemma2Config` (L116), `Gemma2Model` (L120), `Gemma2ForCausalLM` (L125), `Gemma2ForSequenceClassification` (L130), `Gemma2ForTokenClassification` (L135). |
| [`src/transformers/models/gemma2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gemma2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gemma2/configuration_gemma2.py`#L30](../../../../OSS/transformers/src/transformers/models/gemma2/configuration_gemma2.py#L30) | query_pre_attn_scalar (`float`, *optional*, defaults to 256):
    scaling factor used on the attention scores
final_logit_softcapping (`float`, *optional*, defaults to 30.0):
    scaling factor when applying tanh softcap; key declarations: Gemma2Config **Declarations:** `Gemma2Config` (L30). |
| [`src/transformers/models/gemma2/convert_gemma2_weights_to_hf.py`#L74](../../../../OSS/transformers/src/transformers/models/gemma2/convert_gemma2_weights_to_hf.py#L74) | Python implementation/support module; key declarations: write_model, write_tokenizer, main **Declarations:** `write_model` (L74), `write_tokenizer` (L151), `main` (L167). |
| [`src/transformers/models/gemma2/modeling_gemma2.py`#L49](../../../../OSS/transformers/src/transformers/models/gemma2/modeling_gemma2.py#L49) | Rotates half the hidden dims of the input.; key declarations: Gemma2RMSNorm, Gemma2MLP, Gemma2RotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Gemma2Attention **Declarations:** `Gemma2RMSNorm` (L49), `Gemma2MLP` (L69), `Gemma2RotaryEmbedding` (L85), `rotate_half` (L131), `apply_rotary_pos_emb` (L139), `repeat_kv` (L164), `eager_attention_forward` (L176), `Gemma2Attention` (L211), `Gemma2DecoderLayer` (L284), `Gemma2TextScaledWordEmbedding` (L332), `Gemma2PreTrainedModel` (L347), `Gemma2Model` (L373) … 3 more top-level declarations. |
| [`src/transformers/models/gemma2/modular_gemma2.py`#L57](../../../../OSS/transformers/src/transformers/models/gemma2/modular_gemma2.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Gemma2Config` (L57), `Gemma2RMSNorm` (L137), `Gemma2MLP` (L141), `Gemma2RotaryEmbedding` (L147), `eager_attention_forward` (L174), `Gemma2Attention` (L208), `Gemma2DecoderLayer` (L263), `Gemma2PreTrainedModel` (L311), `Gemma2Model` (L315), `Gemma2ForCausalLM` (L386), `Gemma2ForSequenceClassification` (L454), `Gemma2ForTokenClassification` (L458). |
| [`tests/models/gemma2/__init__.py`](../../../../OSS/transformers/tests/models/gemma2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gemma2/test_modeling_gemma2.py`#L52](../../../../OSS/transformers/tests/models/gemma2/test_modeling_gemma2.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma2ModelTester` (L52), `Gemma2ModelTest` (L58), `Gemma2IntegrationTest` (L69). |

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
