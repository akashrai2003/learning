# Gpt Oss model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gpt_oss.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/gpt_oss.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GptOss` (L25), `Notes` (L69), `GptOssConfig` (L74), `GptOssModel` (L78), `GptOssForCausalLM` (L83), `GptOssForSequenceClassification` (L88). |
| [`src/transformers/models/gpt_oss/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gpt_oss/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gpt_oss/configuration_gpt_oss.py`#L24](../../../../OSS/transformers/src/transformers/models/gpt_oss/configuration_gpt_oss.py#L24) | openai model configuration; key declarations: GptOssConfig **Declarations:** `GptOssConfig` (L24). |
| [`src/transformers/models/gpt_oss/convert_gpt_oss_weights_to_hf.py`#L59](../../../../OSS/transformers/src/transformers/models/gpt_oss/convert_gpt_oss_weights_to_hf.py#L59) | This function should be applied only once, on the concatenated keys to efficiently rename using
the key mappings.; key declarations: convert_old_keys_to_new_keys, convert_moe_packed_tensors, write_model, save_sharded_model, create_safetensors_index, bytes_to_unicode, GptOssConverter, write_tokenizer **Declarations:** `convert_old_keys_to_new_keys` (L59), `convert_moe_packed_tensors` (L97), `write_model` (L145), `save_sharded_model` (L297), `create_safetensors_index` (L327), `bytes_to_unicode` (L335), `GptOssConverter` (L359), `write_tokenizer` (L435), `main` (L791). |
| [`src/transformers/models/gpt_oss/modeling_gpt_oss.py`#L47](../../../../OSS/transformers/src/transformers/models/gpt_oss/modeling_gpt_oss.py#L47) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: GptOssRMSNorm, GptOssExperts, GptOssTopKRouter, GptOssMLP, GptOssRotaryEmbedding, repeat_kv, _apply_rotary_emb, apply_rotary_pos_emb **Declarations:** `GptOssRMSNorm` (L47), `GptOssExperts` (L68), `GptOssTopKRouter` (L116), `GptOssMLP` (L133), `GptOssRotaryEmbedding` (L148), `repeat_kv` (L194), `_apply_rotary_emb` (L206), `apply_rotary_pos_emb` (L218), `eager_attention_forward` (L226), `GptOssAttention` (L258), `GptOssDecoderLayer` (L330), `GptOssPreTrainedModel` (L373) … 5 more top-level declarations. |
| [`src/transformers/models/gpt_oss/modular_gpt_oss.py`#L57](../../../../OSS/transformers/src/transformers/models/gpt_oss/modular_gpt_oss.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GptOssRMSNorm` (L57), `GptOssExperts` (L62), `GptOssTopKRouter` (L110), `GptOssMLP` (L127), `GptOssRotaryEmbedding` (L142), `_apply_rotary_emb` (L153), `apply_rotary_pos_emb` (L165), `eager_attention_forward` (L173), `GptOssAttention` (L204), `GptOssDecoderLayer` (L265), `GptOssPreTrainedModel` (L307), `GptOssModel` (L337) … 3 more top-level declarations. |
| [`tests/models/gpt_oss/__init__.py`](../../../../OSS/transformers/tests/models/gpt_oss/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gpt_oss/test_modeling_gpt_oss.py`#L84](../../../../OSS/transformers/tests/models/gpt_oss/test_modeling_gpt_oss.py#L84) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GptOssModelTester` (L84), `GptOssModelTest` (L90), `distributed_worker` (L197), `GptOssIntegrationTest` (L288). |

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
