# Mimo V2 Flash model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mimo_v2_flash.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/mimo_v2_flash.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MiMo-V2-Flash` (L22), `Overview` (L24), `Key Features` (L28), `Usage examples` (L40), `Text generation` (L42), `Chat template generation` (L81). |
| [`src/transformers/models/mimo_v2_flash/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mimo_v2_flash/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mimo_v2_flash/configuration_mimo_v2_flash.py`#L31](../../../../OSS/transformers/src/transformers/models/mimo_v2_flash/configuration_mimo_v2_flash.py#L31) | n_group (`int`, *optional*, defaults to 1):
    Number of expert groups for group-based top-k routing.
topk_group (`int`, *optional*, defaults to 1):
    Number of groups selected per token in group-based top-k routing.
; key declarations: MiMoV2FlashConfig **Declarations:** `MiMoV2FlashConfig` (L31). |
| [`src/transformers/models/mimo_v2_flash/convert_mimo_v2_flash_weights_to_hf.py`#L33](../../../../OSS/transformers/src/transformers/models/mimo_v2_flash/convert_mimo_v2_flash_weights_to_hf.py#L33) | Rewrite the Hub-format `config.json` of XiaomiMiMo/MiMo-V2-Flash into the native
`MiMoV2FlashConfig` layout. Safetensors and the tokenizer are reused as-is.
Per-expert MoE weights and the `attention_sink_bias` → `sinks` ; key declarations: convert_config, convert_mimo_v2_flash_model **Declarations:** `convert_config` (L33), `convert_mimo_v2_flash_model` (L95). |
| [`src/transformers/models/mimo_v2_flash/modeling_mimo_v2_flash.py`#L47](../../../../OSS/transformers/src/transformers/models/mimo_v2_flash/modeling_mimo_v2_flash.py#L47) | Collection of expert weights stored as 3D tensors.; key declarations: MiMoV2FlashRMSNorm, MiMoV2FlashRotaryEmbedding, MiMoV2FlashTopkRouter, MiMoV2FlashExperts, MiMoV2FlashMoE, MiMoV2FlashMLP, rotate_half, apply_rotary_pos_emb **Declarations:** `MiMoV2FlashRMSNorm` (L47), `MiMoV2FlashRotaryEmbedding` (L67), `MiMoV2FlashTopkRouter` (L129), `MiMoV2FlashExperts` (L171), `MiMoV2FlashMoE` (L210), `MiMoV2FlashMLP` (L229), `rotate_half` (L245), `apply_rotary_pos_emb` (L252), `repeat_kv` (L288), `eager_attention_forward` (L300), `MiMoV2FlashAttention` (L334), `MiMoV2FlashDecoderLayer` (L409) … 3 more top-level declarations. |
| [`src/transformers/models/mimo_v2_flash/modular_mimo_v2_flash.py`#L48](../../../../OSS/transformers/src/transformers/models/mimo_v2_flash/modular_mimo_v2_flash.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MiMoV2FlashConfig` (L48), `MiMoV2FlashRMSNorm` (L137), `MiMoV2FlashRotaryEmbedding` (L141), `MiMoV2FlashTopkRouter` (L172), `MiMoV2FlashExperts` (L178), `MiMoV2FlashMoE` (L182), `MiMoV2FlashMLP` (L199), `eager_attention_forward` (L203), `MiMoV2FlashAttention` (L238), `MiMoV2FlashDecoderLayer` (L303), `MiMoV2FlashPreTrainedModel` (L308), `MiMoV2FlashModel` (L333) … 1 more top-level declarations. |
| [`tests/models/mimo_v2_flash/__init__.py`](../../../../OSS/transformers/tests/models/mimo_v2_flash/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mimo_v2_flash/test_modeling_mimo_v2_flash.py`#L37](../../../../OSS/transformers/tests/models/mimo_v2_flash/test_modeling_mimo_v2_flash.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiMoV2FlashModelTester` (L37), `MiMoV2FlashModelTest` (L63), `MiMoV2FlashIntegrationTest` (L188). |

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
