# Kyutai Speech To Text model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/kyutai_speech_to_text.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/kyutai_speech_to_text.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Kyutai Speech-To-Text` (L18), `Overview` (L20), `Usage Tips` (L31), `Inference` (L33), `1. load the model and the processor` (L41), `2. load audio samples` (L47). |
| [`src/transformers/models/kyutai_speech_to_text/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/kyutai_speech_to_text/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/kyutai_speech_to_text/configuration_kyutai_speech_to_text.py`#L29](../../../../OSS/transformers/src/transformers/models/kyutai_speech_to_text/configuration_kyutai_speech_to_text.py#L29) | codebook_vocab_size (`int`, *optional*, defaults to 2049):
    Vocabulary size of the codebook. Defines the number of different audio tokens that can be represented by each codebook.
audio_bos_token_id (`int`, *optional*; key declarations: KyutaiSpeechToTextConfig **Declarations:** `KyutaiSpeechToTextConfig` (L29). |
| [`src/transformers/models/kyutai_speech_to_text/convert_kyutai_speech_to_text_to_hf.py`#L78](../../../../OSS/transformers/src/transformers/models/kyutai_speech_to_text/convert_kyutai_speech_to_text_to_hf.py#L78) | When you go from the complex ROPE formulation to sin and cos one, you need
to permute the query and key weights (to avoid doing it on the fly); key declarations: permute_for_rope, convert_key, convert_kyutai_speech_to_text_state_dict, convert_mimi_state_dict, write_model, write_processor, main **Declarations:** `permute_for_rope` (L78), `convert_key` (L86), `convert_kyutai_speech_to_text_state_dict` (L92), `convert_mimi_state_dict` (L143), `write_model` (L180), `write_processor` (L264), `main` (L301). |
| [`src/transformers/models/kyutai_speech_to_text/feature_extraction_kyutai_speech_to_text.py`#L32](../../../../OSS/transformers/src/transformers/models/kyutai_speech_to_text/feature_extraction_kyutai_speech_to_text.py#L32) | Constructs an KyutaiSpeechToText feature extractor.

This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains
most of the main methods. Users should refer to thi; key declarations: KyutaiSpeechToTextFeatureExtractor **Declarations:** `KyutaiSpeechToTextFeatureExtractor` (L32). |
| [`src/transformers/models/kyutai_speech_to_text/modeling_kyutai_speech_to_text.py`#L49](../../../../OSS/transformers/src/transformers/models/kyutai_speech_to_text/modeling_kyutai_speech_to_text.py#L49) | Rotates half the hidden dims of the input.; key declarations: KyutaiSpeechToTextRMSNorm, KyutaiSpeechToTextFlexibleLinear, KyutaiSpeechToTextLinear, KyutaiSpeechToTextRotaryEmbedding, KyutaiSpeechToTextGatingMLP, rotate_half, apply_rotary_pos_emb, repeat_kv **Declarations:** `KyutaiSpeechToTextRMSNorm` (L49), `KyutaiSpeechToTextFlexibleLinear` (L68), `KyutaiSpeechToTextLinear` (L107), `KyutaiSpeechToTextRotaryEmbedding` (L125), `KyutaiSpeechToTextGatingMLP` (L171), `rotate_half` (L196), `apply_rotary_pos_emb` (L203), `repeat_kv` (L228), `eager_attention_forward` (L240), `KyutaiSpeechToTextAttention` (L265), `KyutaiSpeechToTextDecoderLayer` (L354), `KyutaiSpeechToTextPreTrainedModel` (L407) … 4 more top-level declarations. |
| [`src/transformers/models/kyutai_speech_to_text/modular_kyutai_speech_to_text.py`#L39](../../../../OSS/transformers/src/transformers/models/kyutai_speech_to_text/modular_kyutai_speech_to_text.py#L39) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `KyutaiSpeechToTextFeatureExtractor` (L39), `KyutaiSpeechToTextPreTrainedModel` (L216), `KyutaiSpeechToTextConv1dPaddingCache` (L226), `KyutaiSpeechToTextEmbeddings` (L230), `KyutaiSpeechToTextModel` (L255), `KyutaiSpeechToTextForConditionalGeneration` (L261). |
| [`src/transformers/models/kyutai_speech_to_text/processing_kyutai_speech_to_text.py`#L22](../../../../OSS/transformers/src/transformers/models/kyutai_speech_to_text/processing_kyutai_speech_to_text.py#L22) | Python implementation/support module; key declarations: KyutaiSpeechToTextProcessor **Declarations:** `KyutaiSpeechToTextProcessor` (L22). |
| [`tests/models/kyutai_speech_to_text/__init__.py`](../../../../OSS/transformers/tests/models/kyutai_speech_to_text/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/kyutai_speech_to_text/test_modeling_kyutai_speech_to_text.py`#L63](../../../../OSS/transformers/tests/models/kyutai_speech_to_text/test_modeling_kyutai_speech_to_text.py#L63) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `KyutaiSpeechToTextModelTester` (L63), `KyutaiSpeechToTextModelTest` (L242), `KyutaiSpeechToTextBf16Test` (L554), `KyutaiSpeechToTextForConditionalGenerationIntegrationTests` (L622). |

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
