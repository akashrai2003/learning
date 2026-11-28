# Markuplm model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/markuplm.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/markuplm.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MarkupLM` (L18), `Overview` (L20), `Usage tips` (L47), `Usage: MarkupLMProcessor` (L58), `note that you can also add provide all tokenizer parameters here such as padding, truncation` (L111), `Resources` (L208). |
| [`src/transformers/models/markuplm/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/markuplm/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/markuplm/configuration_markuplm.py`#L24](../../../../OSS/transformers/src/transformers/models/markuplm/configuration_markuplm.py#L24) | MarkupLM model configuration; key declarations: MarkupLMConfig **Declarations:** `MarkupLMConfig` (L24). |
| [`src/transformers/models/markuplm/feature_extraction_markuplm.py`#L32](../../../../OSS/transformers/src/transformers/models/markuplm/feature_extraction_markuplm.py#L32) | Feature extractor class for MarkupLM.; key declarations: MarkupLMFeatureExtractor **Declarations:** `MarkupLMFeatureExtractor` (L32). |
| [`src/transformers/models/markuplm/modeling_markuplm.py`#L45](../../../../OSS/transformers/src/transformers/models/markuplm/modeling_markuplm.py#L45) | PyTorch MarkupLM model.; key declarations: XPathEmbeddings, MarkupLMEmbeddings, MarkupLMSelfOutput, MarkupLMIntermediate, MarkupLMOutput, MarkupLMPooler, MarkupLMPredictionHeadTransform, MarkupLMLMPredictionHead **Declarations:** `XPathEmbeddings` (L45), `MarkupLMEmbeddings` (L95), `MarkupLMSelfOutput` (L209), `MarkupLMIntermediate` (L224), `MarkupLMOutput` (L240), `MarkupLMPooler` (L255), `MarkupLMPredictionHeadTransform` (L271), `MarkupLMLMPredictionHead` (L289), `MarkupLMOnlyMLMHead` (L306), `eager_attention_forward` (L317), `MarkupLMSelfAttention` (L340), `MarkupLMAttention` (L395) … 7 more top-level declarations. |
| [`src/transformers/models/markuplm/processing_markuplm.py`#L25](../../../../OSS/transformers/src/transformers/models/markuplm/processing_markuplm.py#L25) | Processor class for MarkupLM.; key declarations: MarkupLMProcessor **Declarations:** `MarkupLMProcessor` (L25). |
| [`src/transformers/models/markuplm/tokenization_markuplm.py`#L91](../../../../OSS/transformers/src/transformers/models/markuplm/tokenization_markuplm.py#L91) | Construct a MarkupLM tokenizer. Based on byte-level Byte-Pair-Encoding (BPE).

[`MarkupLMTokenizer`] can be used to turn HTML strings into to token-level `input_ids`, `attention_mask`,
`token_type_ids`, `xpath_tags_seq` ; key declarations: MarkupLMTokenizer **Declarations:** `MarkupLMTokenizer` (L91). |
| [`tests/models/markuplm/__init__.py`](../../../../OSS/transformers/tests/models/markuplm/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/markuplm/test_feature_extraction_markuplm.py`#L28](../../../../OSS/transformers/tests/models/markuplm/test_feature_extraction_markuplm.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MarkupLMFeatureExtractionTester` (L28), `get_html_strings` (L36), `MarkupLMFeatureExtractionTest` (L75). |
| [`tests/models/markuplm/test_modeling_markuplm.py`#L42](../../../../OSS/transformers/tests/models/markuplm/test_modeling_markuplm.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MarkupLMModelTester` (L42), `MarkupLMModelTest` (L258), `prepare_html_string` (L326), `MarkupLMModelIntegrationTest` (L346). |
| [`tests/models/markuplm/test_processing_markuplm.py`#L43](../../../../OSS/transformers/tests/models/markuplm/test_processing_markuplm.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MarkupLMProcessorTest` (L43), `MarkupLMProcessorIntegrationTests` (L137). |
| [`tests/models/markuplm/test_tokenization_markuplm.py`#L43](../../../../OSS/transformers/tests/models/markuplm/test_tokenization_markuplm.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MarkupLMTokenizationTest` (L43). |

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
