# Mixtral model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mixtral.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/mixtral.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Mixtral` (L18), `Overview` (L26), `Architectural details` (L36), `License` (L51), `Usage tips` (L55), `Speeding up Mixtral by using Flash Attention` (L104). |
| [`src/transformers/models/mixtral/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mixtral/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mixtral/configuration_mixtral.py`#L25](../../../../OSS/transformers/src/transformers/models/mixtral/configuration_mixtral.py#L25) | Mixtral model configuration; key declarations: MixtralConfig **Declarations:** `MixtralConfig` (L25). |
| [`src/transformers/models/mixtral/convert_mixtral_weights_to_hf.py`#L47](../../../../OSS/transformers/src/transformers/models/mixtral/convert_mixtral_weights_to_hf.py#L47) | Python implementation/support module; key declarations: compute_intermediate_size, read_json, write_json, write_model, main **Declarations:** `compute_intermediate_size` (L47), `read_json` (L51), `write_json` (L56), `write_model` (L61), `main` (L220). |
| [`src/transformers/models/mixtral/modeling_mixtral.py`#L57](../../../../OSS/transformers/src/transformers/models/mixtral/modeling_mixtral.py#L57) | Collection of expert weights stored as 3D tensors.; key declarations: MixtralExperts, MixtralTopKRouter, MixtralSparseMoeBlock, MixtralRMSNorm, MixtralRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv **Declarations:** `MixtralExperts` (L57), `MixtralTopKRouter` (L96), `MixtralSparseMoeBlock` (L114), `MixtralRMSNorm` (L134), `MixtralRotaryEmbedding` (L154), `rotate_half` (L200), `apply_rotary_pos_emb` (L208), `repeat_kv` (L233), `eager_attention_forward` (L245), `MixtralAttention` (L271), `MixtralDecoderLayer` (L331), `MixtralPreTrainedModel` (L371) … 6 more top-level declarations. |
| [`src/transformers/models/mixtral/modular_mixtral.py`#L54](../../../../OSS/transformers/src/transformers/models/mixtral/modular_mixtral.py#L54) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `load_balancing_loss_func` (L54), `MixtralExperts` (L127), `MixtralTopKRouter` (L166), `MixtralSparseMoeBlock` (L184), `MixtralRMSNorm` (L203), `MixtralRotaryEmbedding` (L207), `MixtralAttention` (L211), `MixtralDecoderLayer` (L215), `MixtralPreTrainedModel` (L254), `MixtralModel` (L271), `MixtralForCausalLM` (L328), `MixtralForSequenceClassification` (L417) … 2 more top-level declarations. |
| [`tests/models/mixtral/__init__.py`](../../../../OSS/transformers/tests/models/mixtral/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mixtral/test_modeling_mixtral.py`#L45](../../../../OSS/transformers/tests/models/mixtral/test_modeling_mixtral.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MixtralModelTester` (L45), `MixtralModelTest` (L51), `MixtralLoadBalancingLossTest` (L114), `MixtralIntegrationTest` (L151). |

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
