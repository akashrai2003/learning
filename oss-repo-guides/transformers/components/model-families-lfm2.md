# Lfm2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lfm2.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/lfm2.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LFM2` (L19), `Overview` (L21), `Architecture` (L27), `Example` (L33), `Load model and tokenizer` (L41), `Generate answer` (L50). |
| [`src/transformers/models/lfm2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lfm2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lfm2/configuration_lfm2.py`#L25](../../../../OSS/transformers/src/transformers/models/lfm2/configuration_lfm2.py#L25) | conv_bias (`bool`, *optional*, defaults to `False`):
    Whether to use bias in the conv layers.
conv_L_cache (`int`, *optional*, defaults to 3):
    L_cache dim in the conv layers.
block_multiple_of (`int`, *optional*, ; key declarations: Lfm2Config **Declarations:** `Lfm2Config` (L25). |
| [`src/transformers/models/lfm2/modeling_lfm2.py`#L45](../../../../OSS/transformers/src/transformers/models/lfm2/modeling_lfm2.py#L45) | Rotates half the hidden dims of the input.; key declarations: Lfm2RMSNorm, Lfm2RotaryEmbedding, Lfm2MLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Lfm2Attention **Declarations:** `Lfm2RMSNorm` (L45), `Lfm2RotaryEmbedding` (L65), `Lfm2MLP` (L111), `rotate_half` (L131), `apply_rotary_pos_emb` (L139), `repeat_kv` (L164), `eager_attention_forward` (L176), `Lfm2Attention` (L202), `apply_mask_to_padding_states` (L261), `causal_conv1d_update` (L274), `causal_conv1d_fn` (L294), `causal_conv1d_forward` (L317) … 5 more top-level declarations. |
| [`src/transformers/models/lfm2/modular_lfm2.py`#L50](../../../../OSS/transformers/src/transformers/models/lfm2/modular_lfm2.py#L50) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Lfm2RMSNorm` (L50), `Lfm2RotaryEmbedding` (L54), `Lfm2MLP` (L58), `Lfm2Attention` (L78), `Lfm2ShortConv` (L132), `Lfm2DecoderLayer` (L179), `Lfm2PreTrainedModel` (L225), `Lfm2Model` (L229), `Lfm2ForCausalLM` (L295). |
| [`tests/models/lfm2/__init__.py`](../../../../OSS/transformers/tests/models/lfm2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lfm2/test_modeling_lfm2.py`#L35](../../../../OSS/transformers/tests/models/lfm2/test_modeling_lfm2.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Lfm2ModelTester` (L35), `Lfm2ModelTest` (L45), `Lfm2IntegrationTest` (L98). |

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
