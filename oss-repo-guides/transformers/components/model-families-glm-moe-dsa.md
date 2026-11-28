# Glm Moe Dsa model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm_moe_dsa.md`#L28](../../../../OSS/transformers/docs/source/en/model_doc/glm_moe_dsa.md#L28) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `GLM-5, GLM-5.1, GLM-5.2, GLM-5.3` (L28), `Overview` (L30), `GLM-5.3` (L34), `GLM-5.2` (L44), `GLM-5.1` (L59), `GLM-5` (L70). |
| [`src/transformers/models/glm_moe_dsa/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm_moe_dsa/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm_moe_dsa/configuration_glm_moe_dsa.py`#L29](../../../../OSS/transformers/src/transformers/models/glm_moe_dsa/configuration_glm_moe_dsa.py#L29) | n_group (`int`, *optional*, defaults to 1):
    Number of groups for routed experts.
mlp_layer_types (`list`, *optional*):
    MLP type pattern for each layer (`"dense"` or `"sparse"`). Defaults to 3 dense + rest sparse.; key declarations: GlmMoeDsaConfig **Declarations:** `GlmMoeDsaConfig` (L29). |
| [`src/transformers/models/glm_moe_dsa/modeling_glm_moe_dsa.py`#L47](../../../../OSS/transformers/src/transformers/models/glm_moe_dsa/modeling_glm_moe_dsa.py#L47) | Applies interleaved Rotary Position Embedding to the query and key tensors.

DeepSeek lays the rotary dimensions out in interleaved pairs `(x0, x1), (x2, x3), ...`, each rotated by a
single frequency. We compute that rot; key declarations: GlmMoeDsaRMSNorm, GlmMoeDsaRotaryEmbedding, apply_rotary_pos_emb_interleave, GlmMoeDsaIndexer, repeat_kv, eager_attention_forward, GlmMoeDsaAttention, GlmMoeDsaMLP **Declarations:** `GlmMoeDsaRMSNorm` (L47), `GlmMoeDsaRotaryEmbedding` (L67), `apply_rotary_pos_emb_interleave` (L113), `GlmMoeDsaIndexer` (L152), `repeat_kv` (L245), `eager_attention_forward` (L257), `GlmMoeDsaAttention` (L282), `GlmMoeDsaMLP` (L439), `GlmMoeDsaTopkRouter` (L455), `GlmMoeDsaExperts` (L497), `GlmMoeDsaMoE` (L536), `GlmMoeDsaDecoderLayer` (L560) … 3 more top-level declarations. |
| [`src/transformers/models/glm_moe_dsa/modular_glm_moe_dsa.py`#L51](../../../../OSS/transformers/src/transformers/models/glm_moe_dsa/modular_glm_moe_dsa.py#L51) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GlmMoeDsaConfig` (L51), `GlmMoeDsaRMSNorm` (L126), `GlmMoeDsaRotaryEmbedding` (L130), `GlmMoeDsaIndexer` (L134), `GlmMoeDsaAttention` (L197), `GlmMoeDsaDecoderLayer` (L297), `GlmMoeDsaPreTrainedModel` (L332), `GlmMoeDsaModel` (L336), `GlmMoeDsaForCausalLM` (L397). |
| [`tests/models/glm_moe_dsa/__init__.py`](../../../../OSS/transformers/tests/models/glm_moe_dsa/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm_moe_dsa/test_modeling_glm_moe_dsa.py`#L48](../../../../OSS/transformers/tests/models/glm_moe_dsa/test_modeling_glm_moe_dsa.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GlmMoeDsaModelTester` (L48), `GlmMoeDsaModelTest` (L67), `GlmMoeDsaIntegrationTest` (L149). |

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
