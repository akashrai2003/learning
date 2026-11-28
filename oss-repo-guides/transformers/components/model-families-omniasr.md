# Omniasr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/omniasr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/omniasr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `OmniASR` (L18), `Overview` (L25), `Usage` (L41), `Simple transcription` (L46), `Language hint` (L65), `Without language hint (language-agnostic)` (L81). |
| [`src/transformers/models/omniasr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/omniasr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/omniasr/configuration_omniasr.py`#L24](../../../../OSS/transformers/src/transformers/models/omniasr/configuration_omniasr.py#L24) | conv_dim (`tuple[int]` or `list[int]`, *optional*, defaults to `(512, 512, 512, 512, 512, 512, 512)`):
    A tuple of integers defining the number of input and output channels of each 1D convolutional layer in the
    fe; key declarations: OmniASRAudioConfig, OmniASRConfig **Declarations:** `OmniASRAudioConfig` (L24), `OmniASRConfig` (L95). |
| [`src/transformers/models/omniasr/convert_omniasr_to_hf.py`#L110](../../../../OSS/transformers/src/transformers/models/omniasr/convert_omniasr_to_hf.py#L110) | The mapping of the speech encoder's weights, which sit under `encoder_prefix` in the Transformers model.; key declarations: get_encoder_key_mapping, convert_state_dict, load_state_dict, param_count, _get_pos_conv, apply_weight_norm, remove_weight_norm, get_device_and_dtype **Declarations:** `get_encoder_key_mapping` (L110), `convert_state_dict` (L118), `load_state_dict` (L137), `param_count` (L155), `_get_pos_conv` (L159), `apply_weight_norm` (L167), `remove_weight_norm` (L171), `get_device_and_dtype` (L175), `get_original_encoder_config` (L187), `convert_audio_config` (L216), `get_feature_extractor` (L242), `download_tokenizer` (L252) … 3 more top-level declarations. |
| [`src/transformers/models/omniasr/feature_extraction_omniasr.py`#L33](../../../../OSS/transformers/src/transformers/models/omniasr/feature_extraction_omniasr.py#L33) | Constructs an OmniASR feature extractor.

Args:
    feature_size (`int`, *optional*, defaults to 1):
        The feature dimension of the extracted features.
    sampling_rate (`int`, *optional*, defaults to 16000):
    ; key declarations: OmniASRFeatureExtractor **Declarations:** `OmniASRFeatureExtractor` (L33). |
| [`src/transformers/models/omniasr/modeling_omniasr.py`#L45](../../../../OSS/transformers/src/transformers/models/omniasr/modeling_omniasr.py#L45) | Multi-headed attention from 'Attention Is All You Need' paper; key declarations: OmniASRPositionalConvEmbedding, eager_attention_forward, OmniASRAttention, OmniASRFeedForward, OmniASREncoderLayer, OmniASRLayerNormConvLayer, OmniASREncoderSubsamplingConv1D, OmniASRPreTrainedModel **Declarations:** `OmniASRPositionalConvEmbedding` (L45), `eager_attention_forward` (L66), `OmniASRAttention` (L94), `OmniASRFeedForward` (L179), `OmniASREncoderLayer` (L203), `OmniASRLayerNormConvLayer` (L240), `OmniASREncoderSubsamplingConv1D` (L269), `OmniASRPreTrainedModel` (L288), `OmniASREncoderModelOutput` (L328), `OmniASRAudioModel` (L347), `OmniASRBaseModelOutputWithPast` (L424), `OmniASRModel` (L439) … 1 more top-level declarations. |
| [`src/transformers/models/omniasr/modular_omniasr.py`#L44](../../../../OSS/transformers/src/transformers/models/omniasr/modular_omniasr.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `OmniASRPositionalConvEmbedding` (L44), `OmniASRAttention` (L65), `OmniASREncoderLayer` (L69), `OmniASRLayerNormConvLayer` (L91), `OmniASREncoderSubsamplingConv1D` (L99), `OmniASRPreTrainedModel` (L118), `OmniASREncoderModelOutput` (L136), `OmniASRAudioModel` (L146), `OmniASRBaseModelOutputWithPast` (L223), `OmniASRModel` (L238), `OmniASRForConditionalGeneration` (L312). |
| [`src/transformers/models/omniasr/processing_omniasr.py`#L64](../../../../OSS/transformers/src/transformers/models/omniasr/processing_omniasr.py#L64) | Python implementation/support module; key declarations: OmniASRProcessor **Declarations:** `OmniASRProcessor` (L64). |
| [`tests/models/omniasr/__init__.py`](../../../../OSS/transformers/tests/models/omniasr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/omniasr/test_feature_extraction_omniasr.py`#L33](../../../../OSS/transformers/tests/models/omniasr/test_feature_extraction_omniasr.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OmniASRFeatureExtractionTester` (L33), `OmniASRFeatureExtractionTest` (L86). |
| [`tests/models/omniasr/test_modeling_omniasr.py`#L43](../../../../OSS/transformers/tests/models/omniasr/test_modeling_omniasr.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OmniASRModelTester` (L43), `OmniASRForConditionalGenerationModelTest` (L82), `OmniASRForConditionalGenerationIntegrationTest` (L117). |
| [`tests/models/omniasr/test_processing_omniasr.py`#L37](../../../../OSS/transformers/tests/models/omniasr/test_processing_omniasr.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OmniASRProcessorTest` (L37). |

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
