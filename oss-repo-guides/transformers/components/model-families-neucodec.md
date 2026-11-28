# Neucodec model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/neucodec.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/neucodec.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `NeuCodec` (L18), `Overview` (L24), `Usage example` (L38), `Input waveform shape: torch.Size([1, 1, 93760])` (L57), `encoder and decoder` (L59), `Audio codes shape: torch.Size([1, 1, 292])` (L62). |
| [`src/transformers/models/neucodec/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/neucodec/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/neucodec/configuration_neucodec.py`#L33](../../../../OSS/transformers/src/transformers/models/neucodec/configuration_neucodec.py#L33) | downsampling_ratios (`list[int]`, *optional*, defaults to `[2, 2, 4, 4, 5]`):
    Ratios for downsampling in the encoder.
semantic_model_config (`Union[Dict, Wav2Vec2BertConfig]`, *optional*):
    An instance of the conf; key declarations: NeuCodecConfig **Declarations:** `NeuCodecConfig` (L33). |
| [`src/transformers/models/neucodec/convert_neucodec_checkpoint.py`#L118](../../../../OSS/transformers/src/transformers/models/neucodec/convert_neucodec_checkpoint.py#L118) | Check if a key belongs to a semantic encoder layer beyond the ones we keep.; key declarations: permute_for_rope, map_old_key_to_new, _is_unused_semantic_layer, convert_state_dict, apply_weight_norm, remove_weight_norm, convert_checkpoint **Declarations:** `permute_for_rope` (L118), `map_old_key_to_new` (L125), `_is_unused_semantic_layer` (L138), `convert_state_dict` (L144), `apply_weight_norm` (L199), `remove_weight_norm` (L221), `convert_checkpoint` (L242). |
| [`src/transformers/models/neucodec/feature_extraction_neucodec.py`#L42](../../../../OSS/transformers/src/transformers/models/neucodec/feature_extraction_neucodec.py#L42) | Constructs a NeuCodec feature extractor, which computes mel-filter bank features for the semantic encoder and padded
audio for the acoustic encoder.

This feature extractor inherits from [`SequenceFeatureExtractor`] whic; key declarations: NeuCodecFeatureExtractor **Declarations:** `NeuCodecFeatureExtractor` (L42). |
| [`src/transformers/models/neucodec/modeling_neucodec.py`#L52](../../../../OSS/transformers/src/transformers/models/neucodec/modeling_neucodec.py#L52) | audio_values (`torch.Tensor` of shape `(batch_size, 1, sequence_length)`, *optional*):
    Decoded audio waveform values in the time domain, obtained using the decoder
    part of NeuCodec. These represent the reconstruc; key declarations: NeuCodecOutput, NeuCodecEncoderOutput, NeuCodecDecoderOutput, NeuCodecMLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward **Declarations:** `NeuCodecOutput` (L52), `NeuCodecEncoderOutput` (L74), `NeuCodecDecoderOutput` (L93), `NeuCodecMLP` (L104), `rotate_half` (L119), `apply_rotary_pos_emb` (L127), `repeat_kv` (L152), `eager_attention_forward` (L164), `NeuCodecAttention` (L190), `NeuCodecRMSNorm` (L262), `NeuCodecDecoderLayer` (L282), `NeuCodecSnakeBeta` (L326) … 12 more top-level declarations. |
| [`src/transformers/models/neucodec/modular_neucodec.py`#L56](../../../../OSS/transformers/src/transformers/models/neucodec/modular_neucodec.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `NeuCodecConfig` (L56), `NeuCodecOutput` (L103), `NeuCodecEncoderOutput` (L107), `NeuCodecDecoderOutput` (L111), `NeuCodecPreTrainedModel` (L115), `NeuCodecModel` (L120), `NeuCodecFeatureExtractor` (L296). |
| [`tests/models/neucodec/__init__.py`](../../../../OSS/transformers/tests/models/neucodec/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/neucodec/test_feature_extraction_neucodec.py`#L33](../../../../OSS/transformers/tests/models/neucodec/test_feature_extraction_neucodec.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `transformers.tests.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`. **Declarations:** `NeuCodecFeatureExtractionTester` (L33), `NeuCodecFeatureExtractionTest` (L83). |
| [`tests/models/neucodec/test_modeling_neucodec.py`#L40](../../../../OSS/transformers/tests/models/neucodec/test_modeling_neucodec.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NeuCodecModelTester` (L40), `NeuCodecModelTest` (L146), `NeuCodecIntegrationTest` (L232). |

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
