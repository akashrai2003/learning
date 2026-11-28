# T5Gemma2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/t5gemma2.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/t5gemma2.md#L26) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `T5Gemma 2` (L26), `T5Gemma2Config` (L83), `T5Gemma2TextConfig` (L87), `T5Gemma2EncoderConfig` (L91), `T5Gemma2DecoderConfig` (L95), `T5Gemma2Model` (L99). |
| [`src/transformers/models/t5gemma2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/t5gemma2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/t5gemma2/configuration_t5gemma2.py`#L32](../../../../OSS/transformers/src/transformers/models/t5gemma2/configuration_t5gemma2.py#L32) | query_pre_attn_scalar (`float`, *optional*, defaults to 256):
    Scaling factor used on the attention scores
final_logit_softcapping (`float`, *optional*):
    Scaling factor when applying tanh softcapping on the logits; key declarations: T5Gemma2TextConfig, T5Gemma2EncoderConfig, T5Gemma2DecoderConfig, T5Gemma2Config **Declarations:** `T5Gemma2TextConfig` (L32), `T5Gemma2EncoderConfig` (L146), `T5Gemma2DecoderConfig` (L199), `T5Gemma2Config` (L313). |
| [`src/transformers/models/t5gemma2/modeling_t5gemma2.py`#L55](../../../../OSS/transformers/src/transformers/models/t5gemma2/modeling_t5gemma2.py#L55) | Rotates half the hidden dims of the input.; key declarations: T5Gemma2RMSNorm, T5Gemma2MLP, T5Gemma2RotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, T5Gemma2SelfAttention **Declarations:** `T5Gemma2RMSNorm` (L55), `T5Gemma2MLP` (L75), `T5Gemma2RotaryEmbedding` (L94), `rotate_half` (L155), `apply_rotary_pos_emb` (L163), `repeat_kv` (L188), `eager_attention_forward` (L200), `T5Gemma2SelfAttention` (L235), `T5Gemma2MergedAttention` (L315), `T5Gemma2EncoderLayer` (L436), `T5Gemma2DecoderLayer` (L488), `T5Gemma2LMHead` (L548) … 12 more top-level declarations. |
| [`src/transformers/models/t5gemma2/modular_t5gemma2.py`#L78](../../../../OSS/transformers/src/transformers/models/t5gemma2/modular_t5gemma2.py#L78) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `T5Gemma2TextConfig` (L78), `T5Gemma2EncoderConfig` (L105), `T5Gemma2DecoderConfig` (L111), `T5Gemma2Config` (L138), `T5Gemma2RMSNorm` (L210), `T5Gemma2MLP` (L214), `T5Gemma2RotaryEmbedding` (L226), `T5Gemma2SelfAttention` (L230), `T5Gemma2MergedAttention` (L236), `sliding_window_mask_function` (L331), `T5Gemma2EncoderLayer` (L350), `T5Gemma2DecoderLayer` (L354) … 12 more top-level declarations. |
| [`tests/models/t5gemma2/__init__.py`](../../../../OSS/transformers/tests/models/t5gemma2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/t5gemma2/test_modeling_t5gemma2.py`#L58](../../../../OSS/transformers/tests/models/t5gemma2/test_modeling_t5gemma2.py#L58) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `T5Gemma2ModelTester` (L58), `T5Gemma2ModelTest` (L683), `T5Gemma2IntegrationTest` (L1045). |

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
