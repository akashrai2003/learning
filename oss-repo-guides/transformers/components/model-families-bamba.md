# Bamba model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/bamba.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/bamba.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Bamba` (L25), `Notes` (L94), `BambaConfig` (L123), `BambaModel` (L127), `BambaForCausalLM` (L132). |
| [`src/transformers/models/bamba/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/bamba/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/bamba/configuration_bamba.py`#L31](../../../../OSS/transformers/src/transformers/models/bamba/configuration_bamba.py#L31) | Bamba model configuration; key declarations: BambaConfig **Declarations:** `BambaConfig` (L31). |
| [`src/transformers/models/bamba/convert_mamba_ssm_checkpoint.py`#L32](../../../../OSS/transformers/src/transformers/models/bamba/convert_mamba_ssm_checkpoint.py#L32) | This script can be used to convert checkpoints provided in the `mamba_ssm` library into the format provided in HuggingFace `transformers`. It depends on the `mamba2_ssm` package to be installed.; key declarations: convert_state_dict_from_mamba_ssm, convert_ssm_config_to_hf_config, save_single_safetensor, save_sharded_safetensors, convert_mamba_ssm_checkpoint_file_to_huggingface_model_file **Declarations:** `convert_state_dict_from_mamba_ssm` (L32), `convert_ssm_config_to_hf_config` (L85), `save_single_safetensor` (L129), `save_sharded_safetensors` (L141), `convert_mamba_ssm_checkpoint_file_to_huggingface_model_file` (L169). |
| [`src/transformers/models/bamba/modeling_bamba.py`#L51](../../../../OSS/transformers/src/transformers/models/bamba/modeling_bamba.py#L51) | Rotates half the hidden dims of the input.; key declarations: BambaRotaryEmbedding, rotate_half, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, BambaAttention, BambaRMSNormGated, causal_conv1d_update **Declarations:** `BambaRotaryEmbedding` (L51), `rotate_half` (L99), `repeat_kv` (L106), `eager_attention_forward` (L118), `apply_rotary_pos_emb` (L144), `BambaAttention` (L182), `BambaRMSNormGated` (L250), `causal_conv1d_update` (L272), `causal_conv1d_fn` (L292), `causal_conv1d_forward` (L315), `apply_mask_to_padding_states` (L367), `pad_tensor_by_size` (L379) … 12 more top-level declarations. |
| [`src/transformers/models/bamba/modular_bamba.py`#L53](../../../../OSS/transformers/src/transformers/models/bamba/modular_bamba.py#L53) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `BambaRotaryEmbedding` (L53), `apply_rotary_pos_emb` (L76), `BambaAttention` (L115), `BambaRMSNormGated` (L119), `BambaMixer` (L123), `BambaMLP` (L179), `BambaRMSNorm` (L183), `BambaDecoderLayer` (L187), `BambaPreTrainedModel` (L250), `BambaModel` (L272), `BambaForCausalLM` (L354). |
| [`tests/models/bamba/__init__.py`](../../../../OSS/transformers/tests/models/bamba/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/bamba/test_modeling_bamba.py`#L57](../../../../OSS/transformers/tests/models/bamba/test_modeling_bamba.py#L57) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BambaModelTester` (L57), `BambaModelTest` (L280), `BambaModelIntegrationTest` (L520). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
