# D Fine model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/d_fine.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/d_fine.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `D-FINE` (L18), `Overview` (L20), `Usage tips` (L33), `DFineConfig` (L67), `DFineModel` (L71), `DFineForObjectDetection` (L76). |
| [`src/transformers/models/d_fine/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/d_fine/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/d_fine/configuration_d_fine.py`#L31](../../../../OSS/transformers/src/transformers/models/d_fine/configuration_d_fine.py#L31) | initializer_bias_prior_prob (`float`, *optional*):
    The prior probability used by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.
    If `None`, `prior_prob` computed as `prior_prob =; key declarations: DFineConfig **Declarations:** `DFineConfig` (L31). |
| [`src/transformers/models/d_fine/convert_d_fine_original_pytorch_checkpoint_to_hf.py`#L35](../../../../OSS/transformers/src/transformers/models/d_fine/convert_d_fine_original_pytorch_checkpoint_to_hf.py#L35) | Copy/paste/tweak model's weights to our D-FINE structure.; key declarations: get_d_fine_config, load_original_state_dict, convert_old_keys_to_new_keys, read_in_q_k_v, prepare_img, convert_d_fine_checkpoint **Declarations:** `get_d_fine_config` (L35), `load_original_state_dict` (L155), `convert_old_keys_to_new_keys` (L322), `read_in_q_k_v` (L333), `prepare_img` (L380), `convert_d_fine_checkpoint` (L389). |
| [`src/transformers/models/d_fine/modeling_d_fine.py`#L53](../../../../OSS/transformers/src/transformers/models/d_fine/modeling_d_fine.py#L53) | intermediate_hidden_states (`torch.Tensor` of shape `(batch_size, config.decoder_layers, num_queries, hidden_size)`):
    Stacked intermediate hidden states (output of each layer of the decoder).
intermediate_logits (`to; key declarations: DFineDecoderOutput, DFineMLP, DFineGate, DFineFrozenBatchNorm2d, multi_scale_deformable_attention_v2, DFineMultiscaleDeformableAttention, DFineConvNormLayer, DFineRepVggBlock **Declarations:** `DFineDecoderOutput` (L53), `DFineMLP` (L82), `DFineGate` (L98), `DFineFrozenBatchNorm2d` (L112), `multi_scale_deformable_attention_v2` (L151), `DFineMultiscaleDeformableAttention` (L225), `DFineConvNormLayer` (L317), `DFineRepVggBlock` (L349), `DFineCSPRepLayer` (L368), `DFineRepNCSPELAN4` (L399), `DFineSCDown` (L430), `eager_attention_forward` (L449) … 12 more top-level declarations. |
| [`src/transformers/models/d_fine/modular_d_fine.py`#L56](../../../../OSS/transformers/src/transformers/models/d_fine/modular_d_fine.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DFineConfig` (L56), `DFineDecoderOutput` (L264), `weighting_function` (L268), `distance2bbox` (L292), `DFineMLP` (L317), `DFineGate` (L333), `DFineFrozenBatchNorm2d` (L347), `DFineMultiscaleDeformableAttention` (L351), `DFineConvNormLayer` (L443), `DFineRepVggBlock` (L467), `DFineCSPRepLayer` (L475), `DFineRepNCSPELAN4` (L506) … 12 more top-level declarations. |
| [`tests/models/d_fine/__init__.py`](../../../../OSS/transformers/tests/models/d_fine/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/d_fine/test_modeling_d_fine.py`#L60](../../../../OSS/transformers/tests/models/d_fine/test_modeling_d_fine.py#L60) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DFineModelTester` (L60), `DFineModelTest` (L288), `prepare_img` (L753), `DFineModelIntegrationTest` (L761). |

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
