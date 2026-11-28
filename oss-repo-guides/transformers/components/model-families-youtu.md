# Youtu model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/youtu.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/youtu.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Youtu-LLM` (L18), `Overview` (L20), `Usage tips` (L27), `1. Configure Model` (L37), `2. Initialize Tokenizer and Model` (L40), `3. Construct Dialogue Input` (L47). |
| [`src/transformers/models/youtu/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/youtu/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/youtu/configuration_youtu.py`#L36](../../../../OSS/transformers/src/transformers/models/youtu/configuration_youtu.py#L36) | rope_interleave (`bool`, *optional*, defaults to `True`):
    Whether to interleave the rotary position embeddings.
embedding_initializer_range (`float`, *optional*):
    The standard deviation of the truncated_normal_in; key declarations: YoutuConfig **Declarations:** `YoutuConfig` (L36). |
| [`src/transformers/models/youtu/modeling_youtu.py`#L52](../../../../OSS/transformers/src/transformers/models/youtu/modeling_youtu.py#L52) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: YoutuRMSNorm, YoutuRotaryEmbedding, YoutuMLP, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb, apply_rotary_pos_emb_interleave **Declarations:** `YoutuRMSNorm` (L52), `YoutuRotaryEmbedding` (L72), `YoutuMLP` (L118), `repeat_kv` (L134), `eager_attention_forward` (L146), `rotate_half` (L171), `apply_rotary_pos_emb` (L179), `apply_rotary_pos_emb_interleave` (L204), `YoutuAttention` (L243), `YoutuDecoderLayer` (L380), `YoutuPreTrainedModel` (L425), `YoutuModel` (L452) … 1 more top-level declarations. |
| [`src/transformers/models/youtu/modular_youtu.py`#L45](../../../../OSS/transformers/src/transformers/models/youtu/modular_youtu.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `YoutuConfig` (L45), `YoutuRMSNorm` (L108), `YoutuRotaryEmbedding` (L112), `YoutuMLP` (L116), `YoutuAttention` (L120), `YoutuDecoderLayer` (L124), `YoutuPreTrainedModel` (L128), `YoutuModel` (L139), `YoutuForCausalLM` (L143). |
| [`tests/models/youtu/__init__.py`](../../../../OSS/transformers/tests/models/youtu/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/youtu/test_modeling_youtu.py`#L45](../../../../OSS/transformers/tests/models/youtu/test_modeling_youtu.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `YoutuModelTester` (L45), `YoutuModelTest` (L59), `YoutuIntegrationTest` (L68). |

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
