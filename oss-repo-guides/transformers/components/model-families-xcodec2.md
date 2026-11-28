# Xcodec2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/xcodec2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/xcodec2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `X-Codec2` (L18), `Overview` (L24), `Usage example` (L40), `Input waveform shape: torch.Size([1, 1, 93760])` (L59), `encoder and decoder` (L61), `Audio codes shape: torch.Size([1, 1, 293])` (L64). |
| [`src/transformers/models/xcodec2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/xcodec2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/xcodec2/configuration_xcodec2.py`#L33](../../../../OSS/transformers/src/transformers/models/xcodec2/configuration_xcodec2.py#L33) | downsampling_ratios (`list[int]`, *optional*, defaults to `[2, 2, 4, 4, 5]`):
    Ratios for downsampling in the encoder.
semantic_model_config (`Union[Dict, Wav2Vec2BertConfig]`, *optional*):
    An instance of the conf; key declarations: Xcodec2Config **Declarations:** `Xcodec2Config` (L33). |
| [`src/transformers/models/xcodec2/convert_xcodec2_checkpoint.py`#L105](../../../../OSS/transformers/src/transformers/models/xcodec2/convert_xcodec2_checkpoint.py#L105) | Check if a key belongs to a semantic encoder layer beyond the ones we keep.; key declarations: permute_for_rope, map_old_key_to_new, _is_unused_semantic_layer, convert_state_dict, apply_weight_norm, remove_weight_norm, convert_checkpoint **Declarations:** `permute_for_rope` (L105), `map_old_key_to_new` (L112), `_is_unused_semantic_layer` (L125), `convert_state_dict` (L131), `apply_weight_norm` (L186), `remove_weight_norm` (L201), `convert_checkpoint` (L217). |
| [`src/transformers/models/xcodec2/feature_extraction_xcodec2.py`#L37](../../../../OSS/transformers/src/transformers/models/xcodec2/feature_extraction_xcodec2.py#L37) | Constructs a Xcodec2 feature extractor, which computes mel-filter bank features for the semantic encoder and padded
audio for the acoustic encoder.

This feature extractor inherits from [`SequenceFeatureExtractor`] which; key declarations: Xcodec2FeatureExtractor **Declarations:** `Xcodec2FeatureExtractor` (L37). |
| [`src/transformers/models/xcodec2/modeling_xcodec2.py`#L47](../../../../OSS/transformers/src/transformers/models/xcodec2/modeling_xcodec2.py#L47) | audio_values (`torch.Tensor` of shape `(batch_size, 1, sequence_length)`, *optional*):
    Decoded audio waveform values in the time domain, obtained using the decoder
    part of Xcodec2. These represent the reconstruct; key declarations: Xcodec2Output, Xcodec2EncoderOutput, Xcodec2DecoderOutput, Xcodec2RotaryEmbedding, Xcodec2MLP, rotate_half, apply_rotary_pos_emb, repeat_kv **Declarations:** `Xcodec2Output` (L47), `Xcodec2EncoderOutput` (L69), `Xcodec2DecoderOutput` (L88), `Xcodec2RotaryEmbedding` (L99), `Xcodec2MLP` (L145), `rotate_half` (L160), `apply_rotary_pos_emb` (L168), `repeat_kv` (L193), `eager_attention_forward` (L205), `Xcodec2Attention` (L231), `Xcodec2RMSNorm` (L303), `Xcodec2DecoderLayer` (L323) … 12 more top-level declarations. |
| [`src/transformers/models/xcodec2/modular_xcodec2.py`#L59](../../../../OSS/transformers/src/transformers/models/xcodec2/modular_xcodec2.py#L59) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Xcodec2Config` (L59), `Xcodec2Output` (L126), `Xcodec2EncoderOutput` (L148), `Xcodec2DecoderOutput` (L167), `Xcodec2RotaryEmbedding` (L178), `Xcodec2MLP` (L182), `Xcodec2Attention` (L189), `Xcodec2DecoderLayer` (L239), `Xcodec2SnakeBeta` (L243), `Xcodec2DownSample1d` (L247), `Xcodec2UpSample1d` (L261), `Xcodec2AntiAliasedActivation1d` (L276) … 11 more top-level declarations. |
| [`tests/models/xcodec2/__init__.py`](../../../../OSS/transformers/tests/models/xcodec2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/xcodec2/test_feature_extraction_xcodec2.py`#L33](../../../../OSS/transformers/tests/models/xcodec2/test_feature_extraction_xcodec2.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `transformers.tests.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`. **Declarations:** `Xcodec2FeatureExtractionTester` (L33), `Xcodec2FeatureExtractionTest` (L83). |
| [`tests/models/xcodec2/test_modeling_xcodec2.py`#L42](../../../../OSS/transformers/tests/models/xcodec2/test_modeling_xcodec2.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Xcodec2ModelTester` (L42), `Xcodec2ModelTest` (L143), `Xcodec2IntegrationTest` (L226). |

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
