# Falcon H1 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/falcon_h1.md`#L13](../../../../OSS/transformers/docs/source/en/model_doc/falcon_h1.md#L13) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `FalconH1` (L13), `Overview` (L15), `Contributors` (L19), `Notes` (L24), `FalconH1Config` (L28), `Usage Tips` (L42). |
| [`src/transformers/models/falcon_h1/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/falcon_h1/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/falcon_h1/configuration_falcon_h1.py`#L25](../../../../OSS/transformers/src/transformers/models/falcon_h1/configuration_falcon_h1.py#L25) | FalconH1 model configuration; key declarations: FalconH1Config **Declarations:** `FalconH1Config` (L25). |
| [`src/transformers/models/falcon_h1/convert_mamba_ssm_checkpoint.py`#L40](../../../../OSS/transformers/src/transformers/models/falcon_h1/convert_mamba_ssm_checkpoint.py#L40) | This script can be used to convert checkpoints provided in the `mamba_ssm` library into the format provided in HuggingFace `transformers`. It depends on the `mamba2_ssm` package to be installed.; key declarations: convert_falcon_h1_to_hf **Declarations:** `convert_falcon_h1_to_hf` (L40). |
| [`src/transformers/models/falcon_h1/modeling_falcon_h1.py`#L52](../../../../OSS/transformers/src/transformers/models/falcon_h1/modeling_falcon_h1.py#L52) | Rotates half the hidden dims of the input.; key declarations: FalconH1RotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, FalconH1Attention, FalconH1RMSNormGated, causal_conv1d_update **Declarations:** `FalconH1RotaryEmbedding` (L52), `rotate_half` (L98), `apply_rotary_pos_emb` (L106), `repeat_kv` (L131), `eager_attention_forward` (L143), `FalconH1Attention` (L169), `FalconH1RMSNormGated` (L238), `causal_conv1d_update` (L277), `causal_conv1d_fn` (L297), `causal_conv1d_forward` (L320), `apply_mask_to_padding_states` (L372), `pad_tensor_by_size` (L384) … 12 more top-level declarations. |
| [`src/transformers/models/falcon_h1/modular_falcon_h1.py`#L62](../../../../OSS/transformers/src/transformers/models/falcon_h1/modular_falcon_h1.py#L62) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `FalconH1RotaryEmbedding` (L62), `FalconH1Attention` (L66), `FalconH1RMSNormGated` (L113), `FalconH1Mixer` (L151), `FalconH1MLP` (L258), `FalconH1RMSNorm` (L269), `FalconH1DecoderLayer` (L273), `FalconH1PreTrainedModel` (L358), `compute_mup_vector` (L384), `FalconH1Model` (L423), `FalconH1ForCausalLM` (L518). |
| [`tests/models/falcon_h1/__init__.py`](../../../../OSS/transformers/tests/models/falcon_h1/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/falcon_h1/test_modeling_falcon_h1.py`#L44](../../../../OSS/transformers/tests/models/falcon_h1/test_modeling_falcon_h1.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FalconH1ModelTester` (L44), `FalconH1ModelTest` (L314), `FalconH1ModelIntegrationTest` (L459). |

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
