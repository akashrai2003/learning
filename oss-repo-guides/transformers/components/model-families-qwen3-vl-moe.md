# Qwen3 Vl Moe model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen3_vl_moe.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/qwen3_vl_moe.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen3-VL-Moe` (L24), `Qwen3VLMoeConfig` (L82), `Qwen3VLMoeVisionConfig` (L86), `Qwen3VLMoeTextConfig` (L90), `Qwen3VLMoeVisionModel` (L94), `Qwen3VLMoeTextModel` (L99). |
| [`src/transformers/models/qwen3_vl_moe/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen3_vl_moe/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen3_vl_moe/configuration_qwen3_vl_moe.py`#L29](../../../../OSS/transformers/src/transformers/models/qwen3_vl_moe/configuration_qwen3_vl_moe.py#L29) | decoder_sparse_step (`int`, *optional*, defaults to 1):
    The frequency of the MoE layer.
mlp_only_layers (`List[int]`, *optional*, defaults to `[]`):
    Indicate which layers use Qwen3VLMoeMLP rather than Qwen3VLMoeS; key declarations: Qwen3VLMoeTextConfig, Qwen3VLMoeVisionConfig, Qwen3VLMoeConfig **Declarations:** `Qwen3VLMoeTextConfig` (L29), `Qwen3VLMoeVisionConfig` (L120), `Qwen3VLMoeConfig` (L153). |
| [`src/transformers/models/qwen3_vl_moe/modeling_qwen3_vl_moe.py`#L70](../../../../OSS/transformers/src/transformers/models/qwen3_vl_moe/modeling_qwen3_vl_moe.py#L70) | Collection of expert weights stored as 3D tensors.; key declarations: Qwen3VLMoeBaseModelOutputWithPast, Qwen3VLMoeCausalLMOutputWithPast, Qwen3VLMoeTextRMSNorm, Qwen3VLMoeTextExperts, Qwen3VLMoeTextTopKRouter, Qwen3VLMoeTextSparseMoeBlock, rotate_half, repeat_kv **Declarations:** `Qwen3VLMoeBaseModelOutputWithPast` (L70), `Qwen3VLMoeCausalLMOutputWithPast` (L82), `Qwen3VLMoeTextRMSNorm` (L93), `Qwen3VLMoeTextExperts` (L114), `Qwen3VLMoeTextTopKRouter` (L153), `Qwen3VLMoeTextSparseMoeBlock` (L172), `rotate_half` (L186), `repeat_kv` (L193), `eager_attention_forward` (L205), `apply_rotary_pos_emb` (L231), `Qwen3VLMoeTextAttention` (L257), `Qwen3VLMoeTextMLP` (L332) … 12 more top-level declarations. |
| [`src/transformers/models/qwen3_vl_moe/modular_qwen3_vl_moe.py`#L64](../../../../OSS/transformers/src/transformers/models/qwen3_vl_moe/modular_qwen3_vl_moe.py#L64) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Qwen3VLMoeTextConfig` (L64), `Qwen3VLMoeVisionConfig` (L137), `Qwen3VLMoeConfig` (L144), `Qwen3VLMoeBaseModelOutputWithPast` (L164), `Qwen3VLMoeCausalLMOutputWithPast` (L168), `Qwen3VLMoeTextRMSNorm` (L172), `Qwen3VLMoeTextExperts` (L176), `Qwen3VLMoeTextTopKRouter` (L180), `Qwen3VLMoeTextSparseMoeBlock` (L199), `Qwen3VLMoeTextAttention` (L203), `Qwen3VLMoeTextDecoderLayer` (L207), `Qwen3VLMoePreTrainedModel` (L211) … 7 more top-level declarations. |
| [`tests/models/qwen3_vl_moe/__init__.py`](../../../../OSS/transformers/tests/models/qwen3_vl_moe/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen3_vl_moe/test_modeling_qwen3_vl_moe.py`#L50](../../../../OSS/transformers/tests/models/qwen3_vl_moe/test_modeling_qwen3_vl_moe.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3VLMoeVisionText2TextModelTester` (L50), `Qwen3VLMoeModelTest` (L127), `Qwen3VLMoeIntegrationTest` (L292). |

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
