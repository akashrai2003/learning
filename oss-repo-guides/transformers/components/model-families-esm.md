# Esm model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 20

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/esm.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/esm.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ESM` (L18), `Overview` (L21), `Usage tips` (L85), `Resources` (L90), `EsmConfig` (L96), `EsmTokenizer` (L101). |
| [`src/transformers/models/esm/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/esm/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/esm/configuration_esm.py`#L29](../../../../OSS/transformers/src/transformers/models/esm/configuration_esm.py#L29) | ESM model configuration; key declarations: StructureModuleConfig, TrunkConfig, EsmFoldConfig, EsmConfig, get_default_vocab_list **Declarations:** `StructureModuleConfig` (L29), `TrunkConfig` (L82), `EsmFoldConfig` (L133), `EsmConfig` (L157), `get_default_vocab_list` (L242). |
| [`src/transformers/models/esm/convert_esm.py`#L76](../../../../OSS/transformers/src/transformers/models/esm/convert_esm.py#L76) | Convert ESM checkpoint.; key declarations: get_esmfold_tokenizer, transfer_and_check_weights, convert_esm_checkpoint_to_pytorch **Declarations:** `get_esmfold_tokenizer` (L76), `transfer_and_check_weights` (L86), `convert_esm_checkpoint_to_pytorch` (L94). |
| [`src/transformers/models/esm/modeling_esm.py`#L47](../../../../OSS/transformers/src/transformers/models/esm/modeling_esm.py#L47) | PyTorch ESM model.; key declarations: rotate_half, apply_rotary_pos_emb, gelu, symmetrize, average_product_correct, EsmRotaryEmbedding, EsmContactPredictionHead, EsmEmbeddings **Declarations:** `rotate_half` (L47), `apply_rotary_pos_emb` (L55), `gelu` (L81), `symmetrize` (L88), `average_product_correct` (L93), `EsmRotaryEmbedding` (L105), `EsmContactPredictionHead` (L154), `EsmEmbeddings` (L189), `eager_attention_forward` (L283), `EsmSelfAttention` (L312), `EsmSelfOutput` (L390), `EsmAttention` (L403) … 12 more top-level declarations. |
| [`src/transformers/models/esm/modeling_esmfold.py`#L61](../../../../OSS/transformers/src/transformers/models/esm/modeling_esmfold.py#L61) | frames (`torch.Tensor`):
    Output frames.
sidechain_frames (`torch.Tensor`):
    Output sidechain frames.
unnormalized_angles (`torch.Tensor`):
    Predicted unnormalized backbone and side chain torsion angles.
angles ; key declarations: EsmForProteinFoldingOutput, is_fp16_enabled, is_deepspeed_initialized, collate_dense_tensors, flatten_final_dims, permute_final_dims, dict_multimap, EsmFoldLinear **Declarations:** `EsmForProteinFoldingOutput` (L61), `is_fp16_enabled` (L138), `is_deepspeed_initialized` (L147), `collate_dense_tensors` (L160), `flatten_final_dims` (L183), `permute_final_dims` (L187), `dict_multimap` (L193), `EsmFoldLinear` (L206), `EsmFoldLayerNorm` (L252), `softmax_no_cast` (L274), `EsmFoldAttention` (L288), `EsmFoldTriangleAttention` (L440) … 12 more top-level declarations. |
| [`src/transformers/models/esm/openfold_utils/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/esm/openfold_utils/chunk_utils.py`#L25](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/chunk_utils.py#L25) | Produces an ordered sequence of tensor slices that, when used in sequence on a tensor with shape dims, yields
tensors that contain every leaf in the contiguous range [start, end]. Care is taken to yield a short sequence ; key declarations: _fetch_dims, _flat_idx_to_idx, _get_minimal_slice_set, _chunk_slice, chunk_layer, ChunkSizeTuner **Declarations:** `_fetch_dims` (L25), `_flat_idx_to_idx` (L42), `_get_minimal_slice_set` (L52), `_chunk_slice` (L167), `chunk_layer` (L195), `ChunkSizeTuner` (L315). |
| [`src/transformers/models/esm/openfold_utils/data_transforms.py`#L24](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/data_transforms.py#L24) | Construct denser atom positions (14 dimensions instead of 37).; key declarations: make_atom14_masks, make_atom14_masks_np **Declarations:** `make_atom14_masks` (L24), `make_atom14_masks_np` (L87). |
| [`src/transformers/models/esm/openfold_utils/feats.py`#L28](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/feats.py#L28) | Python implementation/support module; key declarations: pseudo_beta_fn, pseudo_beta_fn, pseudo_beta_fn, atom14_to_atom37, build_template_angle_feat, build_template_pair_feat, build_extra_msa_feat, torsion_angles_to_frames **Declarations:** `pseudo_beta_fn` (L28), `pseudo_beta_fn` (L32), `pseudo_beta_fn` (L37), `atom14_to_atom37` (L58), `build_template_angle_feat` (L71), `build_template_pair_feat` (L89), `build_extra_msa_feat` (L150), `torsion_angles_to_frames` (L160), `frames_and_literature_positions_to_atom14_pos` (L222). |
| [`src/transformers/models/esm/openfold_utils/loss.py`#L20](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/loss.py#L20) | Computes aligned confidence metrics from logits.

Args:
  logits: [*, num_res, num_res, num_bins] the logits output from
    PredictedAlignedErrorHead.
  max_bin: Maximum bin value
  no_bins: Number of bins
Returns:
  al; key declarations: _calculate_bin_centers, _calculate_expected_aligned_error, compute_predicted_aligned_error, compute_tm **Declarations:** `_calculate_bin_centers` (L20), `_calculate_expected_aligned_error` (L27), `compute_predicted_aligned_error` (L38), `compute_tm` (L73). |
| [`src/transformers/models/esm/openfold_utils/protein.py`#L35](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/protein.py#L35) | Protein data type.; key declarations: Protein, from_proteinnet_string, get_pdb_headers, add_pdb_headers, to_pdb, ideal_atom_mask, from_prediction **Declarations:** `Protein` (L35), `from_proteinnet_string` (L72), `get_pdb_headers` (L121), `add_pdb_headers` (L141), `to_pdb` (L191), `ideal_atom_mask` (L284), `from_prediction` (L299). |
| [`src/transformers/models/esm/openfold_utils/residue_constants.py`#L387](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/residue_constants.py#L387) | Constants used in AlphaFold.; key declarations: map_structure_with_atom_order, load_stereo_chemical_props, sequence_to_onehot, _make_standard_atom_mask, chi_angle_atom, _make_rigid_transformation_4x4, _make_rigid_group_constants, make_atom14_dists_bounds **Declarations:** `map_structure_with_atom_order` (L387), `load_stereo_chemical_props` (L402), `sequence_to_onehot` (L602), `_make_standard_atom_mask` (L748), `chi_angle_atom` (L766), `_make_rigid_transformation_4x4` (L808), `_make_rigid_group_constants` (L837), `make_atom14_dists_bounds` (L911), `_make_atom14_ambiguity_feats` (L963), `aatype_to_str_sequence` (L978). |
| [`src/transformers/models/esm/openfold_utils/rigid_utils.py`#L26](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/rigid_utils.py#L26) | Performs matrix multiplication of two rotation matrix tensors. Written out by hand to avoid AMP downcasting.

Args:
    a: [*, 3, 3] left multiplicand
    b: [*, 3, 3] right multiplicand
Returns:
    The product ab; key declarations: rot_matmul, rot_vec_mul, identity_rot_mats, identity_trans, identity_quats, _to_mat, quat_to_rot, rot_to_quat **Declarations:** `rot_matmul` (L26), `rot_vec_mul` (L57), `identity_rot_mats` (L79), `identity_trans` (L94), `identity_quats` (L105), `_to_mat` (L124), `quat_to_rot` (L145), `rot_to_quat` (L168), `_get_quat` (L224), `quat_multiply` (L228), `quat_multiply_by_vec` (L235), `invert_rot_mat` (L242) … 3 more top-level declarations. |
| [`src/transformers/models/esm/openfold_utils/tensor_utils.py`#L25](../../../../OSS/transformers/src/transformers/models/esm/openfold_utils/tensor_utils.py#L25) | Python implementation/support module; key declarations: add, permute_final_dims, flatten_final_dims, masked_mean, pts_to_distogram, dict_multimap, one_hot, batched_gather **Declarations:** `add` (L25), `permute_final_dims` (L36), `flatten_final_dims` (L42), `masked_mean` (L46), `pts_to_distogram` (L51), `dict_multimap` (L59), `one_hot` (L72), `batched_gather` (L79), `dict_map` (L97), `tree_map` (L111), `tree_map` (L115), `tree_map` (L119) … 2 more top-level declarations. |
| [`src/transformers/models/esm/tokenization_esm.py`#L27](../../../../OSS/transformers/src/transformers/models/esm/tokenization_esm.py#L27) | Tokenization classes for ESM.; key declarations: load_vocab_file, EsmTokenizer **Declarations:** `load_vocab_file` (L27), `EsmTokenizer` (L33). |
| [`tests/models/esm/__init__.py`](../../../../OSS/transformers/tests/models/esm/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/esm/test_modeling_esm.py`#L50](../../../../OSS/transformers/tests/models/esm/test_modeling_esm.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EsmModelTester` (L50), `EsmModelTest` (L182), `EsmModelIntegrationTest` (L419). |
| [`tests/models/esm/test_modeling_esmfold.py`#L33](../../../../OSS/transformers/tests/models/esm/test_modeling_esmfold.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EsmFoldModelTester` (L33), `EsmFoldModelTest` (L151), `EsmModelIntegrationTest` (L233). |
| [`tests/models/esm/test_tokenization_esm.py`#L27](../../../../OSS/transformers/tests/models/esm/test_tokenization_esm.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ESMTokenizationTest` (L27). |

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

**Coverage note:** these 20 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
