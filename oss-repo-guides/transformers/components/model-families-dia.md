# Dia model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 15

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/dia.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/dia.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Dia` (L18), `Overview` (L27), `Usage Tips` (L39), `Generation with Text` (L41), `save audio to a file` (L56), `Generation with Text and Audio (Voice Cloning)` (L61). |
| [`src/transformers/models/dia/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/dia/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/dia/configuration_dia.py`#L28](../../../../OSS/transformers/src/transformers/models/dia/configuration_dia.py#L28) | Dia model configuration; key declarations: DiaEncoderConfig, DiaDecoderConfig, DiaConfig **Declarations:** `DiaEncoderConfig` (L28), `DiaDecoderConfig` (L47), `DiaConfig` (L87). |
| [`src/transformers/models/dia/convert_dia_to_hf.py`#L64](../../../../OSS/transformers/src/transformers/models/dia/convert_dia_to_hf.py#L64) | Converts a Dia model in Nari Labs format to Hugging Face format.; key declarations: get_generation_config, convert_dia_model_to_hf **Declarations:** `get_generation_config` (L64), `convert_dia_model_to_hf` (L77). |
| [`src/transformers/models/dia/feature_extraction_dia.py`#L26](../../../../OSS/transformers/src/transformers/models/dia/feature_extraction_dia.py#L26) | Feature extractor class for Dia; key declarations: DiaFeatureExtractor **Declarations:** `DiaFeatureExtractor` (L26). |
| [`src/transformers/models/dia/generation_dia.py`#L42](../../../../OSS/transformers/src/transformers/models/dia/generation_dia.py#L42) | Python implementation/support module; key declarations: DiaGenerationMixin **Declarations:** `DiaGenerationMixin` (L42). |
| [`src/transformers/models/dia/modeling_dia.py`#L54](../../../../OSS/transformers/src/transformers/models/dia/modeling_dia.py#L54) | In order to efficiently compute the audio embedding from the 9 different channels,
we vectorize the embedding process by using a single embedding layer and an offset.
Example:
- num_embeds = 4
- vocab_size = 8
- num_chan; key declarations: DiaPreTrainedModel, DiaMultiChannelEmbedding, DiaMLP, DiaRMSNorm, DiaRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv **Declarations:** `DiaPreTrainedModel` (L54), `DiaMultiChannelEmbedding` (L72), `DiaMLP` (L102), `DiaRMSNorm` (L121), `DiaRotaryEmbedding` (L141), `rotate_half` (L187), `apply_rotary_pos_emb` (L195), `repeat_kv` (L220), `eager_attention_forward` (L232), `DiaSelfAttention` (L258), `DiaCrossAttention` (L321), `DiaEncoderLayer` (L396) … 5 more top-level declarations. |
| [`src/transformers/models/dia/modular_dia.py`#L53](../../../../OSS/transformers/src/transformers/models/dia/modular_dia.py#L53) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DiaPreTrainedModel` (L53), `DiaMultiChannelEmbedding` (L71), `DiaMLP` (L101), `DiaRMSNorm` (L105), `DiaRotaryEmbedding` (L109), `DiaSelfAttention` (L113), `DiaCrossAttention` (L135), `DiaEncoderLayer` (L210), `DiaEncoder` (L243), `DiaDecoderLayer` (L300), `DiaDecoder` (L358), `DiaModel` (L458) … 1 more top-level declarations. |
| [`src/transformers/models/dia/processing_dia.py`#L32](../../../../OSS/transformers/src/transformers/models/dia/processing_dia.py#L32) | Processor class for Dia; key declarations: DiaAudioKwargs, DiaProcessorKwargs, DiaProcessor **Declarations:** `DiaAudioKwargs` (L32), `DiaProcessorKwargs` (L60), `DiaProcessor` (L66). |
| [`src/transformers/models/dia/tokenization_dia.py`#L23](../../../../OSS/transformers/src/transformers/models/dia/tokenization_dia.py#L23) | Tokenization class for Dia.; key declarations: DiaTokenizer **Declarations:** `DiaTokenizer` (L23). |
| [`tests/models/dia/__init__.py`](../../../../OSS/transformers/tests/models/dia/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/dia/test_feature_extraction_dia.py`#L34](../../../../OSS/transformers/tests/models/dia/test_feature_extraction_dia.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.dac.test_feature_extraction_dac.DacFeatureExtractionTester.__init__`. **Declarations:** `DiaFeatureExtractionTester` (L34), `DiaFeatureExtractionTest` (L87). |
| [`tests/models/dia/test_modeling_dia.py`#L68](../../../../OSS/transformers/tests/models/dia/test_modeling_dia.py#L68) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DiaModelTester` (L68), `DiaModelTest` (L216), `DiaForConditionalGenerationIntegrationTest` (L533). |
| [`tests/models/dia/test_processing_dia.py`#L32](../../../../OSS/transformers/tests/models/dia/test_processing_dia.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.utils.test_modeling_utils.check_models_equal`. **Declarations:** `check_models_equal` (L32), `DiaProcessorTest` (L42). |
| [`tests/models/dia/test_tokenization_dia.py`#L29](../../../../OSS/transformers/tests/models/dia/test_tokenization_dia.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DiaTokenizerTest` (L29). |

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
