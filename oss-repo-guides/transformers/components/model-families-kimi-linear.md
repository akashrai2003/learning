# Kimi Linear model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/kimi_linear.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/kimi_linear.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Overview` (L18), `Usage examples` (L46), `Notes` (L70), `KimiLinearConfig` (L74), `KimiLinearModel` (L78), `KimiLinearForCausalLM` (L83). |
| [`src/transformers/models/kimi_linear/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/kimi_linear/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/kimi_linear/configuration_kimi_linear.py`#L30](../../../../OSS/transformers/src/transformers/models/kimi_linear/configuration_kimi_linear.py#L30) | n_group (`int`, *optional*, defaults to 8):
    Number of groups for routed experts.
mlp_layer_types (`list[str]`, *optional*):
    List of layer types for the MLP or MoE layers. Defaults to None.
linear_head_dim (`int`,; key declarations: KimiLinearConfig **Declarations:** `KimiLinearConfig` (L30). |
| [`src/transformers/models/kimi_linear/modeling_kimi_linear.py`#L54](../../../../OSS/transformers/src/transformers/models/kimi_linear/modeling_kimi_linear.py#L54) | Collection of expert weights stored as 3D tensors.; key declarations: KimiLinearRMSNorm, KimiLinearRMSNormGated, KimiLinearExperts, KimiLinearMLP, repeat_kv, eager_attention_forward, KimiLinearAttention, KimiLinearForgetGate **Declarations:** `KimiLinearRMSNorm` (L54), `KimiLinearRMSNormGated` (L76), `KimiLinearExperts` (L99), `KimiLinearMLP` (L138), `repeat_kv` (L154), `eager_attention_forward` (L166), `KimiLinearAttention` (L191), `KimiLinearForgetGate` (L318), `apply_mask_to_padding_states` (L347), `causal_conv1d_update` (L360), `causal_conv1d_fn` (L380), `causal_conv1d_forward` (L403) … 10 more top-level declarations. |
| [`src/transformers/models/kimi_linear/modular_kimi_linear.py`#L58](../../../../OSS/transformers/src/transformers/models/kimi_linear/modular_kimi_linear.py#L58) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `KimiLinearConfig` (L58), `KimiLinearRMSNorm` (L143), `KimiLinearRMSNormGated` (L147), `KimiLinearExperts` (L151), `KimiLinearMLP` (L155), `KimiLinearAttention` (L159), `KimiLinearForgetGate` (L217), `KimiLinearDeltaAttention` (L240), `KimiLinearTopkRouter` (L258), `KimiLinearMoE` (L262), `KimiLinearDecoderLayer` (L266), `KimiLinearPreTrainedModel` (L317) … 2 more top-level declarations. |
| [`tests/models/kimi_linear/__init__.py`](../../../../OSS/transformers/tests/models/kimi_linear/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/kimi_linear/test_modeling_kimi_linear.py`#L44](../../../../OSS/transformers/tests/models/kimi_linear/test_modeling_kimi_linear.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `KimiLinearModelTester` (L44), `KimiLinearModelTest` (L83), `KimiLinearIntegrationTest` (L202), `KimiLinearSmallIntegrationTest` (L262). |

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
