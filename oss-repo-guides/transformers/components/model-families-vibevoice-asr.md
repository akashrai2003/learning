# Vibevoice Asr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vibevoice_asr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/vibevoice_asr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VibeVoice ASR` (L18), `Overview` (L25), `Usage` (L47), `Speaker-timestamped transcription` (L51), `Prepare inputs using `apply_transcription_request`` (L64), `Apply model` (L69). |
| [`src/transformers/models/vibevoice_asr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vibevoice_asr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vibevoice_asr/configuration_vibevoice_asr.py`#L31](../../../../OSS/transformers/src/transformers/models/vibevoice_asr/configuration_vibevoice_asr.py#L31) | acoustic_tokenizer_encoder_config (`Union[VibeVoiceAcousticTokenizerConfig, dict]`, *optional*):
    The config object or dictionary of the acoustic tokenizer. This tokenizer extracts acoustic features from audio.
semant; key declarations: VibeVoiceAsrConfig **Declarations:** `VibeVoiceAsrConfig` (L31). |
| [`src/transformers/models/vibevoice_asr/convert_vibevoice_asr_to_hf.py`#L78](../../../../OSS/transformers/src/transformers/models/vibevoice_asr/convert_vibevoice_asr_to_hf.py#L78) | Python implementation/support module; key declarations: map_old_key_to_new, convert_state_dict, load_original_checkpoint, create_config_from_checkpoint, create_processor, convert_checkpoint, main **Declarations:** `map_old_key_to_new` (L78), `convert_state_dict` (L96), `load_original_checkpoint` (L108), `create_config_from_checkpoint` (L142), `create_processor` (L220), `convert_checkpoint` (L258), `main` (L345). |
| [`src/transformers/models/vibevoice_asr/modeling_vibevoice_asr.py`#L40](../../../../OSS/transformers/src/transformers/models/vibevoice_asr/modeling_vibevoice_asr.py#L40) | Conv1d with built-in causal padding and optional streaming support through a cache.; key declarations: VibeVoiceAsrRMSNorm, VibeVoiceAsrMultiModalProjector, VibeVoiceAsrFeedForward, VibeVoiceAsrConv1dCacheLayer, VibeVoiceAsrConv1dPaddingCache, VibeVoiceAsrCausalConv1d, VibeVoiceAsrConvNext1dLayer, VibeVoiceAsrPreTrainedModel **Declarations:** `VibeVoiceAsrRMSNorm` (L40), `VibeVoiceAsrMultiModalProjector` (L60), `VibeVoiceAsrFeedForward` (L89), `VibeVoiceAsrConv1dCacheLayer` (L100), `VibeVoiceAsrConv1dPaddingCache` (L147), `VibeVoiceAsrCausalConv1d` (L161), `VibeVoiceAsrConvNext1dLayer` (L199), `VibeVoiceAsrPreTrainedModel` (L237), `VibeVoiceAsrModelOutputWithPast` (L261), `VibeVoiceAsrCausalLMOutputWithPast` (L278), `VibeVoiceAsrModel` (L304), `VibeVoiceAsrForConditionalGeneration` (L436). |
| [`src/transformers/models/vibevoice_asr/modular_vibevoice_asr.py`#L45](../../../../OSS/transformers/src/transformers/models/vibevoice_asr/modular_vibevoice_asr.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VibeVoiceAsrConfig` (L45), `VibeVoiceAsrRMSNorm` (L123), `VibeVoiceAsrMultiModalProjector` (L127), `VibeVoiceAsrPreTrainedModel` (L157), `VibeVoiceAsrModelOutputWithPast` (L175), `VibeVoiceAsrCausalLMOutputWithPast` (L192), `VibeVoiceAsrModel` (L218), `VibeVoiceAsrForConditionalGeneration` (L350). |
| [`src/transformers/models/vibevoice_asr/processing_vibevoice_asr.py`#L31](../../../../OSS/transformers/src/transformers/models/vibevoice_asr/processing_vibevoice_asr.py#L31) | Constructs a VibeVoice ASR processor which wraps [`VibeVoiceAcousticTokenizerFeatureExtractor`] and
[`Qwen2TokenizerFast`] into a single processor that inherits both the audio feature extraction and
tokenizer functionali; key declarations: VibeVoiceAsrProcessor **Declarations:** `VibeVoiceAsrProcessor` (L31). |
| [`tests/models/vibevoice_asr/__init__.py`](../../../../OSS/transformers/tests/models/vibevoice_asr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vibevoice_asr/test_modeling_vibevoice_asr.py`#L50](../../../../OSS/transformers/tests/models/vibevoice_asr/test_modeling_vibevoice_asr.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VibeVoiceAsrModelTester` (L50), `VibeVoiceAsrForConditionalGenerationModelTest` (L143), `VibeVoiceAsrForConditionalGenerationIntegrationTest` (L252). |
| [`tests/models/vibevoice_asr/test_processing_vibevoice_asr.py`#L32](../../../../OSS/transformers/tests/models/vibevoice_asr/test_processing_vibevoice_asr.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VibeVoiceAsrProcessorTest` (L32). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
