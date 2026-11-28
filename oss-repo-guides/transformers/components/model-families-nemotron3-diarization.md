# Nemotron3 Diarization model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nemotron3_diarization.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/nemotron3_diarization.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Nemotron 3 Diarization` (L19), `Overview` (L23), `Usage` (L29), `Offline` (L33), `Streaming` (L61), `Making it go brrr` (L140). |
| [`src/transformers/models/nemotron3_diarization/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nemotron3_diarization/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nemotron3_diarization/configuration_nemotron3_diarization.py`#L30](../../../../OSS/transformers/src/transformers/models/nemotron3_diarization/configuration_nemotron3_diarization.py#L30) | subsampling_factor (`int`, *optional*, defaults to 8):
    Number of consecutive spectrogram frames stacked into one encoder frame. The classifier upsamples its
    outputs by the same factor, so speaker activity is pred; key declarations: Nemotron3DiarizationAudioConfig, Nemotron3DiarizationHeadConfig, Nemotron3DiarizationStreamingConfig, Nemotron3DiarizationConfig **Declarations:** `Nemotron3DiarizationAudioConfig` (L30), `Nemotron3DiarizationHeadConfig` (L71), `Nemotron3DiarizationStreamingConfig` (L97), `Nemotron3DiarizationConfig` (L146). |
| [`src/transformers/models/nemotron3_diarization/convert_nemotron3_diarization_to_hf.py`#L70](../../../../OSS/transformers/src/transformers/models/nemotron3_diarization/convert_nemotron3_diarization_to_hf.py#L70) | Convert a NeMo Streaming Sortformer checkpoint (`nvidia/Nemotron-3-Diarization`) to Nemotron3Diarization.; key declarations: split_fused_qkv, convert_state_dict, build_config, build_feature_extractor, main **Declarations:** `split_fused_qkv` (L70), `convert_state_dict` (L86), `build_config` (L106), `build_feature_extractor` (L149), `main` (L168). |
| [`src/transformers/models/nemotron3_diarization/modeling_nemotron3_diarization.py`#L53](../../../../OSS/transformers/src/transformers/models/nemotron3_diarization/modeling_nemotron3_diarization.py#L53) | Streaming state of [`Nemotron3DiarizationForAudioFrameClassification`]: the Arrival-Order Speaker Cache and the
FIFO queue of the most recent encoder frames, that every chunk attends to.

Args:
    config (`Nemotron3Diar; key declarations: Nemotron3DiarizationSpeakerCache, Nemotron3DiarizationOutput, Nemotron3DiarizationFeatureStacking, Nemotron3DiarizationRotaryEmbedding, rotate_half, repeat_kv, eager_attention_forward, apply_rotary_pos_emb **Declarations:** `Nemotron3DiarizationSpeakerCache` (L53), `Nemotron3DiarizationOutput` (L267), `Nemotron3DiarizationFeatureStacking` (L289), `Nemotron3DiarizationRotaryEmbedding` (L308), `rotate_half` (L358), `repeat_kv` (L365), `eager_attention_forward` (L377), `apply_rotary_pos_emb` (L402), `Nemotron3DiarizationAttention` (L420), `Nemotron3DiarizationMLP` (L475), `Nemotron3DiarizationAudioLayer` (L490), `Nemotron3DiarizationPreTrainedModel` (L524) … 5 more top-level declarations. |
| [`src/transformers/models/nemotron3_diarization/modular_nemotron3_diarization.py`#L47](../../../../OSS/transformers/src/transformers/models/nemotron3_diarization/modular_nemotron3_diarization.py#L47) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Nemotron3DiarizationAudioConfig` (L47), `Nemotron3DiarizationHeadConfig` (L78), `Nemotron3DiarizationStreamingConfig` (L104), `Nemotron3DiarizationConfig` (L153), `Nemotron3DiarizationSpeakerCache` (L235), `Nemotron3DiarizationOutput` (L449), `Nemotron3DiarizationFeatureStacking` (L471), `Nemotron3DiarizationRotaryEmbedding` (L490), `Nemotron3DiarizationAttention` (L493), `Nemotron3DiarizationMLP` (L501), `Nemotron3DiarizationAudioLayer` (L504), `Nemotron3DiarizationPreTrainedModel` (L513) … 5 more top-level declarations. |
| [`src/transformers/models/nemotron3_diarization/processing_nemotron3_diarization.py`#L36](../../../../OSS/transformers/src/transformers/models/nemotron3_diarization/processing_nemotron3_diarization.py#L36) | Processor class for Nemotron3Diarization.; key declarations: Nemotron3DiarizationProcessor **Declarations:** `Nemotron3DiarizationProcessor` (L36). |
| [`tests/models/nemotron3_diarization/__init__.py`](../../../../OSS/transformers/tests/models/nemotron3_diarization/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nemotron3_diarization/test_modeling_nemotron3_diarization.py`#L53](../../../../OSS/transformers/tests/models/nemotron3_diarization/test_modeling_nemotron3_diarization.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Nemotron3DiarizationModelTester` (L53), `Nemotron3DiarizationModelTest` (L144), `Nemotron3DiarizationIntegrationTest` (L295). |
| [`tests/models/nemotron3_diarization/test_processing_nemotron3_diarization.py`#L29](../../../../OSS/transformers/tests/models/nemotron3_diarization/test_processing_nemotron3_diarization.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Nemotron3DiarizationProcessorTest` (L29). |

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
