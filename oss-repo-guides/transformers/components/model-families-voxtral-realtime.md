# Voxtral Realtime model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/voxtral_realtime.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/voxtral_realtime.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VoxtralRealtime` (L18), `Usage` (L25), `Offline Transcription` (L27), `Batched Offline Transcription` (L54), `Streaming Transcription` (L82), `Manually pad the audio to account for right padding tokens required by the model` (L108). |
| [`src/transformers/models/voxtral_realtime/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/voxtral_realtime/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/voxtral_realtime/configuration_voxtral_realtime.py`#L26](../../../../OSS/transformers/src/transformers/models/voxtral_realtime/configuration_voxtral_realtime.py#L26) | Example:

```python
>>> from transformers import VoxtralRealtimeEncoderConfig, VoxtralRealtimeEncoder

>>> # Initializing a VoxtralRealtimeEncoderConfig
>>> configuration = VoxtralRealtimeEncoderConfig()

>>> # Initializ; key declarations: VoxtralRealtimeTextConfig, VoxtralRealtimeEncoderConfig, VoxtralRealtimeConfig **Declarations:** `VoxtralRealtimeTextConfig` (L26), `VoxtralRealtimeEncoderConfig` (L72), `VoxtralRealtimeConfig` (L124). |
| [`src/transformers/models/voxtral_realtime/convert_voxtral_realtime_weights_to_hf.py`#L71](../../../../OSS/transformers/src/transformers/models/voxtral_realtime/convert_voxtral_realtime_weights_to_hf.py#L71) | Map of a key of the original state dict to the equivalent key in HF format; key declarations: convert_config, map_old_key_to_new, permute_for_rope, convert_state_dict, _permute_projection_weights, write_model, write_processor, main **Declarations:** `convert_config` (L71), `map_old_key_to_new` (L126), `permute_for_rope` (L137), `convert_state_dict` (L152), `_permute_projection_weights` (L201), `write_model` (L228), `write_processor` (L290), `main` (L304). |
| [`src/transformers/models/voxtral_realtime/feature_extraction_voxtral_realtime.py`#L32](../../../../OSS/transformers/src/transformers/models/voxtral_realtime/feature_extraction_voxtral_realtime.py#L32) | Constructs a VOXTRAL_REALTIME feature extractor.

This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains
most of the main methods. Users should refer to this s; key declarations: VoxtralRealtimeFeatureExtractor **Declarations:** `VoxtralRealtimeFeatureExtractor` (L32). |
| [`src/transformers/models/voxtral_realtime/modeling_voxtral_realtime.py`#L55](../../../../OSS/transformers/src/transformers/models/voxtral_realtime/modeling_voxtral_realtime.py#L55) | Args:
    encoder_cache (`Cache`, *optional*):
        Pre-computed hidden-states (key and value in the self-attention blocks) for the audio encoder
        that can be used to speed up sequential decoding.
    padding_c; key declarations: VoxtralRealtimeConv1dCacheLayer, VoxtralRealtimeConv1dPaddingCache, VoxtralRealtimeEncoderOutput, VoxtralRealtimeModelOutputWithPast, VoxtralRealtimeCausalLMOutputWithPast, VoxtralRealtimeRotaryEmbedding, VoxtralRealtimeCausalConv1d, VoxtralRealtimeRMSNorm **Declarations:** `VoxtralRealtimeConv1dCacheLayer` (L55), `VoxtralRealtimeConv1dPaddingCache` (L102), `VoxtralRealtimeEncoderOutput` (L116), `VoxtralRealtimeModelOutputWithPast` (L121), `VoxtralRealtimeCausalLMOutputWithPast` (L139), `VoxtralRealtimeRotaryEmbedding` (L153), `VoxtralRealtimeCausalConv1d` (L199), `VoxtralRealtimeRMSNorm` (L235), `rotate_half` (L255), `apply_rotary_pos_emb` (L263), `repeat_kv` (L288), `eager_attention_forward` (L300) … 12 more top-level declarations. |
| [`src/transformers/models/voxtral_realtime/modular_voxtral_realtime.py`#L56](../../../../OSS/transformers/src/transformers/models/voxtral_realtime/modular_voxtral_realtime.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VoxtralRealtimeConv1dCacheLayer` (L56), `VoxtralRealtimeConv1dPaddingCache` (L103), `VoxtralRealtimeEncoderOutput` (L117), `VoxtralRealtimeModelOutputWithPast` (L122), `VoxtralRealtimeCausalLMOutputWithPast` (L140), `VoxtralRealtimeRotaryEmbedding` (L154), `VoxtralRealtimeCausalConv1d` (L157), `VoxtralRealtimeRMSNorm` (L192), `VoxtralRealtimeAttention` (L195), `VoxtralRealtimeMLP` (L205), `VoxtralRealtimeEmbedder` (L211), `VoxtralRealtimeEncoderLayer` (L229) … 11 more top-level declarations. |
| [`src/transformers/models/voxtral_realtime/processing_voxtral_realtime.py`#L37](../../../../OSS/transformers/src/transformers/models/voxtral_realtime/processing_voxtral_realtime.py#L37) | Python implementation/support module; key declarations: VoxtralRealtimeProcessor **Declarations:** `VoxtralRealtimeProcessor` (L37). |
| [`tests/models/voxtral_realtime/__init__.py`](../../../../OSS/transformers/tests/models/voxtral_realtime/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/voxtral_realtime/test_modeling_voxtral_realtime.py`#L55](../../../../OSS/transformers/tests/models/voxtral_realtime/test_modeling_voxtral_realtime.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VoxtralRealtimeModelTester` (L55), `VoxtralRealtimeForConditionalGenerationModelTest` (L130), `VoxtralRealtimeForConditionalGenerationIntegrationTest` (L282). |
| [`tests/models/voxtral_realtime/test_processing_voxtral_realtime.py`#L37](../../../../OSS/transformers/tests/models/voxtral_realtime/test_processing_voxtral_realtime.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VoxtralRealtimeProcessorTest` (L37). |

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
