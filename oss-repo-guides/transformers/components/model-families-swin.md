# Swin model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/swin.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/swin.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Swin Transformer` (L19), `Notes` (L82), `SwinConfig` (L87), `SwinModel` (L91), `SwinForMaskedImageModeling` (L96), `SwinForImageClassification` (L101). |
| [`src/transformers/models/swin/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/swin/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/swin/configuration_swin.py`#L25](../../../../OSS/transformers/src/transformers/models/swin/configuration_swin.py#L25) | Swin Transformer model configuration; key declarations: SwinConfig **Declarations:** `SwinConfig` (L25). |
| [`src/transformers/models/swin/convert_swin_simmim_to_pytorch.py`#L28](../../../../OSS/transformers/src/transformers/models/swin/convert_swin_simmim_to_pytorch.py#L28) | Convert Swin SimMIM checkpoints from the original repository.

URL: https://github.com/microsoft/Swin-Transformer/blob/main/MODELHUB.md#simmim-pretrained-swin-v1-models; key declarations: get_swin_config, rename_key, convert_state_dict, convert_swin_checkpoint **Declarations:** `get_swin_config` (L28), `rename_key` (L52), `convert_state_dict` (L85), `convert_swin_checkpoint` (L123). |
| [`src/transformers/models/swin/convert_swin_timm_to_pytorch.py`#L14](../../../../OSS/transformers/src/transformers/models/swin/convert_swin_timm_to_pytorch.py#L14) | Python implementation/support module; key declarations: get_swin_config, rename_key, convert_state_dict, convert_swin_checkpoint **Declarations:** `get_swin_config` (L14), `rename_key` (L60), `convert_state_dict` (L93), `convert_swin_checkpoint` (L131). |
| [`src/transformers/models/swin/modeling_swin.py`#L42](../../../../OSS/transformers/src/transformers/models/swin/modeling_swin.py#L42) | Stochastic depth (DropPath) per sample, for residual blocks.

Identity when ``drop_prob`` is 0 or outside training. See `Deep Networks with Stochastic Depth
<https://arxiv.org/abs/1603.09382>`_.; key declarations: SwinDropPath, SwinEncoderOutput, SwinModelOutput, SwinMaskedImageModelingOutput, SwinImageClassifierOutput, SwinEmbeddings, SwinPatchEmbeddings, SwinPatchMerging **Declarations:** `SwinDropPath` (L42), `SwinEncoderOutput` (L72), `SwinModelOutput` (L94), `SwinMaskedImageModelingOutput` (L119), `SwinImageClassifierOutput` (L146), `SwinEmbeddings` (L167), `SwinPatchEmbeddings` (L247), `SwinPatchMerging` (L289), `SwinRelativePositionBias` (L329), `eager_attention_forward` (L373), `SwinAttention` (L401), `SwinMLP` (L471) … 10 more top-level declarations. |
| [`src/transformers/models/swin/modular_swin.py`#L48](../../../../OSS/transformers/src/transformers/models/swin/modular_swin.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SwinDropPath` (L48), `SwinEncoderOutput` (L78), `SwinModelOutput` (L100), `SwinMaskedImageModelingOutput` (L125), `SwinImageClassifierOutput` (L152), `window_partition` (L173), `window_reverse` (L185), `SwinEmbeddings` (L195), `SwinPatchEmbeddings` (L275), `SwinPatchMerging` (L317), `SwinRelativePositionBias` (L357), `SwinAttention` (L401) … 9 more top-level declarations. |
| [`tests/models/swin/__init__.py`](../../../../OSS/transformers/tests/models/swin/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/swin/test_modeling_swin.py`#L44](../../../../OSS/transformers/tests/models/swin/test_modeling_swin.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SwinModelTester` (L44), `SwinModelTest` (L211), `SwinModelIntegrationTest` (L461), `SwinBackboneTest` (L510). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
