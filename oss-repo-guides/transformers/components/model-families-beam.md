# Beam model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/beam.md`#L27](../../../../OSS/transformers/docs/source/en/model_doc/beam.md#L27) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Beam` (L27), `Overview` (L29), `Usage examples` (L48), `Reasoning effort` (L102), `Multi-turn conversations` (L112), `Tool calling` (L124). |
| [`src/transformers/models/beam/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/beam/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/beam/configuration_beam.py`#L29](../../../../OSS/transformers/src/transformers/models/beam/configuration_beam.py#L29) | mlp_layer_types (`list[str]`, *optional*):
    Per-layer MLP type, `"dense"` for a SwiGLU MLP or `"sparse"` for the MoE block. Length must
    equal `num_hidden_layers`. Defaults to three dense layers followed by sparse ; key declarations: BeamConfig **Declarations:** `BeamConfig` (L29). |
| [`src/transformers/models/beam/modeling_beam.py`#L47](../../../../OSS/transformers/src/transformers/models/beam/modeling_beam.py#L47) | Rotates half the hidden dims of the input.; key declarations: BeamRMSNorm, BeamRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, BeamAttention, BeamExperts **Declarations:** `BeamRMSNorm` (L47), `BeamRotaryEmbedding` (L67), `rotate_half` (L129), `apply_rotary_pos_emb` (L137), `repeat_kv` (L163), `eager_attention_forward` (L175), `BeamAttention` (L201), `BeamExperts` (L284), `BeamMLP` (L318), `BeamTopKRouter` (L337), `BeamMoE` (L376), `depth_scaled_residual_add` (L392) … 6 more top-level declarations. |
| [`src/transformers/models/beam/modular_beam.py`#L57](../../../../OSS/transformers/src/transformers/models/beam/modular_beam.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `BeamConfig` (L57), `depth_scaled_residual_add` (L151), `BeamRMSNorm` (L161), `BeamRotaryEmbedding` (L165), `compute_attention_scaling` (L169), `BeamAttention` (L174), `BeamExperts` (L232), `BeamMLP` (L244), `BeamTopKRouter` (L253), `BeamMoE` (L286), `BeamDecoderLayer` (L300), `BeamPreTrainedModel` (L343) … 3 more top-level declarations. |
| [`tests/models/beam/__init__.py`](../../../../OSS/transformers/tests/models/beam/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/beam/test_modeling_beam.py`#L37](../../../../OSS/transformers/tests/models/beam/test_modeling_beam.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BeamModelTester` (L37), `BeamModelTest` (L56), `BeamIntegrationTest` (L63). |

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
