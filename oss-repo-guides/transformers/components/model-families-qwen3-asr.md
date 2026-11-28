# Qwen3 Asr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen3_asr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/qwen3_asr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen3 ASR` (L18), `Overview` (L25), `Usage` (L44), `Simple transcription` (L46), `Raw output includes language tag and <asr_text> marker` (L65), `Parsed output: dict with "language" and "transcription"` (L69). |
| [`src/transformers/models/qwen3_asr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen3_asr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen3_asr/configuration_qwen3_asr.py`#L30](../../../../OSS/transformers/src/transformers/models/qwen3_asr/configuration_qwen3_asr.py#L30) | n_window (`int`, *optional*, defaults to 50):
    Half the number of mel frames in one encoder chunk. Each chunk processed by the conv stack has
    ``2 * n_window`` mel frames (1 second of audio at 16 kHz with a 10 ms h; key declarations: Qwen3ASREncoderConfig, Qwen3ASRConfig **Declarations:** `Qwen3ASREncoderConfig` (L30), `Qwen3ASRConfig` (L73). |
| [`src/transformers/models/qwen3_asr/convert_qwen3_asr_to_hf.py`#L97](../../../../OSS/transformers/src/transformers/models/qwen3_asr/convert_qwen3_asr_to_hf.py#L97) | Convert Qwen3 ASR or Qwen3 Forced Aligner checkpoints to Hugging Face format.

The script auto-detects the model type from the source checkpoint's config.json
(by looking for a ``classify_num`` field inside ``thinker_con; key declarations: convert_state_dict, detect_model_type, clean_config, write_processor, load_state_dict, write_asr_model, write_forced_aligner_model, main **Declarations:** `convert_state_dict` (L97), `detect_model_type` (L107), `clean_config` (L122), `write_processor` (L280), `load_state_dict` (L300), `write_asr_model` (L323), `write_forced_aligner_model` (L352), `main` (L373). |
| [`src/transformers/models/qwen3_asr/feature_extraction_qwen3_asr.py`#L31](../../../../OSS/transformers/src/transformers/models/qwen3_asr/feature_extraction_qwen3_asr.py#L31) | Constructs a Qwen3 ASR feature extractor.

Extracts 128-bin log-mel features from raw speech, then right-pads the mel time axis to a multiple of ``2 * n_window``.

Args:
    feature_size (`int`, *optional*, defaults to 1; key declarations: Qwen3ASRFeatureExtractor **Declarations:** `Qwen3ASRFeatureExtractor` (L31). |
| [`src/transformers/models/qwen3_asr/modeling_qwen3_asr.py`#L47](../../../../OSS/transformers/src/transformers/models/qwen3_asr/modeling_qwen3_asr.py#L47) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: Qwen3ASRPreTrainedModel, repeat_kv, eager_attention_forward, Qwen3ASRAudioAttention, Qwen3ASRAudioEncoderLayer, SinusoidsPositionEmbedding, _get_feat_extract_output_lengths, get_audio_cu_seqlens **Declarations:** `Qwen3ASRPreTrainedModel` (L47), `repeat_kv` (L64), `eager_attention_forward` (L76), `Qwen3ASRAudioAttention` (L106), `Qwen3ASRAudioEncoderLayer` (L201), `SinusoidsPositionEmbedding` (L250), `_get_feat_extract_output_lengths` (L271), `get_audio_cu_seqlens` (L281), `Qwen3ASREncoder` (L328), `Qwen3ASRMultiModalProjector` (L444), `Qwen3ASRModelOutputWithPast` (L459), `Qwen3ASRModel` (L474) … 3 more top-level declarations. |
| [`src/transformers/models/qwen3_asr/modular_qwen3_asr.py`#L45](../../../../OSS/transformers/src/transformers/models/qwen3_asr/modular_qwen3_asr.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Qwen3ASREncoderConfig` (L45), `Qwen3ASRConfig` (L71), `Qwen3ASRPreTrainedModel` (L127), `Qwen3ASRAudioEncoderLayer` (L139), `Qwen3ASREncoder` (L149), `Qwen3ASRMultiModalProjector` (L236), `Qwen3ASRModel` (L244), `Qwen3ASRForConditionalGeneration` (L273), `Qwen3ASRForTokenClassification` (L301). |
| [`src/transformers/models/qwen3_asr/processing_qwen3_asr.py`#L77](../../../../OSS/transformers/src/transformers/models/qwen3_asr/processing_qwen3_asr.py#L77) | Return True for Chinese-Japanese-Korean (CJK) ideograph characters.
Original: https://github.com/QwenLM/Qwen3-ASR/blob/c17a131fe028b2e428b6e80a33d30bb4fa57b8df/qwen_asr/inference/qwen3_forced_aligner.py#L62; key declarations: _is_cjk_char, _is_kept_char, _clean_tokens, _parse_single_output, _fix_timestamps, _detect_and_fix_repetitions, Qwen3ASRProcessor **Declarations:** `_is_cjk_char` (L77), `_is_kept_char` (L95), `_clean_tokens` (L103), `_parse_single_output` (L108), `_fix_timestamps` (L148), `_detect_and_fix_repetitions` (L259), `Qwen3ASRProcessor` (L333). |
| [`tests/models/qwen3_asr/__init__.py`](../../../../OSS/transformers/tests/models/qwen3_asr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen3_asr/test_feature_extraction_qwen3_asr.py`#L26](../../../../OSS/transformers/tests/models/qwen3_asr/test_feature_extraction_qwen3_asr.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3ASRFeatureExtractionTester` (L26), `Qwen3ASRFeatureExtractionTest` (L81). |
| [`tests/models/qwen3_asr/test_modeling_qwen3_asr.py`#L41](../../../../OSS/transformers/tests/models/qwen3_asr/test_modeling_qwen3_asr.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3ASRModelTester` (L41), `Qwen3ASRForConditionalGenerationModelTest` (L77), `Qwen3ASRForConditionalGenerationIntegrationTest` (L109), `Qwen3ForcedAlignerIntegrationTest` (L217). |
| [`tests/models/qwen3_asr/test_processing_qwen3_asr.py`#L34](../../../../OSS/transformers/tests/models/qwen3_asr/test_processing_qwen3_asr.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3ASRProcessorTest` (L34). |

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
