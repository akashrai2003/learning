# Qwen3 Next model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen3_next.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/qwen3_next.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Overview` (L18), `Usage examples` (L35), `load the tokenizer and the model` (L43), `prepare the model input` (L50), `conduct text completion` (L62), `Notes` (L74). |
| [`src/transformers/models/qwen3_next/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen3_next/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen3_next/configuration_qwen3_next.py`#L25](../../../../OSS/transformers/src/transformers/models/qwen3_next/configuration_qwen3_next.py#L25) | Qwen3-Next model configuration; key declarations: Qwen3NextConfig **Declarations:** `Qwen3NextConfig` (L25). |
| [`src/transformers/models/qwen3_next/modeling_qwen3_next.py`#L59](../../../../OSS/transformers/src/transformers/models/qwen3_next/modeling_qwen3_next.py#L59) | Rotates half the hidden dims of the input.; key declarations: Qwen3NextRMSNormGated, Qwen3NextRotaryEmbedding, Qwen3NextRMSNorm, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Qwen3NextAttention **Declarations:** `Qwen3NextRMSNormGated` (L59), `Qwen3NextRotaryEmbedding` (L78), `Qwen3NextRMSNorm` (L126), `rotate_half` (L146), `apply_rotary_pos_emb` (L154), `repeat_kv` (L192), `eager_attention_forward` (L204), `Qwen3NextAttention` (L229), `apply_mask_to_padding_states` (L307), `causal_conv1d_update` (L320), `causal_conv1d_fn` (L340), `causal_conv1d_forward` (L363) … 12 more top-level declarations. |
| [`src/transformers/models/qwen3_next/modular_qwen3_next.py`#L61](../../../../OSS/transformers/src/transformers/models/qwen3_next/modular_qwen3_next.py#L61) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Qwen3NextRMSNormGated` (L61), `Qwen3NextRotaryEmbedding` (L80), `Qwen3NextRMSNorm` (L102), `Qwen3NextAttention` (L107), `l2norm` (L166), `torch_chunk_gated_delta_rule` (L173), `torch_recurrent_gated_delta_rule` (L315), `Qwen3NextGatedDeltaNet` (L391), `Qwen3NextMLP` (L607), `Qwen3NextExperts` (L611), `Qwen3NextTopKRouter` (L615), `Qwen3NextSparseMoeBlock` (L619) … 7 more top-level declarations. |
| [`tests/models/qwen3_next/__init__.py`](../../../../OSS/transformers/tests/models/qwen3_next/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen3_next/test_modeling_qwen3_next.py`#L55](../../../../OSS/transformers/tests/models/qwen3_next/test_modeling_qwen3_next.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3NextModelTester` (L55), `Qwen3NextModelTest` (L91), `Qwen3NextIntegrationTest` (L378). |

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
