# Vibevoice model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vibevoice.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/vibevoice.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VibeVoice` (L19), `Overview` (L26), `Architecture` (L36), `Key Features` (L50), `Usage` (L59), `Setup` (L61). |
| [`src/transformers/models/vibevoice/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vibevoice/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vibevoice/configuration_vibevoice.py`#L24](../../../../OSS/transformers/src/transformers/models/vibevoice/configuration_vibevoice.py#L24) | latent_size (`int`, *optional*, defaults to 64):
    Dimensionality of the acoustic latents the head denoises.
frequency_embedding_size (`int`, *optional*, defaults to 256):
    The size of the sinusoidal frequency embed; key declarations: VibeVoiceDiffusionHeadConfig, VibeVoiceConfig **Declarations:** `VibeVoiceDiffusionHeadConfig` (L24), `VibeVoiceConfig` (L49). |
| [`src/transformers/models/vibevoice/convert_vibevoice_to_hf.py`#L142](../../../../OSS/transformers/src/transformers/models/vibevoice/convert_vibevoice_to_hf.py#L142) | Python implementation/support module; key declarations: map_old_key_to_new, convert_state_dict, process_tokenizer_config, load_original_checkpoint, convert_checkpoint **Declarations:** `map_old_key_to_new` (L142), `convert_state_dict` (L160), `process_tokenizer_config` (L172), `load_original_checkpoint` (L192), `convert_checkpoint` (L226). |
| [`src/transformers/models/vibevoice/generation_vibevoice.py`#L47](../../../../OSS/transformers/src/transformers/models/vibevoice/generation_vibevoice.py#L47) | Outputs of VibeVoiceForConditionalGeneration.generate.

Args:
    audio (`list(torch.Tensor)` of length `batch_size`):
        The generated audio.; key declarations: VibeVoiceGenerateOutput, VibeVoiceTokenConstraintProcessor, VibeVoiceGenerationMixin **Declarations:** `VibeVoiceGenerateOutput` (L47), `VibeVoiceTokenConstraintProcessor` (L59), `VibeVoiceGenerationMixin` (L79). |
| [`src/transformers/models/vibevoice/modeling_vibevoice.py`#L43](../../../../OSS/transformers/src/transformers/models/vibevoice/modeling_vibevoice.py#L43) | audio_features (`torch.Tensor` of shape `(batch_size, sequence_length, feature_size)`, *optional*):
    Extracted audio features that can be used for conditioning the language model.; key declarations: VibeVoiceBaseModelOutputWithPast, VibeVoiceCausalLMOutputWithPast, VibeVoiceRMSNorm, VibeVoiceDiffusionHeadSinusoidalEmbedding, VibeVoiceDiffusionHeadMLP, VibeVoiceMLP, VibeVoiceDiffusionHeadAdaLayerNorm, VibeVoiceDiffusionHeadFinalLayer **Declarations:** `VibeVoiceBaseModelOutputWithPast` (L43), `VibeVoiceCausalLMOutputWithPast` (L54), `VibeVoiceRMSNorm` (L70), `VibeVoiceDiffusionHeadSinusoidalEmbedding` (L90), `VibeVoiceDiffusionHeadMLP` (L107), `VibeVoiceMLP` (L122), `VibeVoiceDiffusionHeadAdaLayerNorm` (L138), `VibeVoiceDiffusionHeadFinalLayer` (L154), `VibeVoiceDiffusionHead` (L171), `VibeVoiceMultiModalProjector` (L198), `VibeVoicePreTrainedModel` (L213), `VibeVoiceModel` (L241) … 1 more top-level declarations. |
| [`src/transformers/models/vibevoice/modular_vibevoice.py`#L42](../../../../OSS/transformers/src/transformers/models/vibevoice/modular_vibevoice.py#L42) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VibeVoiceBaseModelOutputWithPast` (L42), `VibeVoiceCausalLMOutputWithPast` (L53), `VibeVoiceRMSNorm` (L68), `VibeVoiceDiffusionHeadSinusoidalEmbedding` (L72), `VibeVoiceDiffusionHeadMLP` (L89), `VibeVoiceMLP` (L97), `VibeVoiceDiffusionHeadAdaLayerNorm` (L101), `VibeVoiceDiffusionHeadFinalLayer` (L117), `VibeVoiceDiffusionHead` (L134), `VibeVoiceMultiModalProjector` (L161), `VibeVoicePreTrainedModel` (L170), `VibeVoiceModel` (L188) … 1 more top-level declarations. |
| [`src/transformers/models/vibevoice/processing_vibevoice.py`#L38](../../../../OSS/transformers/src/transformers/models/vibevoice/processing_vibevoice.py#L38) | Python implementation/support module; key declarations: VibeVoiceProcessor **Declarations:** `VibeVoiceProcessor` (L38). |
| [`tests/models/vibevoice/__init__.py`](../../../../OSS/transformers/tests/models/vibevoice/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vibevoice/test_modeling_vibevoice.py`#L53](../../../../OSS/transformers/tests/models/vibevoice/test_modeling_vibevoice.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DummyNoiseScheduler` (L53), `VibeVoiceModelTester` (L75), `VibeVoiceForConditionalGenerationTest` (L226), `VibeVoiceForConditionalGenerationIntegrationTest` (L417). |
| [`tests/models/vibevoice/test_processing_vibevoice.py`#L26](../../../../OSS/transformers/tests/models/vibevoice/test_processing_vibevoice.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VibeVoiceProcessorTest` (L26). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
