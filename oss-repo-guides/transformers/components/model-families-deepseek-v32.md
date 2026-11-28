# Deepseek V32 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deepseek_v32.md`#L30](../../../../OSS/transformers/docs/source/en/model_doc/deepseek_v32.md#L30) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `DeepSeek-V3.2` (L30), `Overview` (L32), `DeepSeek Sparse Attention (DSA)` (L42), `Usage examples` (L56), `DeepseekV32Config` (L84), `DeepseekV32PreTrainedModel` (L88). |
| [`src/transformers/models/deepseek_v32/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deepseek_v32/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deepseek_v32/configuration_deepseek_v32.py`#L28](../../../../OSS/transformers/src/transformers/models/deepseek_v32/configuration_deepseek_v32.py#L28) | n_group (`int`, *optional*, defaults to 1):
    Number of groups for routed experts.
mlp_layer_types (`list`, *optional*):
    MLP type pattern for each layer (`"dense"` or `"sparse"`). Defaults to 3 dense + rest sparse.; key declarations: DeepseekV32Config **Declarations:** `DeepseekV32Config` (L28). |
| [`src/transformers/models/deepseek_v32/modeling_deepseek_v32.py`#L47](../../../../OSS/transformers/src/transformers/models/deepseek_v32/modeling_deepseek_v32.py#L47) | Rotates half the hidden dims of the input.; key declarations: DeepseekV32RMSNorm, DeepseekV32RotaryEmbedding, rotate_half, apply_rotary_pos_emb, DeepseekV32Indexer, repeat_kv, eager_attention_forward, apply_rotary_pos_emb_interleave **Declarations:** `DeepseekV32RMSNorm` (L47), `DeepseekV32RotaryEmbedding` (L67), `rotate_half` (L113), `apply_rotary_pos_emb` (L121), `DeepseekV32Indexer` (L146), `repeat_kv` (L244), `eager_attention_forward` (L256), `apply_rotary_pos_emb_interleave` (L281), `DeepseekV32Attention` (L320), `DeepseekV32MLP` (L466), `DeepseekV32TopkRouter` (L482), `DeepseekV32Experts` (L524) … 5 more top-level declarations. |
| [`src/transformers/models/deepseek_v32/modular_deepseek_v32.py`#L61](../../../../OSS/transformers/src/transformers/models/deepseek_v32/modular_deepseek_v32.py#L61) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DeepseekV32Config` (L61), `DeepseekV32RMSNorm` (L164), `DeepseekV32RotaryEmbedding` (L168), `DeepseekV32Indexer` (L172), `DeepseekV32Attention` (L270), `DeepseekV32DecoderLayer` (L359), `DeepseekV32PreTrainedModel` (L363), `DeepseekV32Model` (L372), `DeepseekV32ForCausalLM` (L431). |
| [`tests/models/deepseek_v32/__init__.py`](../../../../OSS/transformers/tests/models/deepseek_v32/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deepseek_v32/test_modeling_deepseek_v32.py`#L109](../../../../OSS/transformers/tests/models/deepseek_v32/test_modeling_deepseek_v32.py#L109) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekV32ModelTester` (L109), `DeepseekV32ModelTest` (L127), `DeepseekV32IntegrationTest` (L221). |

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
