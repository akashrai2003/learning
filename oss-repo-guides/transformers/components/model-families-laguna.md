# Laguna model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/laguna.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/laguna.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Laguna` (L24), `Usage` (L37), `Notes` (L78), `LagunaConfig` (L95), `LagunaModel` (L99), `LagunaForCausalLM` (L104). |
| [`src/transformers/models/laguna/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/laguna/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/laguna/configuration_laguna.py`#L31](../../../../OSS/transformers/src/transformers/models/laguna/configuration_laguna.py#L31) | gating (`bool` or `str`, *optional*, defaults to `True`):
    Softplus output-gate granularity. ``True`` or ``"per-head"`` applies one gate per head,
    broadcast across ``head_dim``; ``"per-element"`` applies one gate ; key declarations: LagunaConfig **Declarations:** `LagunaConfig` (L31). |
| [`src/transformers/models/laguna/modeling_laguna.py`#L47](../../../../OSS/transformers/src/transformers/models/laguna/modeling_laguna.py#L47) | Collection of expert weights stored as 3D tensors.; key declarations: LagunaRMSNorm, LagunaRotaryEmbedding, LagunaMLP, LagunaTopKRouter, LagunaExperts, LagunaSparseMoeBlock, rotate_half, apply_rotary_pos_emb **Declarations:** `LagunaRMSNorm` (L47), `LagunaRotaryEmbedding` (L67), `LagunaMLP` (L130), `LagunaTopKRouter` (L147), `LagunaExperts` (L179), `LagunaSparseMoeBlock` (L218), `rotate_half` (L241), `apply_rotary_pos_emb` (L249), `repeat_kv` (L287), `eager_attention_forward` (L299), `LagunaAttention` (L324), `LagunaDecoderLayer` (L413) … 4 more top-level declarations. |
| [`src/transformers/models/laguna/modular_laguna.py`#L51](../../../../OSS/transformers/src/transformers/models/laguna/modular_laguna.py#L51) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LagunaConfig` (L51), `LagunaRMSNorm` (L180), `LagunaRotaryEmbedding` (L184), `LagunaMLP` (L216), `LagunaTopKRouter` (L220), `LagunaExperts` (L247), `LagunaSparseMoeBlock` (L251), `LagunaAttention` (L273), `LagunaDecoderLayer` (L346), `LagunaPreTrainedModel` (L359), `LagunaModel` (L374), `LagunaForCausalLM` (L439). |
| [`tests/models/laguna/__init__.py`](../../../../OSS/transformers/tests/models/laguna/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/laguna/test_modeling_laguna.py`#L37](../../../../OSS/transformers/tests/models/laguna/test_modeling_laguna.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LagunaModelTester` (L37), `LagunaModelTest` (L52), `LagunaIntegrationTest` (L93). |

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
