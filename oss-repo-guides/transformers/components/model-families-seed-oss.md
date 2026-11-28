# Seed Oss model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/seed_oss.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/seed_oss.md#L26) | Copyright 2025 Bytedance-Seed Ltd and the HuggingFace Inc. team. All rights reserved. **Headings:** `SeedOss` (L26), `SeedOssConfig` (L67), `SeedOssModel` (L71), `SeedOssForCausalLM` (L76), `SeedOssForSequenceClassification` (L81), `SeedOssForTokenClassification` (L86). |
| [`src/transformers/models/seed_oss/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/seed_oss/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/seed_oss/configuration_seed_oss.py`#L25](../../../../OSS/transformers/src/transformers/models/seed_oss/configuration_seed_oss.py#L25) | SeedOss model configuration; key declarations: SeedOssConfig **Declarations:** `SeedOssConfig` (L25). |
| [`src/transformers/models/seed_oss/modeling_seed_oss.py`#L49](../../../../OSS/transformers/src/transformers/models/seed_oss/modeling_seed_oss.py#L49) | Rotates half the hidden dims of the input.; key declarations: SeedOssRMSNorm, SeedOssMLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, SeedOssAttention, SeedOssDecoderLayer **Declarations:** `SeedOssRMSNorm` (L49), `SeedOssMLP` (L69), `rotate_half` (L87), `apply_rotary_pos_emb` (L95), `repeat_kv` (L120), `eager_attention_forward` (L132), `SeedOssAttention` (L157), `SeedOssDecoderLayer` (L229), `SeedOssPreTrainedModel` (L274), `SeedOssRotaryEmbedding` (L291), `SeedOssModel` (L338), `SeedOssForCausalLM` (L413) … 3 more top-level declarations. |
| [`src/transformers/models/seed_oss/modular_seed_oss.py`#L48](../../../../OSS/transformers/src/transformers/models/seed_oss/modular_seed_oss.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SeedOssRMSNorm` (L48), `SeedOssMLP` (L52), `SeedOssAttention` (L70), `SeedOssDecoderLayer` (L142), `SeedOssPreTrainedModel` (L146), `SeedOssModel` (L150), `SeedOssForCausalLM` (L154), `SeedOssForSequenceClassification` (L179), `SeedOssForTokenClassification` (L183), `SeedOssForQuestionAnswering` (L187). |
| [`tests/models/seed_oss/__init__.py`](../../../../OSS/transformers/tests/models/seed_oss/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/seed_oss/test_modeling_seed_oss.py`#L42](../../../../OSS/transformers/tests/models/seed_oss/test_modeling_seed_oss.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SeedOssModelTester` (L42), `SeedOssModelTest` (L57), `SeedOssIntegrationTest` (L64). |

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
