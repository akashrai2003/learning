# Mamba2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mamba2.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/mamba2.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Mamba 2` (L19), `Notes` (L83), `Mamba2Config` (L117), `Mamba2Model` (L121), `Mamba2LMHeadModel` (L126). |
| [`src/transformers/models/mamba2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mamba2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mamba2/configuration_mamba2.py`#L26](../../../../OSS/transformers/src/transformers/models/mamba2/configuration_mamba2.py#L26) | MAMBA2 configuration; key declarations: Mamba2Config **Declarations:** `Mamba2Config` (L26). |
| [`src/transformers/models/mamba2/convert_mamba2_ssm_checkpoint_to_pytorch.py`#L28](../../../../OSS/transformers/src/transformers/models/mamba2/convert_mamba2_ssm_checkpoint_to_pytorch.py#L28) | This script can be used to convert checkpoints provided in the `mamba2_ssm` library into the format provided in HuggingFace `transformers`. It depends on the `mamba2_ssm` package to be installed.; key declarations: load_state_dict_from_safetensors, load_state_dict_from_torch, convert_ssm_config_to_hf_config, load_and_save_tokenizer, convert_mamba2_checkpoint_file_to_huggingface_model_file **Declarations:** `load_state_dict_from_safetensors` (L28), `load_state_dict_from_torch` (L38), `convert_ssm_config_to_hf_config` (L42), `load_and_save_tokenizer` (L69), `convert_mamba2_checkpoint_file_to_huggingface_model_file` (L114). |
| [`src/transformers/models/mamba2/modeling_mamba2.py`#L45](../../../../OSS/transformers/src/transformers/models/mamba2/modeling_mamba2.py#L45) | Causal depthwise convolution of a linear attention layer, reading and updating its conv state in `cache`.
Layers list it in `use_kernelized_func`, so that `kernelize` can replace it, e.g. with a runtime that manages
the ; key declarations: Mamba2RMSNormGated, causal_conv1d_update, causal_conv1d_fn, causal_conv1d_forward, apply_mask_to_padding_states, pad_tensor_by_size, reshape_into_chunks, segment_sum **Declarations:** `Mamba2RMSNormGated` (L45), `causal_conv1d_update` (L67), `causal_conv1d_fn` (L87), `causal_conv1d_forward` (L110), `apply_mask_to_padding_states` (L162), `pad_tensor_by_size` (L174), `reshape_into_chunks` (L185), `segment_sum` (L205), `mamba2_selective_state_update` (L226), `mamba2_chunk_scan` (L288), `mamba2_scan_forward` (L396), `mamba2_split_conv1d_scan_combined` (L527) … 8 more top-level declarations. |
| [`src/transformers/models/mamba2/modular_mamba2.py`#L52](../../../../OSS/transformers/src/transformers/models/mamba2/modular_mamba2.py#L52) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `apply_mask_to_padding_states` (L52), `pad_tensor_by_size` (L64), `reshape_into_chunks` (L75), `segment_sum` (L95), `mamba2_selective_state_update` (L116), `mamba2_chunk_scan` (L178), `mamba2_scan_forward` (L286), `Mamba2RMSNormGated` (L416), `mamba2_split_conv1d_scan_combined` (L438), `Mamba2Mixer` (L473), `Mamba2RMSNorm` (L631), `Mamba2Block` (L635) … 5 more top-level declarations. |
| [`tests/models/mamba2/__init__.py`](../../../../OSS/transformers/tests/models/mamba2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mamba2/test_modeling_mamba2.py`#L42](../../../../OSS/transformers/tests/models/mamba2/test_modeling_mamba2.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Mamba2ConfigTester` (L42), `Mamba2ModelTester` (L65), `Mamba2ModelTest` (L292), `Mamba2IntegrationTest` (L464). |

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
