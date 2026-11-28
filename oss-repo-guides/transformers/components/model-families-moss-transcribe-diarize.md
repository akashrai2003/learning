# Moss Transcribe Diarize model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/moss_transcribe_diarize.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/moss_transcribe_diarize.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `MOSS-Transcribe-Diarize` (L19), `Overview` (L21), `Usage` (L43), `Basic transcription and diarization` (L50), `Custom prompt and hotwords` (L98), `Without keywords` (L115). |
| [`src/transformers/models/moss_transcribe_diarize/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/moss_transcribe_diarize/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/moss_transcribe_diarize/configuration_moss_transcribe_diarize.py`#L30](../../../../OSS/transformers/src/transformers/models/moss_transcribe_diarize/configuration_moss_transcribe_diarize.py#L30) | max_source_positions (`int`, *optional*, defaults to 1500):
    The maximum sequence length of log-mel filter-bank features that this model might ever be used with.

Example:

```python
>>> from transformers import MossT; key declarations: MossTranscribeDiarizeAudioConfig, MossTranscribeDiarizeConfig **Declarations:** `MossTranscribeDiarizeAudioConfig` (L30), `MossTranscribeDiarizeConfig` (L73). |
| [`src/transformers/models/moss_transcribe_diarize/convert_moss_transcribe_diarize_to_hf.py`#L176](../../../../OSS/transformers/src/transformers/models/moss_transcribe_diarize/convert_moss_transcribe_diarize_to_hf.py#L176) | Python implementation/support module; key declarations: map_old_key_to_new, convert_state_dict, convert_config, load_original_state_dict, convert_checkpoint **Declarations:** `map_old_key_to_new` (L176), `convert_state_dict` (L183), `convert_config` (L193), `load_original_state_dict` (L209), `convert_checkpoint` (L224). |
| [`src/transformers/models/moss_transcribe_diarize/feature_extraction_moss_transcribe_diarize.py`#L35](../../../../OSS/transformers/src/transformers/models/moss_transcribe_diarize/feature_extraction_moss_transcribe_diarize.py#L35) | Constructs a MOSS-Transcribe-Diarize feature extractor.

This is a [`WhisperFeatureExtractor`] that additionally splits audio longer than `chunk_length` seconds
into consecutive Whisper-window chunks before extracting lo; key declarations: MossTranscribeDiarizeFeatureExtractor **Declarations:** `MossTranscribeDiarizeFeatureExtractor` (L35). |
| [`src/transformers/models/moss_transcribe_diarize/modeling_moss_transcribe_diarize.py`#L51](../../../../OSS/transformers/src/transformers/models/moss_transcribe_diarize/modeling_moss_transcribe_diarize.py#L51) | VQ-style adaptor: MLP over merge-packed Whisper frames, then LayerNorm into LM space.; key declarations: MossTranscribeDiarizeMultiModalProjector, eager_attention_forward, MossTranscribeDiarizeAudioAttention, MossTranscribeDiarizeAudioLayer, MossTranscribeDiarizePreTrainedModel, MossTranscribeDiarizeAudioModel, MossTranscribeDiarizeModelOutputWithPast, MossTranscribeDiarizeCausalLMOutputWithPast **Declarations:** `MossTranscribeDiarizeMultiModalProjector` (L51), `eager_attention_forward` (L70), `MossTranscribeDiarizeAudioAttention` (L96), `MossTranscribeDiarizeAudioLayer` (L184), `MossTranscribeDiarizePreTrainedModel` (L240), `MossTranscribeDiarizeAudioModel` (L256), `MossTranscribeDiarizeModelOutputWithPast` (L342), `MossTranscribeDiarizeCausalLMOutputWithPast` (L357), `MossTranscribeDiarizeModel` (L382), `MossTranscribeDiarizeForConditionalGeneration` (L522). |
| [`src/transformers/models/moss_transcribe_diarize/modular_moss_transcribe_diarize.py`#L64](../../../../OSS/transformers/src/transformers/models/moss_transcribe_diarize/modular_moss_transcribe_diarize.py#L64) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MossTranscribeDiarizeFeatureExtractor` (L64), `MossTranscribeDiarizeAudioConfig` (L184), `MossTranscribeDiarizeConfig` (L223), `MossTranscribeDiarizeProcessor` (L276), `MossTranscribeDiarizeMultiModalProjector` (L544), `MossTranscribeDiarizeAudioAttention` (L559), `MossTranscribeDiarizeAudioLayer` (L563), `MossTranscribeDiarizePreTrainedModel` (L574), `MossTranscribeDiarizeAudioModel` (L583), `MossTranscribeDiarizeModelOutputWithPast` (L656), `MossTranscribeDiarizeCausalLMOutputWithPast` (L660), `MossTranscribeDiarizeModel` (L669) … 1 more top-level declarations. |
| [`src/transformers/models/moss_transcribe_diarize/processing_moss_transcribe_diarize.py`#L40](../../../../OSS/transformers/src/transformers/models/moss_transcribe_diarize/processing_moss_transcribe_diarize.py#L40) | Constructs a MOSS-Transcribe-Diarize processor which wraps [`MossTranscribeDiarizeFeatureExtractor`] and
[`Qwen2TokenizerFast`] into a single processor that inherits both the audio feature extraction and
tokenizer functi; key declarations: MossTranscribeDiarizeProcessor **Declarations:** `MossTranscribeDiarizeProcessor` (L40). |
| [`tests/models/moss_transcribe_diarize/__init__.py`](../../../../OSS/transformers/tests/models/moss_transcribe_diarize/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/moss_transcribe_diarize/test_feature_extraction_moss_transcribe_diarize.py`#L25](../../../../OSS/transformers/tests/models/moss_transcribe_diarize/test_feature_extraction_moss_transcribe_diarize.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MossTranscribeDiarizeFeatureExtractionTester` (L25), `MossTranscribeDiarizeFeatureExtractionTest` (L75). |
| [`tests/models/moss_transcribe_diarize/test_modeling_moss_transcribe_diarize.py`#L45](../../../../OSS/transformers/tests/models/moss_transcribe_diarize/test_modeling_moss_transcribe_diarize.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MossTranscribeDiarizeModelTester` (L45), `MossTranscribeDiarizeForConditionalGenerationModelTest` (L88), `MossTranscribeDiarizeForConditionalGenerationIntegrationTest` (L154). |
| [`tests/models/moss_transcribe_diarize/test_processing_moss_transcribe_diarize.py`#L35](../../../../OSS/transformers/tests/models/moss_transcribe_diarize/test_processing_moss_transcribe_diarize.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MossTranscribeDiarizeProcessorTest` (L35). |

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

**Coverage note:** these 12 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
