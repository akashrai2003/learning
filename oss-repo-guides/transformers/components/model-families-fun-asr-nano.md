# Fun Asr Nano model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/fun_asr_nano.md`#L15](../../../../OSS/transformers/docs/source/en/model_doc/fun_asr_nano.md#L15) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in **Headings:** `Fun-ASR-Nano` (L15), `Overview` (L17), `Architecture` (L23), `Key Features` (L33), `Usage` (L39), `Single inference` (L41). |
| [`src/transformers/models/fun_asr_nano/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/fun_asr_nano/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/fun_asr_nano/configuration_fun_asr_nano.py`#L25](../../../../OSS/transformers/src/transformers/models/fun_asr_nano/configuration_fun_asr_nano.py#L25) | num_hidden_layers (`int`, *optional*, defaults to 70):
    Total number of encoder layers, including both the transcription layers and the subsequent timestamp
    prediction layers.
num_stacked_frames (`int`, *optional*; key declarations: FunAsrNanoEncoderConfig, FunAsrNanoAdaptorConfig, FunAsrNanoConfig **Declarations:** `FunAsrNanoEncoderConfig` (L25), `FunAsrNanoAdaptorConfig` (L62), `FunAsrNanoConfig` (L77). |
| [`src/transformers/models/fun_asr_nano/convert_fun_asr_nano_to_hf.py`#L169](../../../../OSS/transformers/src/transformers/models/fun_asr_nano/convert_fun_asr_nano_to_hf.py#L169) | Convert Fun-ASR-Nano checkpoint to Hugging Face Transformers format.

Usage:

1) Run the conversion script, downloading the original checkpoint directly from the Hub:

```bash
python src/transformers/models/fun_asr_nano/; key declarations: load_original_checkpoint, convert_key, convert_state_dict, build_config_from_yaml, convert_checkpoint **Declarations:** `load_original_checkpoint` (L169), `convert_key` (L179), `convert_state_dict` (L194), `build_config_from_yaml` (L223), `convert_checkpoint` (L272). |
| [`src/transformers/models/fun_asr_nano/feature_extraction_fun_asr_nano.py`#L33](../../../../OSS/transformers/src/transformers/models/fun_asr_nano/feature_extraction_fun_asr_nano.py#L33) | Constructs a Fun-ASR-Nano feature extractor.

This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains
most of the main methods. Users should refer to this super; key declarations: FunAsrNanoFeatureExtractor **Declarations:** `FunAsrNanoFeatureExtractor` (L33). |
| [`src/transformers/models/fun_asr_nano/modeling_fun_asr_nano.py`#L49](../../../../OSS/transformers/src/transformers/models/fun_asr_nano/modeling_fun_asr_nano.py#L49) | Multi-headed attention with the SAN-M FSMN value gate.; key declarations: FunAsrNanoPreTrainedModel, eager_attention_forward, FunAsrNanoAttention, FunAsrNanoFSMN, FunAsrNanoMLP, FunAsrNanoPositionEmbedding, FunAsrNanoEncoderLayer, FunAsrNanoEncoder **Declarations:** `FunAsrNanoPreTrainedModel` (L49), `eager_attention_forward` (L66), `FunAsrNanoAttention` (L92), `FunAsrNanoFSMN` (L156), `FunAsrNanoMLP` (L185), `FunAsrNanoPositionEmbedding` (L202), `FunAsrNanoEncoderLayer` (L225), `FunAsrNanoEncoder` (L281), `FunAsrNanoMultiModalProjector` (L344), `FunAsrNanoModelOutputWithPast` (L380), `FunAsrNanoModel` (L395), `FunAsrNanoCausalLMOutputWithPast` (L528) … 1 more top-level declarations. |
| [`src/transformers/models/fun_asr_nano/modular_fun_asr_nano.py`#L72](../../../../OSS/transformers/src/transformers/models/fun_asr_nano/modular_fun_asr_nano.py#L72) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `FunAsrNanoProcessor` (L72), `FunAsrNanoPreTrainedModel` (L229), `FunAsrNanoAttention` (L238), `FunAsrNanoFSMN` (L296), `FunAsrNanoMLP` (L325), `FunAsrNanoPositionEmbedding` (L338), `FunAsrNanoEncoderLayer` (L345), `FunAsrNanoEncoder` (L397), `FunAsrNanoMultiModalProjector` (L460), `FunAsrNanoModel` (L501), `FunAsrNanoForConditionalGeneration` (L548). |
| [`src/transformers/models/fun_asr_nano/processing_fun_asr_nano.py`#L47](../../../../OSS/transformers/src/transformers/models/fun_asr_nano/processing_fun_asr_nano.py#L47) | Python implementation/support module; key declarations: FunAsrNanoProcessor **Declarations:** `FunAsrNanoProcessor` (L47). |
| [`tests/models/fun_asr_nano/__init__.py`](../../../../OSS/transformers/tests/models/fun_asr_nano/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/fun_asr_nano/test_feature_extraction_fun_asr_nano.py`#L32](../../../../OSS/transformers/tests/models/fun_asr_nano/test_feature_extraction_fun_asr_nano.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FunAsrNanoFeatureExtractionTester` (L32), `FunAsrNanoFeatureExtractionTest` (L89). |
| [`tests/models/fun_asr_nano/test_modeling_fun_asr_nano.py`#L30](../../../../OSS/transformers/tests/models/fun_asr_nano/test_modeling_fun_asr_nano.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FunAsrNanoModelTester` (L30), `FunAsrNanoForConditionalGenerationModelTest` (L82), `FunAsrNanoIntegrationTest` (L100). |
| [`tests/models/fun_asr_nano/test_processing_fun_asr_nano.py`#L31](../../../../OSS/transformers/tests/models/fun_asr_nano/test_processing_fun_asr_nano.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FunAsrNanoProcessorTest` (L31). |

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
