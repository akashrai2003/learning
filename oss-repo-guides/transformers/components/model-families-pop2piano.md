# Pop2Piano model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pop2piano.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/pop2piano.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Pop2Piano` (L14), `Overview` (L17), `Usage tips` (L50), `Examples` (L66), `feel free to change the sr to a suitable value.` (L118), `Since we now generating in batch(2 audios) we must pass the attention_mask` (L125). |
| [`src/transformers/models/pop2piano/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pop2piano/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pop2piano/configuration_pop2piano.py`#L24](../../../../OSS/transformers/src/transformers/models/pop2piano/configuration_pop2piano.py#L24) | Pop2Piano model configuration; key declarations: Pop2PianoConfig **Declarations:** `Pop2PianoConfig` (L24). |
| [`src/transformers/models/pop2piano/convert_pop2piano_weights_to_hf.py`#L156](../../../../OSS/transformers/src/transformers/models/pop2piano/convert_pop2piano_weights_to_hf.py#L156) | File for loading the Pop2Piano model weights from the official repository and to show how tokenizer vocab was
constructed; key declarations: tokenize, detokenize **Declarations:** `tokenize` (L156), `detokenize` (L170). |
| [`src/transformers/models/pop2piano/feature_extraction_pop2piano.py`#L49](../../../../OSS/transformers/src/transformers/models/pop2piano/feature_extraction_pop2piano.py#L49) | Feature extractor class for Pop2Piano; key declarations: Pop2PianoFeatureExtractor **Declarations:** `Pop2PianoFeatureExtractor` (L49). |
| [`src/transformers/models/pop2piano/modeling_pop2piano.py`#L46](../../../../OSS/transformers/src/transformers/models/pop2piano/modeling_pop2piano.py#L46) | Generated/copy-linked implementation from `transformers.models.t5.modeling_t5.eager_attention_forward`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.t5.modeling_t5.eager_attention_forward`. **Declarations:** `eager_attention_forward` (L46), `Pop2PianoLayerNorm` (L79), `Pop2PianoDenseActDense` (L105), `Pop2PianoDenseGatedActDense` (L128), `Pop2PianoLayerFF` (L158), `Pop2PianoAttention` (L177), `Pop2PianoLayerSelfAttention` (L375), `Pop2PianoLayerCrossAttention` (L409), `Pop2PianoBlock` (L442), `Pop2PianoPreTrainedModel` (L523), `Pop2PianoStack` (L605), `Pop2PianoConcatEmbeddingToMel` (L747) … 1 more top-level declarations. |
| [`src/transformers/models/pop2piano/processing_pop2piano.py`#L29](../../../../OSS/transformers/src/transformers/models/pop2piano/processing_pop2piano.py#L29) | Processor class for Pop2Piano.; key declarations: Pop2PianoProcessor **Declarations:** `Pop2PianoProcessor` (L29). |
| [`src/transformers/models/pop2piano/tokenization_pop2piano.py`#L38](../../../../OSS/transformers/src/transformers/models/pop2piano/tokenization_pop2piano.py#L38) | Tokenization class for Pop2Piano.; key declarations: token_time_to_note, token_note_to_note, Pop2PianoTokenizer **Declarations:** `token_time_to_note` (L38), `token_note_to_note` (L46), `Pop2PianoTokenizer` (L62). |
| [`tests/models/pop2piano/__init__.py`](../../../../OSS/transformers/tests/models/pop2piano/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pop2piano/test_feature_extraction_pop2piano.py`#L49](../../../../OSS/transformers/tests/models/pop2piano/test_feature_extraction_pop2piano.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Pop2PianoFeatureExtractionTester` (L49), `Pop2PianoFeatureExtractionTest` (L89). |
| [`tests/models/pop2piano/test_modeling_pop2piano.py`#L46](../../../../OSS/transformers/tests/models/pop2piano/test_modeling_pop2piano.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Pop2PianoModelTester` (L46), `Pop2PianoModelTest` (L393), `Pop2PianoModelIntegrationTests` (L569). |
| [`tests/models/pop2piano/test_processing_pop2piano.py`#L64](../../../../OSS/transformers/tests/models/pop2piano/test_processing_pop2piano.py#L64) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Pop2PianoProcessorTest` (L64). |
| [`tests/models/pop2piano/test_tokenization_pop2piano.py`#L45](../../../../OSS/transformers/tests/models/pop2piano/test_tokenization_pop2piano.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Pop2PianoTokenizerTest` (L45). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
