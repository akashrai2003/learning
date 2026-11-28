# Nemotron3 5 Transcribe model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nemotron3_5_transcribe.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/nemotron3_5_transcribe.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Nemotron 3.5 Transcribe` (L18), `Overview` (L25), `Usage` (L32), `Transcription` (L34), `Batched transcription` (L50), `Speaker-attributed transcription` (L74). |
| [`src/transformers/models/nemotron3_5_transcribe/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nemotron3_5_transcribe/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nemotron3_5_transcribe/configuration_nemotron3_5_transcribe.py`#L31](../../../../OSS/transformers/src/transformers/models/nemotron3_5_transcribe/configuration_nemotron3_5_transcribe.py#L31) | subsampling_factor (`int`, *optional*, defaults to 8):
    Number of consecutive spectrogram frames stacked into one encoder frame.

Example:

```python
>>> from transformers import Nemotron3_5TranscribeAsrAudioModel, Ne; key declarations: Nemotron3_5TranscribeAsrAudioConfig, Nemotron3_5TranscribeWordTimestampConfig, Nemotron3_5TranscribeAudioConfig, Nemotron3_5TranscribeConfig **Declarations:** `Nemotron3_5TranscribeAsrAudioConfig` (L31), `Nemotron3_5TranscribeWordTimestampConfig` (L88), `Nemotron3_5TranscribeAudioConfig` (L152), `Nemotron3_5TranscribeConfig` (L223). |
| [`src/transformers/models/nemotron3_5_transcribe/convert_nemotron3_5_transcribe_to_hf.py`#L133](../../../../OSS/transformers/src/transformers/models/nemotron3_5_transcribe/convert_nemotron3_5_transcribe_to_hf.py#L133) | Write the Transformers files of Nemotron 3.5 Transcribe for NVIDIA's NeMo export (`examples/speechlm2/to_hf.py`:
`config.json`, `llm_backbone/config.json`, `model.safetensors` and the tokenizer files).

The weights are n; key declarations: check_encoder, read_word_timestamp_metadata, convert_word_timestamp_config, convert_config, write_config, convert_chat_template, convert_tokenizer, AlignmentTokenizerConverter **Declarations:** `check_encoder` (L133), `read_word_timestamp_metadata` (L151), `convert_word_timestamp_config` (L160), `convert_config` (L211), `write_config` (L311), `convert_chat_template` (L328), `convert_tokenizer` (L340), `AlignmentTokenizerConverter` (L368), `convert_alignment_tokenizer` (L426), `write_processor` (L476), `main` (L512). |
| [`src/transformers/models/nemotron3_5_transcribe/generation_nemotron3_5_transcribe.py`#L23](../../../../OSS/transformers/src/transformers/models/nemotron3_5_transcribe/generation_nemotron3_5_transcribe.py#L23) | Outputs of `Nemotron3_5TranscribeForConditionalGeneration.generate` with `return_word_timestamp_logits=True`.

Args:
    sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):
        The generated sequ; key declarations: Nemotron3_5TranscribeGenerateOutput **Declarations:** `Nemotron3_5TranscribeGenerateOutput` (L23). |
| [`src/transformers/models/nemotron3_5_transcribe/modeling_nemotron3_5_transcribe.py`#L54](../../../../OSS/transformers/src/transformers/models/nemotron3_5_transcribe/modeling_nemotron3_5_transcribe.py#L54) | audio_hidden_states (`torch.Tensor`, *optional*):
    Projected audio hidden states.; key declarations: Nemotron3_5TranscribeModelOutputWithPast, Nemotron3_5TranscribeCausalLMOutputWithPast, Nemotron3_5TranscribeAudioModelOutput, Nemotron3_5TranscribePreTrainedModel, Nemotron3_5TranscribeFeatureStacking, Nemotron3_5TranscribeRotaryEmbedding, rotate_half, repeat_kv **Declarations:** `Nemotron3_5TranscribeModelOutputWithPast` (L54), `Nemotron3_5TranscribeCausalLMOutputWithPast` (L69), `Nemotron3_5TranscribeAudioModelOutput` (L91), `Nemotron3_5TranscribePreTrainedModel` (L108), `Nemotron3_5TranscribeFeatureStacking` (L134), `Nemotron3_5TranscribeRotaryEmbedding` (L153), `rotate_half` (L203), `repeat_kv` (L210), `eager_attention_forward` (L222), `apply_rotary_pos_emb` (L247), `Nemotron3_5TranscribeAttention` (L265), `Nemotron3_5TranscribeMLP` (L322) … 8 more top-level declarations. |
| [`src/transformers/models/nemotron3_5_transcribe/modular_nemotron3_5_transcribe.py`#L59](../../../../OSS/transformers/src/transformers/models/nemotron3_5_transcribe/modular_nemotron3_5_transcribe.py#L59) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Nemotron3_5TranscribeAsrAudioConfig` (L59), `Nemotron3_5TranscribeWordTimestampConfig` (L96), `Nemotron3_5TranscribeAudioConfig` (L160), `Nemotron3_5TranscribeConfig` (L231), `Nemotron3_5TranscribeModelOutputWithPast` (L287), `Nemotron3_5TranscribeCausalLMOutputWithPast` (L297), `Nemotron3_5TranscribeAudioModelOutput` (L303), `Nemotron3_5TranscribePreTrainedModel` (L319), `Nemotron3_5TranscribeFeatureStacking` (L338), `Nemotron3_5TranscribeRotaryEmbedding` (L343), `Nemotron3_5TranscribeAttention` (L348), `Nemotron3_5TranscribeMLP` (L391) … 8 more top-level declarations. |
| [`src/transformers/models/nemotron3_5_transcribe/processing_nemotron3_5_transcribe.py`#L64](../../../../OSS/transformers/src/transformers/models/nemotron3_5_transcribe/processing_nemotron3_5_transcribe.py#L64) | Processor class for Nemotron3_5Transcribe.; key declarations: _lexical_characters, _character_token_ids, _tokenize_transcript, _match_tags_to_speakers, _align_words, _refine_word_timestamps, _resample_frames, _diarization_segments **Declarations:** `_lexical_characters` (L64), `_character_token_ids` (L69), `_tokenize_transcript` (L80), `_match_tags_to_speakers` (L109), `_align_words` (L144), `_refine_word_timestamps` (L176), `_resample_frames` (L206), `_diarization_segments` (L216), `Nemotron3_5TranscribeProcessor` (L230). |
| [`tests/models/nemotron3_5_transcribe/__init__.py`](../../../../OSS/transformers/tests/models/nemotron3_5_transcribe/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nemotron3_5_transcribe/test_modeling_nemotron3_5_transcribe.py`#L52](../../../../OSS/transformers/tests/models/nemotron3_5_transcribe/test_modeling_nemotron3_5_transcribe.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Nemotron3_5TranscribeModelTester` (L52), `Nemotron3_5TranscribeForConditionalGenerationModelTest` (L119), `Nemotron3_5TranscribeForConditionalGenerationIntegrationTest` (L316). |
| [`tests/models/nemotron3_5_transcribe/test_processing_nemotron3_5_transcribe.py`#L41](../../../../OSS/transformers/tests/models/nemotron3_5_transcribe/test_processing_nemotron3_5_transcribe.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Nemotron3_5TranscribeProcessorTest` (L41), `Nemotron3_5TranscribeWordTimestampAlignmentTest` (L143). |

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
