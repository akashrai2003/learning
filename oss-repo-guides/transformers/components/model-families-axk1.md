# Axk1 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/axk1.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/axk1.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `A.X-K1` (L25), `AXK1Config` (L72), `AXK1Model` (L76), `AXK1ForCausalLM` (L81), `AXK1ForSequenceClassification` (L86), `AXK1ForTokenClassification` (L91). |
| [`src/transformers/models/axk1/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/axk1/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/axk1/configuration_axk1.py`#L29](../../../../OSS/transformers/src/transformers/models/axk1/configuration_axk1.py#L29) | n_group (`int`, *optional*, defaults to 8):
    Number of groups for routed experts.
topk_group (`int`, *optional*, defaults to 4):
    Number of selected groups per token (each token's experts are drawn from these group; key declarations: AXK1Config **Declarations:** `AXK1Config` (L29). |
| [`src/transformers/models/axk1/modeling_axk1.py`#L51](../../../../OSS/transformers/src/transformers/models/axk1/modeling_axk1.py#L51) | Collection of expert weights stored as 3D tensors.; key declarations: AXK1RMSNorm, AXK1RotaryEmbedding, AXK1MLP, AXK1TopkRouter, AXK1Experts, AXK1MoE, repeat_kv, eager_attention_forward **Declarations:** `AXK1RMSNorm` (L51), `AXK1RotaryEmbedding` (L71), `AXK1MLP` (L117), `AXK1TopkRouter` (L133), `AXK1Experts` (L175), `AXK1MoE` (L214), `repeat_kv` (L241), `eager_attention_forward` (L253), `rotate_half` (L278), `apply_rotary_pos_emb` (L286), `apply_rotary_pos_emb_interleave` (L311), `AXK1Attention` (L350) … 6 more top-level declarations. |
| [`src/transformers/models/axk1/modular_axk1.py`#L61](../../../../OSS/transformers/src/transformers/models/axk1/modular_axk1.py#L61) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `AXK1Config` (L61), `AXK1RMSNorm` (L137), `AXK1RotaryEmbedding` (L141), `AXK1MLP` (L145), `AXK1TopkRouter` (L149), `AXK1Experts` (L153), `AXK1MoE` (L157), `AXK1Attention` (L178), `AXK1DecoderLayer` (L246), `AXK1PreTrainedModel` (L250), `AXK1Model` (L266), `AXK1ForCausalLM` (L270) … 2 more top-level declarations. |
| [`tests/models/axk1/__init__.py`](../../../../OSS/transformers/tests/models/axk1/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/axk1/test_modeling_axk1.py`#L42](../../../../OSS/transformers/tests/models/axk1/test_modeling_axk1.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AXK1ModelTester` (L42), `AXK1ModelTest` (L64), `AXK1IntegrationTest` (L82). |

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
