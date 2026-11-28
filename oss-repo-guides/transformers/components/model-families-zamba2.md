# Zamba2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/zamba2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/zamba2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Zamba2` (L18), `Model details` (L29), `Quick start` (L35), `Prerequisites` (L37), `Inference` (L45), `Notes` (L61). |
| [`src/transformers/models/zamba2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/zamba2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/zamba2/configuration_zamba2.py`#L26](../../../../OSS/transformers/src/transformers/models/zamba2/configuration_zamba2.py#L26) | mamba_ngroups (`int`, *optional*, defaults to 1):
    Number of groups for the evolution matrices of mamba 2.
n_mamba_heads (`int`, *optional*, defaults to 8):
    Number of heads for the evolution matrices of mamba 2.
u; key declarations: Zamba2Config **Declarations:** `Zamba2Config` (L26). |
| [`src/transformers/models/zamba2/modeling_zamba2.py`#L51](../../../../OSS/transformers/src/transformers/models/zamba2/modeling_zamba2.py#L51) | Rotates half the hidden dims of the input.; key declarations: Zamba2RMSNormGated, Zamba2RMSNorm, Zamba2RotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Zamba2Attention **Declarations:** `Zamba2RMSNormGated` (L51), `Zamba2RMSNorm` (L72), `Zamba2RotaryEmbedding` (L92), `rotate_half` (L138), `apply_rotary_pos_emb` (L146), `repeat_kv` (L171), `eager_attention_forward` (L183), `Zamba2Attention` (L209), `causal_conv1d_update` (L332), `causal_conv1d_fn` (L352), `causal_conv1d_forward` (L375), `apply_mask_to_padding_states` (L427) … 12 more top-level declarations. |
| [`src/transformers/models/zamba2/modular_zamba2.py`#L53](../../../../OSS/transformers/src/transformers/models/zamba2/modular_zamba2.py#L53) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Zamba2RMSNormGated` (L53), `Zamba2RMSNorm` (L57), `Zamba2RotaryEmbedding` (L61), `Zamba2Attention` (L65), `Zamba2MambaMixer` (L175), `Zamba2MLP` (L226), `Zamba2AttentionDecoderLayer` (L268), `Zamba2MambaDecoderLayer` (L321), `Zamba2HybridLayer` (L328), `Zamba2PreTrainedModel` (L393), `Zamba2Model` (L423), `Zamba2ForCausalLM` (L569) … 1 more top-level declarations. |
| [`tests/models/zamba2/__init__.py`](../../../../OSS/transformers/tests/models/zamba2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/zamba2/test_modeling_zamba2.py`#L46](../../../../OSS/transformers/tests/models/zamba2/test_modeling_zamba2.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Zamba2ModelTester` (L46), `Zamba2ModelTest` (L315), `Zamba2ModelIntegrationTest` (L552). |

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
