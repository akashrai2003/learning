# Cohere2 Moe model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/cohere2_moe.md`#L16](../../../../OSS/transformers/docs/source/en/model_doc/cohere2_moe.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Cohere2 MoE` (L16), `Cohere2MoeConfig` (L20), `Cohere2MoeModel` (L24), `Cohere2MoeForCausalLM` (L29). |
| [`src/transformers/models/cohere2_moe/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/cohere2_moe/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/cohere2_moe/configuration_cohere2_moe.py`#L24](../../../../OSS/transformers/src/transformers/models/cohere2_moe/configuration_cohere2_moe.py#L24) | logit_scale (`float`, *optional*, defaults to 0.0625):
    The scaling factor for the output logits.
rope_theta (`float`, *optional*, defaults to 10000.0):
    The base period of the RoPE embeddings.
rope_scaling (`dict`; key declarations: Cohere2MoeConfig **Declarations:** `Cohere2MoeConfig` (L24). |
| [`src/transformers/models/cohere2_moe/modeling_cohere2_moe.py`#L48](../../../../OSS/transformers/src/transformers/models/cohere2_moe/modeling_cohere2_moe.py#L48) | Collection of expert weights stored as 3D tensors.; key declarations: Cohere2MoeRMSNorm, Cohere2MoeLayerNorm, Cohere2MoeMLP, Cohere2MoeExperts, Cohere2MoeTopKRouter, Cohere2MoeSparseMoeBlock, repeat_kv, eager_attention_forward **Declarations:** `Cohere2MoeRMSNorm` (L48), `Cohere2MoeLayerNorm` (L68), `Cohere2MoeMLP` (L85), `Cohere2MoeExperts` (L102), `Cohere2MoeTopKRouter` (L141), `Cohere2MoeSparseMoeBlock` (L168), `repeat_kv` (L200), `eager_attention_forward` (L212), `rotate_half` (L237), `apply_rotary_pos_emb` (L245), `Cohere2MoeAttention` (L273), `Cohere2MoeDecoderLayer` (L347) … 4 more top-level declarations. |
| [`src/transformers/models/cohere2_moe/modular_cohere2_moe.py`#L49](../../../../OSS/transformers/src/transformers/models/cohere2_moe/modular_cohere2_moe.py#L49) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Cohere2MoeRMSNorm` (L49), `Cohere2MoeLayerNorm` (L53), `Cohere2MoeMLP` (L57), `Cohere2MoeExperts` (L63), `Cohere2MoeTopKRouter` (L69), `Cohere2MoeSparseMoeBlock` (L96), `Cohere2MoeAttention` (L128), `Cohere2MoeDecoderLayer` (L179), `Cohere2MoeRotaryEmbedding` (L194), `Cohere2MoePreTrainedModel` (L198), `Cohere2MoeModel` (L215), `Cohere2MoeForCausalLM` (L283). |
| [`tests/models/cohere2_moe/__init__.py`](../../../../OSS/transformers/tests/models/cohere2_moe/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/cohere2_moe/test_modeling_cohere2_moe.py`#L50](../../../../OSS/transformers/tests/models/cohere2_moe/test_modeling_cohere2_moe.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cohere2MoeModelTester` (L50), `Cohere2MoeModelTest` (L67), `Cohere2MoeIntegrationTest` (L77). |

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
