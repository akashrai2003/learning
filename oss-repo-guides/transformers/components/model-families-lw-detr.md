# Lw Detr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lw_detr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/lw_detr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LW-DETR` (L18), `prepare image for the model` (L74), `Resources` (L93), `LwDetrConfig` (L101), `LwDetrViTConfig` (L105), `LwDetrModel` (L109). |
| [`src/transformers/models/lw_detr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lw_detr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lw_detr/configuration_lw_detr.py`#L35](../../../../OSS/transformers/src/transformers/models/lw_detr/configuration_lw_detr.py#L35) | pretrain_image_size (`int`, *optional*, defaults to 224):
    The size (resolution) of each image during pretraining.
window_block_indices (`list[int]`, *optional*, defaults to `[]`):
    List of indices of blocks that s; key declarations: LwDetrViTConfig, LwDetrConfig **Declarations:** `LwDetrViTConfig` (L35), `LwDetrConfig` (L109). |
| [`src/transformers/models/lw_detr/convert_lw_detr_to_hf.py`#L192](../../../../OSS/transformers/src/transformers/models/lw_detr/convert_lw_detr_to_hf.py#L192) | Convert LW-DETR checkpoints from the original repository.

URL: https://huggingface.co/xbsu/LW-DETR/tree/main/pretrain_weights; key declarations: delete_positional_embeddings_keys, convert_old_keys_to_new_keys, backbone_read_in_q_k_v, read_in_q_k_v, get_model_config, get_backbone_projector_sampling_key_mapping, prepare_img, original_preprocess_image **Declarations:** `delete_positional_embeddings_keys` (L192), `convert_old_keys_to_new_keys` (L199), `backbone_read_in_q_k_v` (L216), `read_in_q_k_v` (L235), `get_model_config` (L251), `get_backbone_projector_sampling_key_mapping` (L275), `prepare_img` (L297), `original_preprocess_image` (L305), `test_models_outputs` (L316), `convert_lw_detr_checkpoint` (L406), `main` (L500). |
| [`src/transformers/models/lw_detr/modeling_lw_detr.py`#L45](../../../../OSS/transformers/src/transformers/models/lw_detr/modeling_lw_detr.py#L45) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: eager_attention_forward, repeat_kv, LwDetrViTAttention, LwDetrViTMlp, LwDetrViTLayer, LwDetrViTEmbeddings, LwDetrViTPreTrainedModel, LwDetrViTEncoder **Declarations:** `eager_attention_forward` (L45), `repeat_kv` (L70), `LwDetrViTAttention` (L82), `LwDetrViTMlp` (L134), `LwDetrViTLayer` (L152), `LwDetrViTEmbeddings` (L202), `LwDetrViTPreTrainedModel` (L291), `LwDetrViTEncoder` (L321), `LwDetrViTBackbone` (L341), `LwDetrConvNormLayer` (L425), `LwDetrRepVggBlock` (L454), `LwDetrC2FLayer` (L471) … 12 more top-level declarations. |
| [`src/transformers/models/lw_detr/modular_lw_detr.py`#L60](../../../../OSS/transformers/src/transformers/models/lw_detr/modular_lw_detr.py#L60) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LwDetrViTConfig` (L60), `LwDetrConfig` (L118), `LwDetrViTAttention` (L234), `LwDetrViTMlp` (L244), `LwDetrViTLayer` (L248), `LwDetrViTEmbeddings` (L298), `LwDetrViTPreTrainedModel` (L302), `LwDetrViTEncoder` (L330), `LwDetrViTBackbone` (L350), `LwDetrConvNormLayer` (L418), `LwDetrRepVggBlock` (L439), `LwDetrC2FLayer` (L456) … 12 more top-level declarations. |
| [`tests/models/lw_detr/__init__.py`](../../../../OSS/transformers/tests/models/lw_detr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lw_detr/test_modeling_lw_detr.py`#L56](../../../../OSS/transformers/tests/models/lw_detr/test_modeling_lw_detr.py#L56) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LwDetrVitModelTester` (L56), `LwDetrViTBackboneTest` (L152), `prepare_img` (L291), `LwDetrModelTester` (L296), `LwDetrModelTest` (L414), `LwDetrModelIntegrationTest` (L642). |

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
