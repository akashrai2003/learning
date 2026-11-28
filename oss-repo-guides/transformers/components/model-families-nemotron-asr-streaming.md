# Nemotron Asr Streaming model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nemotron_asr_streaming.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/nemotron_asr_streaming.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Nemotron ASR Streaming` (L18), `Overview` (L20), `Usage` (L24), `Offline transcription` (L26), `Streaming transcription` (L67), `Iterate over the streamer to get text chunks as they are generated` (L133). |
| [`src/transformers/models/nemotron_asr_streaming/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nemotron_asr_streaming/configuration_nemotron_asr_streaming.py`#L31](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/configuration_nemotron_asr_streaming.py#L31) | convolution_bias (`bool`, *optional*, defaults to `True`):
    Whether to use bias in convolutions of the conformer's convolution module.
conv_kernel_size (`int`, *optional*, defaults to 9):
    The kernel size of the co; key declarations: NemotronAsrStreamingEncoderConfig, NemotronAsrStreamingConfig **Declarations:** `NemotronAsrStreamingEncoderConfig` (L31), `NemotronAsrStreamingConfig` (L119). |
| [`src/transformers/models/nemotron_asr_streaming/convert_nemotron_asr_streaming_to_hf.py`#L78](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/convert_nemotron_asr_streaming_to_hf.py#L78) | Convert a NeMo cache-aware streaming RNN-T checkpoint (e.g. `nvidia/nemotron-speech-streaming-en-0.6b`)
to the HuggingFace `NemotronAsrStreaming` format.

Adapted from `src/transformers/models/parakeet/convert_nemo_to_hf; key declarations: convert_key, extract_nemo_archive, write_processor, convert_encoder_config, _resolve_transducer_labels, convert_rnnt_config, load_and_convert_rnnt_state_dict, write_rnnt_model **Declarations:** `convert_key` (L78), `extract_nemo_archive` (L84), `write_processor` (L160), `convert_encoder_config` (L246), `_resolve_transducer_labels` (L322), `convert_rnnt_config` (L340), `load_and_convert_rnnt_state_dict` (L382), `write_rnnt_model` (L402), `main` (L440). |
| [`src/transformers/models/nemotron_asr_streaming/feature_extraction_nemotron_asr_streaming.py`#L40](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/feature_extraction_nemotron_asr_streaming.py#L40) | Constructs a NemotronAsrStreaming feature extractor.

This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains
most of the main methods. Users should refer to th; key declarations: NemotronAsrStreamingFeatureExtractor **Declarations:** `NemotronAsrStreamingFeatureExtractor` (L40). |
| [`src/transformers/models/nemotron_asr_streaming/generation_nemotron_asr_streaming.py`#L28](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/generation_nemotron_asr_streaming.py#L28) | Generation mixin for NemotronAsrStreaming RNN-T models.

Inherits the shared transducer machinery from [`ParakeetRNNTGenerationMixin`] (encoder frame tracking,
decoder cache preparation, encoder-exhaustion stopping, per-; key declarations: NemotronAsrStreamingRNNTDecoderCache, NemotronAsrStreamingGenerateOutput, NemotronAsrStreamingGenerationMixin **Declarations:** `NemotronAsrStreamingRNNTDecoderCache` (L28), `NemotronAsrStreamingGenerateOutput` (L31), `NemotronAsrStreamingGenerationMixin` (L34). |
| [`src/transformers/models/nemotron_asr_streaming/modeling_nemotron_asr_streaming.py`#L60](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/modeling_nemotron_asr_streaming.py#L60) | attention_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):
    Mask to avoid performing attention on padding token indices after sequence compression. Returned because the
    sequence length m; key declarations: NemotronAsrStreamingEncoderCausalConv1dCacheLayer, NemotronAsrStreamingEncoderCausalConv2dCacheLayer, NemotronAsrStreamingEncoderCausalConvPaddingCache, NemotronAsrStreamingConv1dCacheLayer, NemotronAsrStreamingConv1dPaddingCache, NemotronAsrStreamingEncoderCausalConv1d, NemotronAsrStreamingEncoderCausalConv2D, NemotronAsrStreamingEncoderModelOutput **Declarations:** `NemotronAsrStreamingEncoderCausalConv1dCacheLayer` (L60), `NemotronAsrStreamingEncoderCausalConv2dCacheLayer` (L107), `NemotronAsrStreamingEncoderCausalConvPaddingCache` (L152), `NemotronAsrStreamingConv1dCacheLayer` (L169), `NemotronAsrStreamingConv1dPaddingCache` (L216), `NemotronAsrStreamingEncoderCausalConv1d` (L229), `NemotronAsrStreamingEncoderCausalConv2D` (L264), `NemotronAsrStreamingEncoderModelOutput` (L326), `NemotronAsrStreamingEncoderRelPositionalEncoding` (L345), `NemotronAsrStreamingEncoderConvolutionModule` (L382), `rotate_half` (L462), `apply_rotary_pos_emb` (L470) … 12 more top-level declarations. |
| [`src/transformers/models/nemotron_asr_streaming/modular_nemotron_asr_streaming.py`#L73](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/modular_nemotron_asr_streaming.py#L73) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `NemotronAsrStreamingEncoderConfig` (L73), `NemotronAsrStreamingConfig` (L133), `NemotronAsrStreamingFeatureExtractor` (L171), `NemotronAsrStreamingEncoderCausalConv1dCacheLayer` (L406), `NemotronAsrStreamingEncoderCausalConv2dCacheLayer` (L409), `NemotronAsrStreamingEncoderCausalConvPaddingCache` (L450), `NemotronAsrStreamingEncoderCausalConv1d` (L467), `NemotronAsrStreamingEncoderCausalConv2D` (L470), `NemotronAsrStreamingEncoderModelOutput` (L532), `NemotronAsrStreamingEncoderRelPositionalEncoding` (L551), `NemotronAsrStreamingEncoderConvolutionModule` (L575), `NemotronAsrStreamingEncoderAttention` (L624) … 11 more top-level declarations. |
| [`src/transformers/models/nemotron_asr_streaming/processing_nemotron_asr_streaming.py`#L34](../../../../OSS/transformers/src/transformers/models/nemotron_asr_streaming/processing_nemotron_asr_streaming.py#L34) | Python implementation/support module; key declarations: NemotronAsrStreamingProcessor **Declarations:** `NemotronAsrStreamingProcessor` (L34). |
| [`tests/models/nemotron_asr_streaming/__init__.py`](../../../../OSS/transformers/tests/models/nemotron_asr_streaming/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nemotron_asr_streaming/test_modeling_nemotron_asr_streaming.py`#L57](../../../../OSS/transformers/tests/models/nemotron_asr_streaming/test_modeling_nemotron_asr_streaming.py#L57) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NemotronAsrStreamingEncoderModelTester` (L57), `NemotronAsrStreamingEncoderModelTest` (L106), `NemotronAsrStreamingForRNNTModelTester` (L116), `NemotronAsrStreamingForRNNTModelTest` (L153), `NemotronAsrStreamingForRNNTIntegrationTest` (L192). |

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
