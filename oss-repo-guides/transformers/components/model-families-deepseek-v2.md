# Deepseek V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deepseek_v2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/deepseek_v2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DeepSeek-V2` (L18), `Overview` (L20), `Usage tips` (L30), `DeepseekV2Config` (L34), `DeepseekV2Model` (L38), `DeepseekV2ForCausalLM` (L43). |
| [`src/transformers/models/deepseek_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deepseek_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deepseek_v2/configuration_deepseek_v2.py`#L30](../../../../OSS/transformers/src/transformers/models/deepseek_v2/configuration_deepseek_v2.py#L30) | first_k_dense_replace (`int`, *optional*, defaults to 0):
    Number of dense layers in the shallow layers before switching to MoE layers.
n_group (`int`, *optional*):
    Number of groups for routed experts.
topk_method; key declarations: DeepseekV2Config **Declarations:** `DeepseekV2Config` (L30). |
| [`src/transformers/models/deepseek_v2/modeling_deepseek_v2.py`#L46](../../../../OSS/transformers/src/transformers/models/deepseek_v2/modeling_deepseek_v2.py#L46) | Collection of expert weights stored as 3D tensors.; key declarations: DeepseekV2Experts, DeepseekV2TopkRouter, DeepseekV2Moe, DeepseekV2MLP, DeepseekV2RMSNorm, DeepseekV2RotaryEmbedding, repeat_kv, eager_attention_forward **Declarations:** `DeepseekV2Experts` (L46), `DeepseekV2TopkRouter` (L85), `DeepseekV2Moe` (L119), `DeepseekV2MLP` (L139), `DeepseekV2RMSNorm` (L156), `DeepseekV2RotaryEmbedding` (L176), `repeat_kv` (L221), `eager_attention_forward` (L233), `apply_rotary_emb` (L258), `DeepseekV2Attention` (L274), `DeepseekV2DecoderLayer` (L406), `DeepseekV2PreTrainedModel` (L451) … 3 more top-level declarations. |
| [`src/transformers/models/deepseek_v2/modular_deepseek_v2.py`#L51](../../../../OSS/transformers/src/transformers/models/deepseek_v2/modular_deepseek_v2.py#L51) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DeepseekV2Config` (L51), `apply_rotary_emb` (L139), `DeepseekV2Experts` (L155), `DeepseekV2TopkRouter` (L159), `DeepseekV2Moe` (L191), `DeepseekV2MLP` (L211), `DeepseekV2RMSNorm` (L218), `DeepseekV2RotaryEmbedding` (L222), `DeepseekV2Attention` (L232), `DeepseekV2DecoderLayer` (L364), `DeepseekV2PreTrainedModel` (L375), `DeepseekV2Model` (L392) … 2 more top-level declarations. |
| [`tests/models/deepseek_v2/__init__.py`](../../../../OSS/transformers/tests/models/deepseek_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deepseek_v2/test_modeling_deepseek_v2.py`#L43](../../../../OSS/transformers/tests/models/deepseek_v2/test_modeling_deepseek_v2.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekV2ModelTester` (L43), `DeepseekV2ModelTest` (L57), `DeepseekV2IntegrationTest` (L139), `DeepseekV2AttentionScalingTest` (L215). |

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
