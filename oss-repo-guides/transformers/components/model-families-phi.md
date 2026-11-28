# Phi model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/phi.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/phi.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Phi` (L25), `Notes` (L94), `PhiConfig` (L118), `PhiModel` (L122), `PhiForCausalLM` (L127), `PhiForSequenceClassification` (L133). |
| [`src/transformers/models/phi/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/phi/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/phi/configuration_phi.py`#L26](../../../../OSS/transformers/src/transformers/models/phi/configuration_phi.py#L26) | Phi model configuration; key declarations: PhiConfig **Declarations:** `PhiConfig` (L26). |
| [`src/transformers/models/phi/convert_phi_weights_to_hf.py`#L58](../../../../OSS/transformers/src/transformers/models/phi/convert_phi_weights_to_hf.py#L58) | Weights conversion script for Phi

This script downloads both Phi-1 and Phi-1.5 checkpoints to "checkpoint_path" and then converts the weights to
HugfgingFace model's format and saves them in "pytorch_dump_folder_path".
; key declarations: convert_weights, _download, convert_phi_weights **Declarations:** `convert_weights` (L58), `_download` (L93), `convert_phi_weights` (L104). |
| [`src/transformers/models/phi/modeling_phi.py`#L33](../../../../OSS/transformers/src/transformers/models/phi/modeling_phi.py#L33) | Rotates half the hidden dims of the input.; key declarations: PhiRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, PhiAttention, PhiMLP, PhiDecoderLayer **Declarations:** `PhiRotaryEmbedding` (L33), `rotate_half` (L81), `apply_rotary_pos_emb` (L89), `repeat_kv` (L114), `eager_attention_forward` (L126), `PhiAttention` (L152), `PhiMLP` (L238), `PhiDecoderLayer` (L253), `PhiPreTrainedModel` (L294), `PhiModel` (L312), `PhiForCausalLM` (L390), `PhiForSequenceClassification` (L464) … 1 more top-level declarations. |
| [`src/transformers/models/phi/modular_phi.py`#L39](../../../../OSS/transformers/src/transformers/models/phi/modular_phi.py#L39) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PhiRotaryEmbedding` (L39), `PhiAttention` (L61), `PhiMLP` (L139), `PhiDecoderLayer` (L143), `PhiPreTrainedModel` (L183), `PhiModel` (L190), `PhiForCausalLM` (L259), `PhiForSequenceClassification` (L265), `PhiForTokenClassification` (L269). |
| [`tests/models/phi/__init__.py`](../../../../OSS/transformers/tests/models/phi/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/phi/test_modeling_phi.py`#L39](../../../../OSS/transformers/tests/models/phi/test_modeling_phi.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PhiModelTester` (L39), `PhiModelTest` (L45), `PhiIntegrationTest` (L64). |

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
