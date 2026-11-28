# Parakeet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 15

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/parakeet.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/parakeet.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Parakeet` (L22), `Overview` (L24), `Usage` (L52), `ParakeetForCTC usage` (L54), `{'text': 'yesterday it was thirty five degrees in barcelona but today the temperature will go down to minus twenty degrees'}` (L66), `ParakeetForRNNT usage` (L94). |
| [`src/transformers/models/parakeet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/parakeet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/parakeet/configuration_parakeet.py`#L23](../../../../OSS/transformers/src/transformers/models/parakeet/configuration_parakeet.py#L23) | convolution_bias (`bool`, *optional*, defaults to `True`):
    Whether to use bias in convolutions of the conformer's convolution module.
conv_kernel_size (`int`, *optional*, defaults to 9):
    The kernel size of the co; key declarations: ParakeetEncoderConfig, ParakeetCTCConfig, ParakeetRNNTConfig, ParakeetTDTConfig **Declarations:** `ParakeetEncoderConfig` (L23), `ParakeetCTCConfig` (L90), `ParakeetRNNTConfig` (L133), `ParakeetTDTConfig` (L181). |
| [`src/transformers/models/parakeet/convert_nemo_to_hf.py`#L64](../../../../OSS/transformers/src/transformers/models/parakeet/convert_nemo_to_hf.py#L64) | Extract .nemo file (tar archive) and return paths to important files.; key declarations: convert_key, extract_nemo_archive, write_processor, convert_encoder_config, load_and_convert_state_dict, write_ctc_model, convert_tdt_config, load_and_convert_tdt_state_dict **Declarations:** `convert_key` (L64), `extract_nemo_archive` (L70), `write_processor` (L147), `convert_encoder_config` (L235), `load_and_convert_state_dict` (L288), `write_ctc_model` (L302), `convert_tdt_config` (L327), `load_and_convert_tdt_state_dict` (L358), `write_tdt_model` (L376), `convert_rnnt_config` (L418), `write_rnnt_model` (L445), `write_model` (L488) … 1 more top-level declarations. |
| [`src/transformers/models/parakeet/feature_extraction_parakeet.py`#L36](../../../../OSS/transformers/src/transformers/models/parakeet/feature_extraction_parakeet.py#L36) | Constructs a Parakeet feature extractor.

This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains
most of the main methods. Users should refer to this superclas; key declarations: ParakeetFeatureExtractor **Declarations:** `ParakeetFeatureExtractor` (L36). |
| [`src/transformers/models/parakeet/generation_parakeet.py`#L24](../../../../OSS/transformers/src/transformers/models/parakeet/generation_parakeet.py#L24) | Outputs of Parakeet transducer (RNN-T / TDT) generation.

Args:
    sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):
        Generated token sequences (including blank tokens).
    durations (`tor; key declarations: ParakeetRNNTDecoderCache, ParakeetTDTDecoderCache, ParakeetRNNTGenerateOutput, EncoderExhaustedCriteria, ParakeetRNNTGenerationMixin, ParakeetTDTGenerationMixin **Declarations:** `ParakeetRNNTDecoderCache` (L24), `ParakeetTDTDecoderCache` (L87), `ParakeetRNNTGenerateOutput` (L91), `EncoderExhaustedCriteria` (L114), `ParakeetRNNTGenerationMixin` (L126), `ParakeetTDTGenerationMixin` (L274). |
| [`src/transformers/models/parakeet/modeling_parakeet.py`#L55](../../../../OSS/transformers/src/transformers/models/parakeet/modeling_parakeet.py#L55) | attention_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):
    Mask to avoid performing attention on padding token indices after sequence compression. Returned because the
    sequence length m; key declarations: ParakeetEncoderModelOutput, ParakeetEncoderRelPositionalEncoding, ParakeetEncoderFeedForward, ParakeetEncoderConvolutionModule, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward **Declarations:** `ParakeetEncoderModelOutput` (L55), `ParakeetEncoderRelPositionalEncoding` (L68), `ParakeetEncoderFeedForward` (L97), `ParakeetEncoderConvolutionModule` (L112), `rotate_half` (L184), `apply_rotary_pos_emb` (L192), `repeat_kv` (L217), `eager_attention_forward` (L229), `ParakeetEncoderAttention` (L255), `ParakeetEncoderSubsamplingConv2D` (L351), `ParakeetEncoderBlock` (L420), `ParakeetPreTrainedModel` (L468) … 11 more top-level declarations. |
| [`src/transformers/models/parakeet/modular_parakeet.py`#L60](../../../../OSS/transformers/src/transformers/models/parakeet/modular_parakeet.py#L60) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `ParakeetEncoderModelOutput` (L60), `ParakeetEncoderRelPositionalEncoding` (L73), `ParakeetEncoderFeedForward` (L102), `ParakeetEncoderConvolutionModule` (L117), `ParakeetEncoderAttention` (L122), `ParakeetEncoderSubsamplingConv2D` (L198), `ParakeetEncoderBlock` (L267), `ParakeetPreTrainedModel` (L315), `ParakeetEncoder` (L381), `ParakeetCTCGenerateOutput` (L478), `ParakeetGenerateOutput` (L502), `ParakeetEncoderCTCHead` (L514) … 7 more top-level declarations. |
| [`src/transformers/models/parakeet/processing_parakeet.py`#L29](../../../../OSS/transformers/src/transformers/models/parakeet/processing_parakeet.py#L29) | Python implementation/support module; key declarations: ParakeetProcessor **Declarations:** `ParakeetProcessor` (L29). |
| [`src/transformers/models/parakeet/tokenization_parakeet.py`#L20](../../../../OSS/transformers/src/transformers/models/parakeet/tokenization_parakeet.py#L20) | Inherits all methods from [`PreTrainedTokenizerFast`]. Users should refer to this superclass for more information regarding those methods,
except for `_decode` which is overridden to adapt it to CTC decoding:
1. Group co; key declarations: ParakeetTokenizer **Declarations:** `ParakeetTokenizer` (L20). |
| [`tests/models/parakeet/__init__.py`](../../../../OSS/transformers/tests/models/parakeet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/parakeet/test_feature_extraction_parakeet.py`#L36](../../../../OSS/transformers/tests/models/parakeet/test_feature_extraction_parakeet.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`. **Declarations:** `ParakeetFeatureExtractionTester` (L36), `ParakeetFeatureExtractionTest` (L90). |
| [`tests/models/parakeet/test_modeling_parakeet.py`#L53](../../../../OSS/transformers/tests/models/parakeet/test_modeling_parakeet.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TDTLossTest` (L53), `RNNTLossTest` (L131), `ParakeetEncoderModelTester` (L211), `ParakeetEncoderModelTest` (L333), `ParakeetForCTCModelTester` (L358), `ParakeetForCTCModelTest` (L410), `ParakeetForCTCIntegrationTest` (L474), `ParakeetForTDTModelTester` (L543), `ParakeetForTDTModelTest` (L623), `ParakeetForTDTIntegrationTest` (L719), `ParakeetForRNNTModelTester` (L864), `ParakeetForRNNTModelTest` (L944) … 1 more top-level declarations. |
| [`tests/models/parakeet/test_processing_parakeet.py`#L25](../../../../OSS/transformers/tests/models/parakeet/test_processing_parakeet.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ParakeetProcessorTest` (L25). |
| [`tests/models/parakeet/test_tokenization_parakeet.py`#L23](../../../../OSS/transformers/tests/models/parakeet/test_tokenization_parakeet.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ParakeetTokenizationTest` (L23). |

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

**Coverage note:** these 15 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
