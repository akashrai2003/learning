# Deepseek V3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deepseek_v3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/deepseek_v3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DeepSeek-V3` (L18), `Overview` (L20), `Limitations and call for contribution!` (L30), `Usage tips` (L39), ``run_deepseek_v1.py`` (L46), `**Step 1: Raw Conversation History**` (L103). |
| [`src/transformers/models/deepseek_v3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deepseek_v3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deepseek_v3/configuration_deepseek_v3.py`#L27](../../../../OSS/transformers/src/transformers/models/deepseek_v3/configuration_deepseek_v3.py#L27) | DeepSeekV3 model configuration; key declarations: DeepseekV3Config **Declarations:** `DeepseekV3Config` (L27). |
| [`src/transformers/models/deepseek_v3/modeling_deepseek_v3.py`#L37](../../../../OSS/transformers/src/transformers/models/deepseek_v3/modeling_deepseek_v3.py#L37) | Collection of expert weights stored as 3D tensors.; key declarations: DeepseekV3RMSNorm, DeepseekV3RotaryEmbedding, DeepseekV3MLP, DeepseekV3TopkRouter, DeepseekV3Experts, DeepseekV3MoE, repeat_kv, eager_attention_forward **Declarations:** `DeepseekV3RMSNorm` (L37), `DeepseekV3RotaryEmbedding` (L57), `DeepseekV3MLP` (L103), `DeepseekV3TopkRouter` (L119), `DeepseekV3Experts` (L161), `DeepseekV3MoE` (L200), `repeat_kv` (L224), `eager_attention_forward` (L236), `rotate_half` (L261), `apply_rotary_pos_emb` (L269), `apply_rotary_pos_emb_interleave` (L294), `DeepseekV3Attention` (L333) … 6 more top-level declarations. |
| [`src/transformers/models/deepseek_v3/modular_deepseek_v3.py`#L38](../../../../OSS/transformers/src/transformers/models/deepseek_v3/modular_deepseek_v3.py#L38) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DeepseekV3RMSNorm` (L38), `DeepseekV3RotaryEmbedding` (L42), `DeepseekV3MLP` (L46), `apply_rotary_pos_emb_interleave` (L50), `DeepseekV3TopkRouter` (L89), `DeepseekV3Experts` (L125), `DeepseekV3MoE` (L131), `DeepseekV3Attention` (L137), `DeepseekV3DecoderLayer` (L200), `DeepseekV3PreTrainedModel` (L216), `DeepseekV3Model` (L235), `DeepseekV3ForCausalLM` (L239) … 2 more top-level declarations. |
| [`tests/models/deepseek_v3/__init__.py`](../../../../OSS/transformers/tests/models/deepseek_v3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deepseek_v3/test_modeling_deepseek_v3.py`#L50](../../../../OSS/transformers/tests/models/deepseek_v3/test_modeling_deepseek_v3.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekV3ModelTester` (L50), `DeepseekV3ModelTest` (L184), `DeepseekV3IntegrationTest` (L303). |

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
