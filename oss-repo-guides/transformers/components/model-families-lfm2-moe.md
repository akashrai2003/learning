# Lfm2 Moe model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lfm2_moe.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/lfm2_moe.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Lfm2Moe` (L20), `Overview` (L22), `Example` (L28), `Load model and tokenizer` (L36), `attn_implementation="flash_attention_2" <- uncomment on compatible GPU` (L42), `Generate answer` (L46). |
| [`src/transformers/models/lfm2_moe/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lfm2_moe/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lfm2_moe/configuration_lfm2_moe.py`#L24](../../../../OSS/transformers/src/transformers/models/lfm2_moe/configuration_lfm2_moe.py#L24) | conv_bias (`bool`, *optional*, defaults to `False`):
    Whether to use bias in the conv layers.
conv_L_cache (`int`, *optional*, defaults to 3):
    L_cache dim in the conv layers.
num_dense_layers (`int`, *optional*, d; key declarations: Lfm2MoeConfig **Declarations:** `Lfm2MoeConfig` (L24). |
| [`src/transformers/models/lfm2_moe/modeling_lfm2_moe.py`#L52](../../../../OSS/transformers/src/transformers/models/lfm2_moe/modeling_lfm2_moe.py#L52) | Collection of expert weights stored as 3D tensors.; key declarations: Lfm2MoeRMSNorm, Lfm2MoeRotaryEmbedding, Lfm2MoeMLP, Lfm2MoeExperts, Lfm2MoeTopKRouter, Lfm2MoeSparseMoeBlock, rotate_half, apply_rotary_pos_emb **Declarations:** `Lfm2MoeRMSNorm` (L52), `Lfm2MoeRotaryEmbedding` (L72), `Lfm2MoeMLP` (L118), `Lfm2MoeExperts` (L132), `Lfm2MoeTopKRouter` (L171), `Lfm2MoeSparseMoeBlock` (L198), `rotate_half` (L216), `apply_rotary_pos_emb` (L224), `repeat_kv` (L249), `eager_attention_forward` (L261), `Lfm2MoeAttention` (L287), `apply_mask_to_padding_states` (L346) … 8 more top-level declarations. |
| [`src/transformers/models/lfm2_moe/modular_lfm2_moe.py`#L46](../../../../OSS/transformers/src/transformers/models/lfm2_moe/modular_lfm2_moe.py#L46) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Lfm2MoeRMSNorm` (L46), `Lfm2MoeRotaryEmbedding` (L50), `Lfm2MoeMLP` (L54), `Lfm2MoeExperts` (L64), `Lfm2MoeTopKRouter` (L70), `Lfm2MoeSparseMoeBlock` (L92), `Lfm2MoeAttention` (L108), `Lfm2MoeShortConv` (L112), `Lfm2MoeDecoderLayer` (L116), `Lfm2MoePreTrainedModel` (L126), `Lfm2MoeModel` (L145), `Lfm2MoeForCausalLM` (L213). |
| [`tests/models/lfm2_moe/__init__.py`](../../../../OSS/transformers/tests/models/lfm2_moe/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lfm2_moe/test_modeling_lfm2_moe.py`#L38](../../../../OSS/transformers/tests/models/lfm2_moe/test_modeling_lfm2_moe.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Lfm2MoeModelTester` (L38), `Lfm2MoeModelTest` (L52), `Lfm2MoeIntegrationTest` (L115). |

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
