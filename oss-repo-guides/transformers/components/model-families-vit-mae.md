# Vit Mae model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vit_mae.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/vit_mae.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ViTMAE` (L25), `Notes` (L67), `Resources` (L72), `ViTMAEConfig` (L76), `ViTMAEModel` (L80), `ViTMAEForPreTraining` (L85). |
| [`src/transformers/models/vit_mae/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vit_mae/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vit_mae/configuration_vit_mae.py`#L24](../../../../OSS/transformers/src/transformers/models/vit_mae/configuration_vit_mae.py#L24) | ViT MAE model configuration; key declarations: ViTMAEConfig **Declarations:** `ViTMAEConfig` (L24). |
| [`src/transformers/models/vit_mae/convert_vit_mae_to_pytorch.py`#L26](../../../../OSS/transformers/src/transformers/models/vit_mae/convert_vit_mae_to_pytorch.py#L26) | Convert ViT MAE checkpoints from the original repository: https://github.com/facebookresearch/mae; key declarations: rename_key, convert_state_dict, convert_vit_mae_checkpoint **Declarations:** `rename_key` (L26), `convert_state_dict` (L69), `convert_vit_mae_checkpoint` (L105). |
| [`src/transformers/models/vit_mae/modeling_vit_mae.py`#L46](../../../../OSS/transformers/src/transformers/models/vit_mae/modeling_vit_mae.py#L46) | mask (`torch.Tensor` of shape `(batch_size, sequence_length)`):
    Tensor indicating which patches are masked (1) and which are not (0).
ids_restore (`torch.LongTensor` of shape `(batch_size, sequence_length)`):
    Ten; key declarations: ViTMAEModelOutput, ViTMAEDecoderOutput, ViTMAEForPreTrainingOutput, ViTMAEPatchEmbeddings, build_2d_sinusoidal_position_embedding, ViTMAEEmbeddings, eager_attention_forward, ViTMAEAttention **Declarations:** `ViTMAEModelOutput` (L46), `ViTMAEDecoderOutput` (L67), `ViTMAEForPreTrainingOutput` (L84), `ViTMAEPatchEmbeddings` (L104), `build_2d_sinusoidal_position_embedding` (L134), `ViTMAEEmbeddings` (L184), `eager_attention_forward` (L332), `ViTMAEAttention` (L360), `ViTMAEMLP` (L409), `ViTMAELayer` (L425), `ViTMAEDecoder` (L457), `ViTMAEPreTrainedModel` (L584) … 2 more top-level declarations. |
| [`src/transformers/models/vit_mae/modular_vit_mae.py`#L44](../../../../OSS/transformers/src/transformers/models/vit_mae/modular_vit_mae.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `build_2d_sinusoidal_position_embedding` (L44), `ViTMAEModelOutput` (L100), `ViTMAEDecoderOutput` (L121), `ViTMAEForPreTrainingOutput` (L138), `ViTMAEPatchEmbeddings` (L158), `ViTMAEEmbeddings` (L162), `ViTMAEAttention` (L270), `ViTMAEMLP` (L274), `ViTMAELayer` (L278), `ViTMAEDecoder` (L282), `ViTMAEPreTrainedModel` (L409), `ViTMAEModel` (L424) … 1 more top-level declarations. |
| [`tests/models/vit_mae/__init__.py`](../../../../OSS/transformers/tests/models/vit_mae/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vit_mae/test_modeling_vit_mae.py`#L56](../../../../OSS/transformers/tests/models/vit_mae/test_modeling_vit_mae.py#L56) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ViTMAEModelTester` (L56), `ViTMAEModelTest` (L173), `prepare_img` (L460), `ViTMAEModelIntegrationTest` (L467). |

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
