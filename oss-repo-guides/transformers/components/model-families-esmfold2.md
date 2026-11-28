# Esmfold2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/esmfold2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/esmfold2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ESMFold2` (L18), `Overview` (L20), `Usage example` (L29), `The ESMC backbone is bundled in the checkpoint and loaded with the model.` (L36), `bf16 is the recommended inference precision.` (L37), ``forward` vs `fold`` (L53). |
| [`src/transformers/models/esmfold2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/esmfold2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/esmfold2/configuration_esmfold2.py`#L35](../../../../OSS/transformers/src/transformers/models/esmfold2/configuration_esmfold2.py#L35) | ESMFold2 model configuration.; key declarations: EsmFold2AtomEncoderConfig, EsmFold2DiffusionModuleConfig, EsmFold2StructureHeadConfig, EsmFold2ConfidenceHeadConfig, EsmFold2MsaEncoderConfig, EsmFold2LmEncoderConfig, EsmFold2Config **Declarations:** `EsmFold2AtomEncoderConfig` (L35), `EsmFold2DiffusionModuleConfig` (L91), `EsmFold2StructureHeadConfig` (L150), `EsmFold2ConfidenceHeadConfig` (L205), `EsmFold2MsaEncoderConfig` (L240), `EsmFold2LmEncoderConfig` (L275), `EsmFold2Config` (L292). |
| [`src/transformers/models/esmfold2/convert_esmfold2_checkpoint.py`#L229](../../../../OSS/transformers/src/transformers/models/esmfold2/convert_esmfold2_checkpoint.py#L229) | Bundle a research ESMFold2 checkpoint and its ESMC backbone into one transformers checkpoint.; key declarations: _read_json, _get_path, _leaf_paths, _swiglu_width, _derive_widths, build_legacy_config, _resolve_dir, _load_state_dict **Declarations:** `_read_json` (L229), `_get_path` (L234), `_leaf_paths` (L241), `_swiglu_width` (L249), `_derive_widths` (L254), `build_legacy_config` (L290), `_resolve_dir` (L318), `_load_state_dict` (L322), `build_config` (L332), `rename_trunk_keys` (L339), `_nest_diffusion_layers` (L356), `_standardize_attention_keys` (L385) … 5 more top-level declarations. |
| [`src/transformers/models/esmfold2/generation_esmfold2.py`#L36](../../../../OSS/transformers/src/transformers/models/esmfold2/generation_esmfold2.py#L36) | Generation / inference loop for ESMFold2, kept out of the modeling file.

``EsmFold2Model.forward`` runs the folding trunk; this mixin owns the diffusion sampling loop that
turns its pair representation into 3D coordinat; key declarations: _random_rotations, _center_random_augmentation, _weighted_rigid_align, EsmFold2FoldingMixin **Declarations:** `_random_rotations` (L36), `_center_random_augmentation` (L60), `_weighted_rigid_align` (L84), `EsmFold2FoldingMixin` (L100). |
| [`src/transformers/models/esmfold2/modeling_esmfold2.py`#L45](../../../../OSS/transformers/src/transformers/models/esmfold2/modeling_esmfold2.py#L45) | Featurized reference-conformer atom inputs, bundled so the atom stack takes one argument.

Taken as one argument by [`EsmFold2Model.forward`], holding the raw featurizer tensors.
``EsmFold2Model._prepare_features`` then ; key declarations: EsmFold2AtomInputs, EsmFold2DenoiserConditioning, EsmFold2LayerNorm, EsmFold2RMSNorm, EsmFold2Transition, EsmFold2AdaptiveLayerNorm, EsmFold2FourierEmbedding, EsmFold2SwiGLU **Declarations:** `EsmFold2AtomInputs` (L45), `EsmFold2DenoiserConditioning` (L79), `EsmFold2LayerNorm` (L99), `EsmFold2RMSNorm` (L108), `EsmFold2Transition` (L125), `EsmFold2AdaptiveLayerNorm` (L150), `EsmFold2FourierEmbedding` (L172), `EsmFold2SwiGLU` (L189), `rotate_half` (L211), `repeat_kv` (L218), `eager_attention_forward` (L230), `apply_rotary_pos_emb` (L255) … 12 more top-level declarations. |
| [`src/transformers/models/esmfold2/modular_esmfold2.py`#L42](../../../../OSS/transformers/src/transformers/models/esmfold2/modular_esmfold2.py#L42) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `EsmFold2AtomInputs` (L42), `EsmFold2DenoiserConditioning` (L76), `EsmFold2LayerNorm` (L96), `EsmFold2RMSNorm` (L105), `EsmFold2Transition` (L109), `EsmFold2AdaptiveLayerNorm` (L134), `EsmFold2FourierEmbedding` (L156), `EsmFold2SwiGLU` (L173), `apply_rotary_pos_emb` (L187), `EsmFold2AtomAttention` (L210), `EsmFold2AtomLayer` (L275), `EsmFold2RotaryEmbedding` (L310) … 12 more top-level declarations. |
| [`src/transformers/models/esmfold2/protein_utils.py`#L366](../../../../OSS/transformers/src/transformers/models/esmfold2/protein_utils.py#L366) | Self-contained protein featurization for ESMFold2 inference.; key declarations: _encode_atom_name, prepare_protein_features, _decode_atom_name, _rank_samples, _pdb_atom_line, _pdb_terminator_line, output_to_pdb **Declarations:** `_encode_atom_name` (L366), `prepare_protein_features` (L371), `_decode_atom_name` (L484), `_rank_samples` (L489), `_pdb_atom_line` (L499), `_pdb_terminator_line` (L524), `output_to_pdb` (L529). |
| [`tests/models/esmfold2/__init__.py`](../../../../OSS/transformers/tests/models/esmfold2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/esmfold2/test_modeling_esmfold2.py`#L48](../../../../OSS/transformers/tests/models/esmfold2/test_modeling_esmfold2.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `get_tiny_config` (L48), `EsmFold2ConfigTester` (L111), `EsmFold2ConfigTest` (L118), `EsmFold2ModelTest` (L167), `EsmFold2IntegrationTest` (L504). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
