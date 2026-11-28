# Granite Speech5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/granite_speech5.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/granite_speech5.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GraniteSpeech5` (L18), `Overview` (L20), `Usage` (L34), ``GraniteSpeech5ForCTC` usage` (L36), `{'text': 'yesterday it was 35 degrees in barcelona but today the temperature will go down to -20 degrees'}` (L48), ``device` computes the log-mel front-end on the model's accelerator, saving a host-to-device copy` (L66). |
| [`src/transformers/models/granite_speech5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/granite_speech5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/granite_speech5/configuration_granite_speech5.py`#L29](../../../../OSS/transformers/src/transformers/models/granite_speech5/configuration_granite_speech5.py#L29) | max_position_embeddings (`int`, *optional*, defaults to 512):
    Maximum relative position index of Shaw's relative positional encoding; the embedding table holds
    `2 * max_position_embeddings + 1` entries.
context_s; key declarations: GraniteSpeech5EncoderConfig, GraniteSpeech5CTCConfig **Declarations:** `GraniteSpeech5EncoderConfig` (L29), `GraniteSpeech5CTCConfig` (L97). |
| [`src/transformers/models/granite_speech5/convert_granite_speech5_to_hf.py`#L85](../../../../OSS/transformers/src/transformers/models/granite_speech5/convert_granite_speech5_to_hf.py#L85) | Convert an original Granite Speech 5.0 Turbo CTC checkpoint to the native HuggingFace
`GraniteSpeech5ForCTC` format.

The upstream checkpoint ships as a remote-code model (its `config.json` carries an `auto_map` pointing; key declarations: convert_key, convert_state_dict, check_frontend_is_supported, convert_config, convert_feature_extractor, convert_and_write_model, run_sanity_checks, main **Declarations:** `convert_key` (L85), `convert_state_dict` (L91), `check_frontend_is_supported` (L102), `convert_config` (L122), `convert_feature_extractor` (L145), `convert_and_write_model` (L157), `run_sanity_checks` (L195), `main` (L212). |
| [`src/transformers/models/granite_speech5/feature_extraction_granite_speech5.py`#L33](../../../../OSS/transformers/src/transformers/models/granite_speech5/feature_extraction_granite_speech5.py#L33) | Constructs a Granite Speech 5.0 feature extractor.

This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains
most of the main methods. Users should refer to this; key declarations: GraniteSpeech5FeatureExtractor **Declarations:** `GraniteSpeech5FeatureExtractor` (L33). |
| [`src/transformers/models/granite_speech5/modeling_granite_speech5.py`#L48](../../../../OSS/transformers/src/transformers/models/granite_speech5/modeling_granite_speech5.py#L48) | attention_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):
    Mask to avoid performing attention on padding token indices after sequence compression. Returned because the
    sequence length m; key declarations: GraniteSpeech5EncoderModelOutput, repeat_kv, eager_attention_forward, GraniteSpeech5EncoderAttention, GraniteSpeech5EncoderConvolutionModule, GraniteSpeech5EncoderFeedForward, GraniteSpeech5EncoderBlock, GraniteSpeech5EncoderSubsamplingBlock **Declarations:** `GraniteSpeech5EncoderModelOutput` (L48), `repeat_kv` (L61), `eager_attention_forward` (L73), `GraniteSpeech5EncoderAttention` (L98), `GraniteSpeech5EncoderConvolutionModule` (L174), `GraniteSpeech5EncoderFeedForward` (L205), `GraniteSpeech5EncoderBlock` (L220), `GraniteSpeech5EncoderSubsamplingBlock` (L267), `GraniteSpeech5PreTrainedModel` (L307), `downsample_attention_mask` (L354), `GraniteSpeech5Encoder` (L367), `GraniteSpeech5CTCGenerateOutput` (L465) … 1 more top-level declarations. |
| [`src/transformers/models/granite_speech5/modular_granite_speech5.py`#L47](../../../../OSS/transformers/src/transformers/models/granite_speech5/modular_granite_speech5.py#L47) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GraniteSpeech5EncoderConfig` (L47), `GraniteSpeech5CTCConfig` (L115), `GraniteSpeech5EncoderModelOutput` (L153), `GraniteSpeech5EncoderAttention` (L156), `GraniteSpeech5EncoderConvolutionModule` (L225), `downsample_attention_mask` (L256), `GraniteSpeech5EncoderBlock` (L263), `GraniteSpeech5EncoderSubsamplingBlock` (L266), `GraniteSpeech5PreTrainedModel` (L306), `GraniteSpeech5Encoder` (L338), `GraniteSpeech5ForCTC` (L439). |
| [`src/transformers/models/granite_speech5/processing_granite_speech5.py`#L26](../../../../OSS/transformers/src/transformers/models/granite_speech5/processing_granite_speech5.py#L26) | Python implementation/support module; key declarations: GraniteSpeech5Processor **Declarations:** `GraniteSpeech5Processor` (L26). |
| [`tests/models/granite_speech5/__init__.py`](../../../../OSS/transformers/tests/models/granite_speech5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/granite_speech5/test_modeling_granite_speech5.py`#L45](../../../../OSS/transformers/tests/models/granite_speech5/test_modeling_granite_speech5.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GraniteSpeech5EncoderModelTester` (L45), `GraniteSpeech5EncoderModelTest` (L137), `GraniteSpeech5ForCTCModelTester` (L159), `GraniteSpeech5ForCTCModelTest` (L208), `GraniteSpeech5ForCTCIntegrationTest` (L284). |
| [`tests/models/granite_speech5/test_processing_granite_speech5.py`#L25](../../../../OSS/transformers/tests/models/granite_speech5/test_processing_granite_speech5.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GraniteSpeech5ProcessorTest` (L25). |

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
