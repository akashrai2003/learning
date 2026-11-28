# Vibevoice Acoustic Tokenizer model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vibevoice_acoustic_tokenizer.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/vibevoice_acoustic_tokenizer.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VibeVoice Acoustic Tokenizer` (L18), `Overview` (L22), `Architecture` (L32), `Usage` (L39), `load model` (L53), `load audio` (L59). |
| [`src/transformers/models/vibevoice_acoustic_tokenizer/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vibevoice_acoustic_tokenizer/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vibevoice_acoustic_tokenizer/configuration_vibevoice_acoustic_tokenizer.py`#L26](../../../../OSS/transformers/src/transformers/models/vibevoice_acoustic_tokenizer/configuration_vibevoice_acoustic_tokenizer.py#L26) | channels (`int`, *optional*, defaults to 1):
    Number of input channels.
hidden_size (`int`, *optional*, defaults to 64):
    Dimensionality of latent representations.
kernel_size (`int`, *optional*, defaults to 7):
  ; key declarations: VibeVoiceAcousticTokenizerConfig, VibeVoiceAcousticTokenizerEncoderConfig, VibeVoiceAcousticTokenizerDecoderConfig **Declarations:** `VibeVoiceAcousticTokenizerConfig` (L26), `VibeVoiceAcousticTokenizerEncoderConfig` (L93), `VibeVoiceAcousticTokenizerDecoderConfig` (L124). |
| [`src/transformers/models/vibevoice_acoustic_tokenizer/convert_vibevoice_acoustic_tokenizer_to_hf.py`#L61](../../../../OSS/transformers/src/transformers/models/vibevoice_acoustic_tokenizer/convert_vibevoice_acoustic_tokenizer_to_hf.py#L61) | Python implementation/support module; key declarations: map_old_key_to_new, convert_state_dict, convert_checkpoint **Declarations:** `map_old_key_to_new` (L61), `convert_state_dict` (L88), `convert_checkpoint` (L100). |
| [`src/transformers/models/vibevoice_acoustic_tokenizer/feature_extraction_vibevoice_acoustic_tokenizer.py`#L29](../../../../OSS/transformers/src/transformers/models/vibevoice_acoustic_tokenizer/feature_extraction_vibevoice_acoustic_tokenizer.py#L29) | Constructs a VibeVoiceAcousticTokenizer feature extractor.

Args:
    feature_size (`int`, *optional*, defaults to 1):
        The number of channels.
    sampling_rate (`int`, *optional*, defaults to 24000):
        The; key declarations: VibeVoiceAcousticTokenizerFeatureExtractor **Declarations:** `VibeVoiceAcousticTokenizerFeatureExtractor` (L29). |
| [`src/transformers/models/vibevoice_acoustic_tokenizer/modeling_vibevoice_acoustic_tokenizer.py`#L42](../../../../OSS/transformers/src/transformers/models/vibevoice_acoustic_tokenizer/modeling_vibevoice_acoustic_tokenizer.py#L42) | audio (`torch.Tensor` of shape `(batch_size, channels, sequence_length)`):
    Decoded audio.
latents (`torch.Tensor` of shape `(batch_size, sequence_length, hidden_size)`):
    Projected latents (continuous representati; key declarations: VibeVoiceAcousticTokenizerOutput, VibeVoiceAcousticTokenizerEncoderOutput, VibeVoiceAcousticTokenizerDecoderOutput, VibeVoiceAcousticTokenizerRMSNorm, VibeVoiceAcousticTokenizerFeedForward, VibeVoiceAcousticTokenizerConv1dCacheLayer, VibeVoiceAcousticTokenizerConv1dPaddingCache, VibeVoiceAcousticTokenizerCausalConv1d **Declarations:** `VibeVoiceAcousticTokenizerOutput` (L42), `VibeVoiceAcousticTokenizerEncoderOutput` (L60), `VibeVoiceAcousticTokenizerDecoderOutput` (L75), `VibeVoiceAcousticTokenizerRMSNorm` (L89), `VibeVoiceAcousticTokenizerFeedForward` (L109), `VibeVoiceAcousticTokenizerConv1dCacheLayer` (L120), `VibeVoiceAcousticTokenizerConv1dPaddingCache` (L167), `VibeVoiceAcousticTokenizerCausalConv1d` (L181), `VibeVoiceAcousticTokenizerCausalConvTranspose1d` (L219), `VibeVoiceAcousticTokenizerConvNext1dLayer` (L263), `VibeVoiceAcousticTokenizerEncoderStem` (L300), `VibeVoiceAcousticTokenizerEncoderLayer` (L328) … 6 more top-level declarations. |
| [`src/transformers/models/vibevoice_acoustic_tokenizer/modular_vibevoice_acoustic_tokenizer.py`#L37](../../../../OSS/transformers/src/transformers/models/vibevoice_acoustic_tokenizer/modular_vibevoice_acoustic_tokenizer.py#L37) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VibeVoiceAcousticTokenizerOutput` (L37), `VibeVoiceAcousticTokenizerEncoderOutput` (L55), `VibeVoiceAcousticTokenizerDecoderOutput` (L70), `VibeVoiceAcousticTokenizerRMSNorm` (L83), `VibeVoiceAcousticTokenizerFeedForward` (L87), `VibeVoiceAcousticTokenizerConv1dPaddingCache` (L98), `VibeVoiceAcousticTokenizerCausalConv1d` (L103), `VibeVoiceAcousticTokenizerCausalConvTranspose1d` (L141), `VibeVoiceAcousticTokenizerConvNext1dLayer` (L185), `VibeVoiceAcousticTokenizerEncoderStem` (L222), `VibeVoiceAcousticTokenizerEncoderLayer` (L250), `VibeVoiceAcousticTokenizerPreTrainedModel` (L282) … 5 more top-level declarations. |
| [`tests/models/vibevoice_acoustic_tokenizer/__init__.py`](../../../../OSS/transformers/tests/models/vibevoice_acoustic_tokenizer/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vibevoice_acoustic_tokenizer/test_feature_extraction_vibevoice_acoustic_tokenizer.py`#L33](../../../../OSS/transformers/tests/models/vibevoice_acoustic_tokenizer/test_feature_extraction_vibevoice_acoustic_tokenizer.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.encodec.test_feature_extraction_encodec.EnCodecFeatureExtractionTester.prepare_inputs_for_common`. **Declarations:** `VibeVoiceAcousticTokenizerFeatureExtractionTester` (L33), `VibeVoiceAcousticTokenizerFeatureExtractionTest` (L90). |
| [`tests/models/vibevoice_acoustic_tokenizer/test_modeling_vibevoice_acoustic_tokenizer.py`#L42](../../../../OSS/transformers/tests/models/vibevoice_acoustic_tokenizer/test_modeling_vibevoice_acoustic_tokenizer.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VibeVoiceAcousticTokenizerModelTester` (L42), `VibeVoiceAcousticTokenizerModelTest` (L103), `VibeVoiceAcousticTokenizerIntegrationTest` (L288). |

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
