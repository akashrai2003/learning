# Moshi model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/moshi.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/moshi.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Moshi` (L18), `Overview` (L25), `Tips` (L66), `How to use the model` (L70), `prepare user input audio` (L128), `prepare moshi input values - we suppose moshi didn't say anything while the user spoke` (L133). |
| [`src/transformers/models/moshi/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/moshi/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/moshi/configuration_moshi.py`#L26](../../../../OSS/transformers/src/transformers/models/moshi/configuration_moshi.py#L26) | Moshi model configuration; key declarations: MoshiDepthConfig, MoshiConfig **Declarations:** `MoshiDepthConfig` (L26), `MoshiConfig` (L92). |
| [`src/transformers/models/moshi/convert_moshi_transformers.py`#L38](../../../../OSS/transformers/src/transformers/models/moshi/convert_moshi_transformers.py#L38) | Convert Moshi checkpoints.; key declarations: assert_param_count, param_count, _grab_best_device, _preprocess_state_dict, _convert_model, convert_checkpoint **Declarations:** `assert_param_count` (L38), `param_count` (L44), `_grab_best_device` (L48), `_preprocess_state_dict` (L78), `_convert_model` (L110), `convert_checkpoint` (L198). |
| [`src/transformers/models/moshi/modeling_moshi.py`#L52](../../../../OSS/transformers/src/transformers/models/moshi/modeling_moshi.py#L52) | PyTorch Moshi model.; key declarations: MoshiConditionalGenerationGenerateOutput, MoshiCausalLMOutputWithPast, MoshiConditionalGenerationOutputWithPast, MoshiUnconditionalInput, MoshiRMSNorm, MoshiFlexibleLinear, MoshiLinear, MoshiRotaryEmbedding **Declarations:** `MoshiConditionalGenerationGenerateOutput` (L52), `MoshiCausalLMOutputWithPast` (L104), `MoshiConditionalGenerationOutputWithPast` (L131), `MoshiUnconditionalInput` (L170), `MoshiRMSNorm` (L190), `MoshiFlexibleLinear` (L209), `MoshiLinear` (L248), `MoshiRotaryEmbedding` (L267), `rotate_half` (L314), `apply_rotary_pos_emb` (L322), `MoshiGatingMLP` (L347), `repeat_kv` (L373) … 8 more top-level declarations. |
| [`tests/models/moshi/__init__.py`](../../../../OSS/transformers/tests/models/moshi/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/moshi/test_modeling_moshi.py`#L71](../../../../OSS/transformers/tests/models/moshi/test_modeling_moshi.py#L71) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_config_zero_init` (L71), `MoshiDecoderTester` (L82), `MoshiDecoderTest` (L143), `MoshiTester` (L362), `MoshiTest` (L483), `place_dict_on_device` (L801), `MoshiIntegrationTests` (L809). |
| [`tests/models/moshi/test_tokenization_moshi.py`#L41](../../../../OSS/transformers/tests/models/moshi/test_tokenization_moshi.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MoshiTokenizationTest` (L41), `MoshiIntegrationTest` (L310), `CommonSpmIntegrationTests` (L394). |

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
