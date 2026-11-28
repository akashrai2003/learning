# Glm4V Moe model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm4v_moe.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/glm4v_moe.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Glm4vMoe` (L21), `Overview` (L23), `Support Model` (L44), `Glm4vMoeConfig` (L53), `Glm4vMoeVisionConfig` (L57), `Glm4vMoeTextConfig` (L61). |
| [`src/transformers/models/glm4v_moe/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm4v_moe/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm4v_moe/configuration_glm4v_moe.py`#L29](../../../../OSS/transformers/src/transformers/models/glm4v_moe/configuration_glm4v_moe.py#L29) | n_group (`int`, *optional*, defaults to 1):
    Number of groups for routed experts.
first_k_dense_replace (`int`, *optional*, defaults to 1):
    Number of dense layers in shallow layers(embed->dense->dense->...->dense-; key declarations: Glm4vMoeTextConfig, Glm4vMoeVisionConfig, Glm4vMoeConfig **Declarations:** `Glm4vMoeTextConfig` (L29), `Glm4vMoeVisionConfig` (L120), `Glm4vMoeConfig` (L165). |
| [`src/transformers/models/glm4v_moe/convert_glm4v_moe_mgt_weights_to_hf.py`#L27](../../../../OSS/transformers/src/transformers/models/glm4v_moe/convert_glm4v_moe_mgt_weights_to_hf.py#L27) | Python implementation/support module; key declarations: UnpicklerWrapper, dict_access_multi, merge_qkv, merge_glu, merge_glu_vit, split_glu, find_expert_weight, merge_tensors **Declarations:** `UnpicklerWrapper` (L27), `dict_access_multi` (L41), `merge_qkv` (L47), `merge_glu` (L91), `merge_glu_vit` (L99), `split_glu` (L107), `find_expert_weight` (L117), `merge_tensors` (L138), `save_sharded_model` (L156), `merge_tp_weights` (L235), `parse_args` (L745). |
| [`src/transformers/models/glm4v_moe/modeling_glm4v_moe.py`#L60](../../../../OSS/transformers/src/transformers/models/glm4v_moe/modeling_glm4v_moe.py#L60) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: Glm4vMoeTextRotaryEmbedding, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb, Glm4vMoeTextAttention, Glm4vMoeTextTopkRouter, Glm4vMoeTextExperts **Declarations:** `Glm4vMoeTextRotaryEmbedding` (L60), `repeat_kv` (L120), `eager_attention_forward` (L132), `rotate_half` (L157), `apply_rotary_pos_emb` (L164), `Glm4vMoeTextAttention` (L200), `Glm4vMoeTextTopkRouter` (L271), `Glm4vMoeTextExperts` (L313), `Glm4vMoeTextMoE` (L352), `Glm4vMoeTextMLP` (L376), `Glm4vMoeTextRMSNorm` (L393), `Glm4vMoeTextDecoderLayer` (L413) … 12 more top-level declarations. |
| [`src/transformers/models/glm4v_moe/modular_glm4v_moe.py`#L66](../../../../OSS/transformers/src/transformers/models/glm4v_moe/modular_glm4v_moe.py#L66) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Glm4vMoeTextConfig` (L66), `Glm4vMoeConfig` (L112), `Glm4vMoeTextRotaryEmbedding` (L140), `Glm4vMoeTextAttention` (L149), `Glm4vMoeTextTopkRouter` (L200), `Glm4vMoeTextExperts` (L204), `Glm4vMoeTextMoE` (L208), `Glm4vMoeTextMLP` (L219), `Glm4vMoeTextDecoderLayer` (L223), `Glm4vMoePreTrainedModel` (L227), `Glm4vMoeVisionRotaryEmbedding` (L235), `Glm4vMoeVisionModel` (L240) … 3 more top-level declarations. |
| [`tests/models/glm4v_moe/__init__.py`](../../../../OSS/transformers/tests/models/glm4v_moe/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm4v_moe/test_modeling_glm4v_moe.py`#L55](../../../../OSS/transformers/tests/models/glm4v_moe/test_modeling_glm4v_moe.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm4vMoeVisionText2TextModelTester` (L55), `Glm4vMoeModelTest` (L191), `Glm4vMoeIntegrationTest` (L219). |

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
