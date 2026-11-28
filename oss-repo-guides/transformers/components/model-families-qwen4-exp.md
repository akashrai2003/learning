# Qwen4 Exp model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen4_exp.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/qwen4_exp.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen4-Exp` (L18), `Usage tips` (L28), `Qwen4ExpConfig` (L41), `Qwen4ExpTextConfig` (L45), `Qwen4ExpVisionConfig` (L49), `Qwen4ExpVisionModel` (L53). |
| [`src/transformers/models/qwen4_exp/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen4_exp/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen4_exp/configuration_qwen4_exp.py`#L29](../../../../OSS/transformers/src/transformers/models/qwen4_exp/configuration_qwen4_exp.py#L29) | linear_conv_kernel_dim (`int`, *optional*, defaults to 4):
    Kernel size of the convolution used in linear attention layers.
linear_key_head_dim (`int`, *optional*, defaults to 128):
    Dimension of each key head in l; key declarations: Qwen4ExpTextConfig, Qwen4ExpVisionConfig, Qwen4ExpConfig **Declarations:** `Qwen4ExpTextConfig` (L29), `Qwen4ExpVisionConfig` (L257), `Qwen4ExpConfig` (L288). |
| [`src/transformers/models/qwen4_exp/modeling_qwen4_exp.py`#L78](../../../../OSS/transformers/src/transformers/models/qwen4_exp/modeling_qwen4_exp.py#L78) | Tunes out the hidden states for padding tokens, see https://github.com/state-spaces/mamba/issues/66; key declarations: Qwen4ExpBaseModelOutputWithPast, Qwen4ExpTextRotaryEmbedding, Qwen4ExpTextRMSNorm, Qwen4ExpTextRMSNormGated, apply_mask_to_padding_states, causal_conv1d_update, causal_conv1d_fn, causal_conv1d_forward **Declarations:** `Qwen4ExpBaseModelOutputWithPast` (L78), `Qwen4ExpTextRotaryEmbedding` (L88), `Qwen4ExpTextRMSNorm` (L154), `Qwen4ExpTextRMSNormGated` (L182), `apply_mask_to_padding_states` (L201), `causal_conv1d_update` (L214), `causal_conv1d_fn` (L234), `causal_conv1d_forward` (L257), `l2norm` (L311), `torch_chunk_gated_delta_rule` (L318), `torch_recurrent_gated_delta_rule` (L460), `Qwen4ExpTextGatedDeltaNet` (L536) … 12 more top-level declarations. |
| [`src/transformers/models/qwen4_exp/modular_qwen4_exp.py`#L75](../../../../OSS/transformers/src/transformers/models/qwen4_exp/modular_qwen4_exp.py#L75) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Qwen4ExpTextConfig` (L75), `Qwen4ExpVisionConfig` (L267), `Qwen4ExpConfig` (L274), `Qwen4ExpBaseModelOutputWithPast` (L291), `Qwen4ExpTextRotaryEmbedding` (L295), `Qwen4ExpTextRMSNorm` (L300), `Qwen4ExpTextRMSNormGated` (L314), `Qwen4ExpTextGatedDeltaNet` (L329), `apply_rotary_pos_emb` (L337), `Qwen4ExpTextQSAIndexer` (L375), `Qwen4ExpTextAttention` (L495), `Qwen4ExpTextMLP` (L531) … 12 more top-level declarations. |
| [`tests/models/qwen4_exp/__init__.py`](../../../../OSS/transformers/tests/models/qwen4_exp/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen4_exp/test_modeling_qwen4_exp.py`#L52](../../../../OSS/transformers/tests/models/qwen4_exp/test_modeling_qwen4_exp.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen4ExpTextModelTester` (L52), `Qwen4ExpTextModelTest` (L88), `Qwen4ExpVisionText2TextModelTester` (L345), `Qwen4ExpVisionText2TextModelTest` (L446). |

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
