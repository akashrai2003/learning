# Openai Privacy Filter model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/openai_privacy_filter.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/openai_privacy_filter.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `OpenAI Privacy Filter` (L19), `Resources` (L85), `OpenAIPrivacyFilterConfig` (L89), `OpenAIPrivacyFilterModel` (L93), `OpenAIPrivacyFilterForTokenClassification` (L98). |
| [`src/transformers/models/openai_privacy_filter/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/openai_privacy_filter/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/openai_privacy_filter/configuration_openai_privacy_filter.py`#L48](../../../../OSS/transformers/src/transformers/models/openai_privacy_filter/configuration_openai_privacy_filter.py#L48) | swiglu_alpha (`float`, *optional*, defaults to 1.702):
    Sigmoid gain of the clamped SwiGLU the experts apply.
swiglu_limit (`float`, *optional*, defaults to 7.0):
    Clamp applied to the gate (above) and the up proje; key declarations: OpenAIPrivacyFilterConfig **Declarations:** `OpenAIPrivacyFilterConfig` (L48). |
| [`src/transformers/models/openai_privacy_filter/convert_openai_privacy_filter_weights_to_hf.py`#L53](../../../../OSS/transformers/src/transformers/models/openai_privacy_filter/convert_openai_privacy_filter_weights_to_hf.py#L53) | Returns list of utf-8 byte and a mapping to unicode strings. We specifically avoids mapping to whitespace/control
characters the bpe code barfs on.

The reversible bpe codes work on unicode strings. This means you need a; key declarations: convert_old_keys_to_new_keys, bytes_to_unicode, get_o200k_harmony_special_tokens, OpenAIPrivacyFilterConverter, build_config, split_qkv_tensor, convert_state_dict, write_tokenizer **Declarations:** `convert_old_keys_to_new_keys` (L53), `bytes_to_unicode` (L67), `get_o200k_harmony_special_tokens` (L91), `OpenAIPrivacyFilterConverter` (L112), `build_config` (L152), `split_qkv_tensor` (L194), `convert_state_dict` (L205), `write_tokenizer` (L235), `write_model` (L240), `main` (L271). |
| [`src/transformers/models/openai_privacy_filter/modeling_openai_privacy_filter.py`#L42](../../../../OSS/transformers/src/transformers/models/openai_privacy_filter/modeling_openai_privacy_filter.py#L42) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: OpenAIPrivacyFilterRMSNorm, OpenAIPrivacyFilterRotaryEmbedding, repeat_kv, apply_rotary_pos_emb, _apply_rotary_emb, eager_attention_forward, OpenAIPrivacyFilterAttention, OpenAIPrivacyFilterExperts **Declarations:** `OpenAIPrivacyFilterRMSNorm` (L42), `OpenAIPrivacyFilterRotaryEmbedding` (L62), `repeat_kv` (L108), `apply_rotary_pos_emb` (L121), `_apply_rotary_emb` (L129), `eager_attention_forward` (L141), `OpenAIPrivacyFilterAttention` (L173), `OpenAIPrivacyFilterExperts` (L244), `OpenAIPrivacyFilterTopKRouter` (L301), `OpenAIPrivacyFilterMLP` (L322), `OpenAIPrivacyFilterEncoderLayer` (L342), `OpenAIPrivacyFilterPreTrainedModel` (L380) … 2 more top-level declarations. |
| [`src/transformers/models/openai_privacy_filter/modular_openai_privacy_filter.py`#L73](../../../../OSS/transformers/src/transformers/models/openai_privacy_filter/modular_openai_privacy_filter.py#L73) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `OpenAIPrivacyFilterConfig` (L73), `OpenAIPrivacyFilterRMSNorm` (L115), `OpenAIPrivacyFilterRotaryEmbedding` (L119), `_apply_rotary_emb` (L123), `eager_attention_forward` (L135), `OpenAIPrivacyFilterAttention` (L166), `OpenAIPrivacyFilterExperts` (L220), `OpenAIPrivacyFilterTopKRouter` (L265), `OpenAIPrivacyFilterMLP` (L278), `OpenAIPrivacyFilterEncoderLayer` (L298), `OpenAIPrivacyFilterPreTrainedModel` (L330), `OpenAIPrivacyFilterModel` (L356) … 1 more top-level declarations. |
| [`tests/models/openai_privacy_filter/__init__.py`](../../../../OSS/transformers/tests/models/openai_privacy_filter/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/openai_privacy_filter/test_modeling_openai_privacy_filter.py`#L54](../../../../OSS/transformers/tests/models/openai_privacy_filter/test_modeling_openai_privacy_filter.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OpenAIPrivacyFilterModelTester` (L54), `OpenAIPrivacyFilterModelTest` (L155), `OpenAIPrivacyFilterModelIntegrationTest` (L202). |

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
