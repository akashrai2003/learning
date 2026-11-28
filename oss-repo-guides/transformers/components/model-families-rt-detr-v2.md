# Rt Detr V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/rt_detr_v2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/rt_detr_v2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `RT-DETRv2` (L18), `Overview` (L21), `Usage tips` (L34), `Resources` (L78), `RTDetrV2Config` (L87), `RTDetrV2Model` (L91). |
| [`src/transformers/models/rt_detr_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/rt_detr_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/rt_detr_v2/configuration_rt_detr_v2.py`#L29](../../../../OSS/transformers/src/transformers/models/rt_detr_v2/configuration_rt_detr_v2.py#L29) | initializer_bias_prior_prob (`float`, *optional*):
    The prior probability used by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.
    If `None`, `prior_prob` computed as `prior_prob =; key declarations: RTDetrV2Config **Declarations:** `RTDetrV2Config` (L29). |
| [`src/transformers/models/rt_detr_v2/convert_rt_detr_v2_weights_to_hf.py`#L36](../../../../OSS/transformers/src/transformers/models/rt_detr_v2/convert_rt_detr_v2_weights_to_hf.py#L36) | Convert RT Detr V2 checkpoints with Timm backbone; key declarations: get_rt_detr_v2_config, convert_old_keys_to_new_keys, read_in_q_k_v, prepare_img, write_model_and_image_processor **Declarations:** `get_rt_detr_v2_config` (L36), `convert_old_keys_to_new_keys` (L162), `read_in_q_k_v` (L173), `prepare_img` (L212), `write_model_and_image_processor` (L220). |
| [`src/transformers/models/rt_detr_v2/modeling_rt_detr_v2.py`#L45](../../../../OSS/transformers/src/transformers/models/rt_detr_v2/modeling_rt_detr_v2.py#L45) | RTDetrV2 version of multiscale deformable attention, extending the base implementation
with improved offset handling and initialization.; key declarations: multi_scale_deformable_attention_v2, RTDetrV2MultiscaleDeformableAttention, RTDetrV2MLP, eager_attention_forward, RTDetrV2SelfAttention, RTDetrV2DecoderLayer, RTDetrV2PreTrainedModel, RTDetrV2DecoderOutput **Declarations:** `multi_scale_deformable_attention_v2` (L45), `RTDetrV2MultiscaleDeformableAttention` (L120), `RTDetrV2MLP` (L229), `eager_attention_forward` (L246), `RTDetrV2SelfAttention` (L274), `RTDetrV2DecoderLayer` (L340), `RTDetrV2PreTrainedModel` (L436), `RTDetrV2DecoderOutput` (L519), `inverse_sigmoid` (L548), `RTDetrV2Decoder` (L555), `RTDetrV2ModelOutput` (L670), `RTDetrV2FrozenBatchNorm2d` (L722) … 12 more top-level declarations. |
| [`src/transformers/models/rt_detr_v2/modular_rt_detr_v2.py`#L43](../../../../OSS/transformers/src/transformers/models/rt_detr_v2/modular_rt_detr_v2.py#L43) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `RTDetrV2Config` (L43), `multi_scale_deformable_attention_v2` (L210), `RTDetrV2MultiscaleDeformableAttention` (L285), `RTDetrV2DecoderLayer` (L394), `RTDetrV2PreTrainedModel` (L402), `RTDetrV2Decoder` (L410), `RTDetrV2Model` (L416), `RTDetrV2MLPPredictionHead` (L423), `RTDetrV2ForObjectDetection` (L427). |
| [`tests/models/rt_detr_v2/__init__.py`](../../../../OSS/transformers/tests/models/rt_detr_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/rt_detr_v2/test_modeling_rt_detr_v2.py`#L61](../../../../OSS/transformers/tests/models/rt_detr_v2/test_modeling_rt_detr_v2.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RTDetrV2ModelTester` (L61), `RTDetrV2ModelTest` (L225), `prepare_img` (L614), `RTDetrV2ModelIntegrationTest` (L622). |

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
