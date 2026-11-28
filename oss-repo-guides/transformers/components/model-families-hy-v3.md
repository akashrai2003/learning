# Hy V3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/hy_v3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/hy_v3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Hy3-preview` (L18), `Overview` (L20), `Usage tips` (L31), `HYV3Config` (L53), `HYV3Model` (L57), `HYV3ForCausalLM` (L62). |
| [`src/transformers/models/hy_v3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/hy_v3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/hy_v3/configuration_hy_v3.py`#L29](../../../../OSS/transformers/src/transformers/models/hy_v3/configuration_hy_v3.py#L29) | router_scaling_factor (*float*):
    Scaling factor on the top-k weighs of the MoE expert selection.
enable_moe_fp32_combine (*bool*):
    Whether to add the shared experts to the final MoE result in fp32 or the base exi; key declarations: HYV3Config **Declarations:** `HYV3Config` (L29). |
| [`src/transformers/models/hy_v3/modeling_hy_v3.py`#L46](../../../../OSS/transformers/src/transformers/models/hy_v3/modeling_hy_v3.py#L46) | Rotates half the hidden dims of the input.; key declarations: HYV3RMSNorm, HYV3RotaryEmbedding, HYV3MLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, HYV3Attention **Declarations:** `HYV3RMSNorm` (L46), `HYV3RotaryEmbedding` (L66), `HYV3MLP` (L112), `rotate_half` (L128), `apply_rotary_pos_emb` (L136), `repeat_kv` (L161), `eager_attention_forward` (L173), `HYV3Attention` (L199), `HYV3TopKRouter` (L271), `HYV3Experts` (L301), `HYV3MoE` (L340), `HYV3DecoderLayer` (L369) … 3 more top-level declarations. |
| [`src/transformers/models/hy_v3/modular_hy_v3.py`#L55](../../../../OSS/transformers/src/transformers/models/hy_v3/modular_hy_v3.py#L55) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HYV3Config` (L55), `HYV3RMSNorm` (L141), `HYV3RotaryEmbedding` (L145), `HYV3MLP` (L149), `HYV3Attention` (L155), `HYV3TopKRouter` (L159), `HYV3Experts` (L185), `HYV3MoE` (L189), `HYV3DecoderLayer` (L218), `HYV3PreTrainedModel` (L228), `HYV3Model` (L250), `HYV3ForCausalLM` (L260). |
| [`tests/models/hy_v3/__init__.py`](../../../../OSS/transformers/tests/models/hy_v3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/hy_v3/test_modeling_hy_v3.py`#L38](../../../../OSS/transformers/tests/models/hy_v3/test_modeling_hy_v3.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HYV3ModelTester` (L38), `HYV3ModelTest` (L44), `HYV3IntegrationTest` (L70). |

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
