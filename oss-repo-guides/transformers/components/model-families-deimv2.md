# Deimv2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deimv2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/deimv2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DEIMv2` (L18), `Overview` (L20), `Usage` (L31), `Deimv2Config` (L56), `Deimv2Model` (L60), `Deimv2ForObjectDetection` (L65). |
| [`src/transformers/models/deimv2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deimv2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deimv2/configuration_deimv2.py`#L32](../../../../OSS/transformers/src/transformers/models/deimv2/configuration_deimv2.py#L32) | initializer_bias_prior_prob (`float`, *optional*):
    The prior probability used by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.
    If `None`, `prior_prob` computed as `prior_prob =; key declarations: Deimv2Config **Declarations:** `Deimv2Config` (L32). |
| [`src/transformers/models/deimv2/convert_deimv2_original_pytorch_checkpoint_to_hf.py`#L102](../../../../OSS/transformers/src/transformers/models/deimv2/convert_deimv2_original_pytorch_checkpoint_to_hf.py#L102) | Copy/paste/tweak model's weights to our Deimv2 structure.; key declarations: get_deimv2_config, convert_old_keys_to_new_keys, read_in_q_k_v, split_swiglu_fused_weights, strip_dinov3_model_prefix, read_in_q_k_v_vit, load_original_state_dict, prepare_img **Declarations:** `get_deimv2_config` (L102), `convert_old_keys_to_new_keys` (L494), `read_in_q_k_v` (L533), `split_swiglu_fused_weights` (L575), `strip_dinov3_model_prefix` (L590), `read_in_q_k_v_vit` (L598), `load_original_state_dict` (L620), `prepare_img` (L626), `convert_deimv2_checkpoint` (L634). |
| [`src/transformers/models/deimv2/modeling_deimv2.py`#L55](../../../../OSS/transformers/src/transformers/models/deimv2/modeling_deimv2.py#L55) | intermediate_hidden_states (`torch.Tensor` of shape `(batch_size, config.decoder_layers, num_queries, hidden_size)`):
    Stacked intermediate hidden states (output of each layer of the decoder).
intermediate_logits (`to; key declarations: Deimv2DecoderOutput, Deimv2ModelOutput, Deimv2EncoderOutput, Deimv2RMSNorm, Deimv2SwiGLUFFN, Deimv2Gate, Deimv2MLP, multi_scale_deformable_attention_v2 **Declarations:** `Deimv2DecoderOutput` (L55), `Deimv2ModelOutput` (L90), `Deimv2EncoderOutput` (L149), `Deimv2RMSNorm` (L161), `Deimv2SwiGLUFFN` (L181), `Deimv2Gate` (L195), `Deimv2MLP` (L209), `multi_scale_deformable_attention_v2` (L225), `Deimv2MultiscaleDeformableAttention` (L299), `Deimv2ConvNormLayer` (L391), `Deimv2RepVggBlock` (L423), `Deimv2CSPRepLayer` (L442) … 12 more top-level declarations. |
| [`src/transformers/models/deimv2/modular_deimv2.py`#L61](../../../../OSS/transformers/src/transformers/models/deimv2/modular_deimv2.py#L61) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Deimv2Config` (L61), `Deimv2DecoderOutput` (L192), `Deimv2ModelOutput` (L196), `Deimv2EncoderOutput` (L207), `Deimv2RMSNorm` (L218), `Deimv2SwiGLUFFN` (L222), `Deimv2Gate` (L232), `Deimv2MLP` (L238), `Deimv2MultiscaleDeformableAttention` (L242), `Deimv2ConvNormLayer` (L246), `Deimv2RepVggBlock` (L250), `Deimv2CSPRepLayer` (L254) … 12 more top-level declarations. |
| [`tests/models/deimv2/__init__.py`](../../../../OSS/transformers/tests/models/deimv2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deimv2/test_modeling_deimv2.py`#L63](../../../../OSS/transformers/tests/models/deimv2/test_modeling_deimv2.py#L63) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Deimv2ModelTester` (L63), `Deimv2ModelTest` (L287), `Deimv2LiteEncoderModelTester` (L647), `Deimv2LiteEncoderModelTest` (L864), `Deimv2DINOv3ModelTester` (L980), `Deimv2DINOv3ModelTest` (L1202), `prepare_img` (L1578), `Deimv2ModelIntegrationTest` (L1590), `Deimv2LiteEncoderIntegrationTest` (L1644), `Deimv2DINOv3IntegrationTest` (L1678). |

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
