# Eomt Dinov3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/eomt_dinov3.md`#L13](../../../../OSS/transformers/docs/source/en/model_doc/eomt_dinov3.md#L13) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `EoMT-DINOv3` (L13), `Overview` (L19), `Usage examples` (L47), `EomtDinov3Config` (L76), `EomtDinov3PreTrainedModel` (L80), `EomtDinov3ForUniversalSegmentation` (L85). |
| [`src/transformers/models/eomt_dinov3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/eomt_dinov3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/eomt_dinov3/configuration_eomt_dinov3.py`#L29](../../../../OSS/transformers/src/transformers/models/eomt_dinov3/configuration_eomt_dinov3.py#L29) | layerscale_value (`float`, *optional*, defaults to 1.0):
    Initial value for the LayerScale parameter.
num_upscale_blocks (`int`, *optional*, defaults to 2):
    Number of upsampling blocks used in the decoder or segme; key declarations: EomtDinov3Config **Declarations:** `EomtDinov3Config` (L29). |
| [`src/transformers/models/eomt_dinov3/convert_eomt_dinov3_to_hf.py`#L57](../../../../OSS/transformers/src/transformers/models/eomt_dinov3/convert_eomt_dinov3_to_hf.py#L57) | Conversion script for EoMT-DINOv3 checkpoints.

To convert one of the official checkpoints directly from the Hugging Face Hub you can run:

```bash
HF_TOKEN=your_token_here python -m transformers.models.eomt_dinov3.conve; key declarations: CheckpointSpec, _build_checkpoint_index, resolve_checkpoint_spec, print_checkpoint_catalog, _rename_delta_key, convert_delta_state_dict, map_dinov3_state_to_eomt, merge_backbone_weights **Declarations:** `CheckpointSpec` (L57), `_build_checkpoint_index` (L109), `resolve_checkpoint_spec` (L123), `print_checkpoint_catalog` (L131), `_rename_delta_key` (L164), `convert_delta_state_dict` (L179), `map_dinov3_state_to_eomt` (L195), `merge_backbone_weights` (L216), `build_eomt_config` (L232), `convert_checkpoint` (L279), `ensure_state_dict` (L307), `convert_model` (L313) … 9 more top-level declarations. |
| [`src/transformers/models/eomt_dinov3/modeling_eomt_dinov3.py`#L51](../../../../OSS/transformers/src/transformers/models/eomt_dinov3/modeling_eomt_dinov3.py#L51) | Rotates half the hidden dims of the input.; key declarations: rotate_half, eager_attention_forward, apply_rotary_pos_emb, EomtDinov3Attention, EomtDinov3Embeddings, EomtDinov3MLP, EomtDinov3GatedMLP, EomtDinov3DropPath **Declarations:** `rotate_half` (L51), `eager_attention_forward` (L58), `apply_rotary_pos_emb` (L86), `EomtDinov3Attention` (L119), `EomtDinov3Embeddings` (L185), `EomtDinov3MLP` (L221), `EomtDinov3GatedMLP` (L235), `EomtDinov3DropPath` (L251), `EomtDinov3Layer` (L275), `EomtDinov3LayerScale` (L323), `get_patches_center_coordinates` (L333), `augment_patches_center_coordinates` (L361) … 12 more top-level declarations. |
| [`src/transformers/models/eomt_dinov3/modular_eomt_dinov3.py`#L48](../../../../OSS/transformers/src/transformers/models/eomt_dinov3/modular_eomt_dinov3.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `EomtDinov3Config` (L48), `EomtDinov3Attention` (L129), `EomtDinov3Embeddings` (L133), `EomtDinov3Layer` (L139), `EomtDinov3LayerScale` (L143), `EomtDinov3RotaryEmbedding` (L148), `EomtDinov3Loss` (L184), `EomtDinov3ForUniversalSegmentationOutput` (L188), `EomtDinov3PreTrainedModel` (L192), `EomtDinov3ForUniversalSegmentation` (L223). |
| [`tests/models/eomt_dinov3/__init__.py`](../../../../OSS/transformers/tests/models/eomt_dinov3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/eomt_dinov3/test_modeling_eomt_dinov3.py`#L39](../../../../OSS/transformers/tests/models/eomt_dinov3/test_modeling_eomt_dinov3.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EomtDinov3ForUniversalSegmentationTester` (L39), `EomtDinov3ForUniversalSegmentationTest` (L107), `EomtDinov3ForUniversalSegmentationIntegrationTest` (L210). |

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
