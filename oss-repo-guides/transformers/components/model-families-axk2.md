# Axk2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/axk2.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/axk2.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `A.X-K2` (L24), `AXK2Config` (L77), `AXK2Model` (L81), `AXK2ForCausalLM` (L86), `AXK2ForSequenceClassification` (L91), `AXK2ForTokenClassification` (L96). |
| [`src/transformers/models/axk2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/axk2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/axk2/configuration_axk2.py`#L28](../../../../OSS/transformers/src/transformers/models/axk2/configuration_axk2.py#L28) | n_group (`int`, *optional*):
    Number of expert groups for grouped routing, used by the larger A.X-K2 releases. `None` (the
    A.X-K2-Light default) routes over all experts without group restriction.
topk_group (`int`; key declarations: AXK2Config **Declarations:** `AXK2Config` (L28). |
| [`src/transformers/models/axk2/modeling_axk2.py`#L51](../../../../OSS/transformers/src/transformers/models/axk2/modeling_axk2.py#L51) | RMSNorm followed by a low-rank input-dependent sigmoid gate (Megatron `GatedNormWrapper`):

y = RMSNorm(x)
return y * sigmoid(gate_mlp(y)); key declarations: AXK2RMSNorm, AXK2GateMLP, AXK2GatedRMSNorm, AXK2RotaryEmbedding, rotate_half, apply_rotary_pos_emb, AXK2Indexer, AXK2TopkRouter **Declarations:** `AXK2RMSNorm` (L51), `AXK2GateMLP` (L71), `AXK2GatedRMSNorm` (L86), `AXK2RotaryEmbedding` (L103), `rotate_half` (L149), `apply_rotary_pos_emb` (L157), `AXK2Indexer` (L182), `AXK2TopkRouter` (L280), `AXK2Experts` (L332), `AXK2MLP` (L371), `AXK2MoE` (L387), `repeat_kv` (L411) … 9 more top-level declarations. |
| [`src/transformers/models/axk2/modular_axk2.py`#L59](../../../../OSS/transformers/src/transformers/models/axk2/modular_axk2.py#L59) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `AXK2Config` (L59), `AXK2RMSNorm` (L181), `AXK2GateMLP` (L185), `AXK2GatedRMSNorm` (L193), `AXK2RotaryEmbedding` (L210), `AXK2Indexer` (L214), `AXK2TopkRouter` (L218), `AXK2Experts` (L257), `AXK2MoE` (L261), `AXK2Attention` (L265), `AXK2DecoderLayer` (L400), `AXK2PreTrainedModel` (L411) … 4 more top-level declarations. |
| [`tests/models/axk2/__init__.py`](../../../../OSS/transformers/tests/models/axk2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/axk2/test_modeling_axk2.py`#L36](../../../../OSS/transformers/tests/models/axk2/test_modeling_axk2.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AXK2ModelTester` (L36), `AXK2ModelTest` (L57), `AXK2IntegrationTest` (L77). |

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
