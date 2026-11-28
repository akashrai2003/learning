# Layoutlmv3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/layoutlmv3.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/layoutlmv3.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LayoutLMv3` (L24), `Overview` (L26), `Usage tips` (L43), `Resources` (L51), `LayoutLMv3Config` (L85), `LayoutLMv3ImageProcessor` (L89). |
| [`src/transformers/models/layoutlmv3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/layoutlmv3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/layoutlmv3/configuration_layoutlmv3.py`#L24](../../../../OSS/transformers/src/transformers/models/layoutlmv3/configuration_layoutlmv3.py#L24) | LayoutLMv3 model configuration; key declarations: LayoutLMv3Config **Declarations:** `LayoutLMv3Config` (L24). |
| [`src/transformers/models/layoutlmv3/image_processing_layoutlmv3.py`#L48](../../../../OSS/transformers/src/transformers/models/layoutlmv3/image_processing_layoutlmv3.py#L48) | Image processor class for LayoutLMv3.; key declarations: normalize_box, apply_tesseract, LayoutLMv3ImageProcessorKwargs, LayoutLMv3ImageProcessor **Declarations:** `normalize_box` (L48), `apply_tesseract` (L57), `LayoutLMv3ImageProcessorKwargs` (L104), `LayoutLMv3ImageProcessor` (L124). |
| [`src/transformers/models/layoutlmv3/image_processing_pil_layoutlmv3.py`#L45](../../../../OSS/transformers/src/transformers/models/layoutlmv3/image_processing_pil_layoutlmv3.py#L45) | Image processor class for LayoutLMv3.; key declarations: LayoutLMv3ImageProcessorKwargs, normalize_box, apply_tesseract, LayoutLMv3ImageProcessorPil **Declarations:** `LayoutLMv3ImageProcessorKwargs` (L45), `normalize_box` (L65), `apply_tesseract` (L75), `LayoutLMv3ImageProcessorPil` (L123). |
| [`src/transformers/models/layoutlmv3/modeling_layoutlmv3.py`#L52](../../../../OSS/transformers/src/transformers/models/layoutlmv3/modeling_layoutlmv3.py#L52) | PyTorch LayoutLMv3 model.; key declarations: LayoutLMv3PatchEmbeddings, LayoutLMv3TextEmbeddings, eager_attention_forward, LayoutLMv3SelfAttention, LayoutLMv3SelfOutput, LayoutLMv3Attention, LayoutLMv3Layer, LayoutLMv3Encoder **Declarations:** `LayoutLMv3PatchEmbeddings` (L52), `LayoutLMv3TextEmbeddings` (L87), `eager_attention_forward` (L203), `LayoutLMv3SelfAttention` (L235), `LayoutLMv3SelfOutput` (L291), `LayoutLMv3Attention` (L305), `LayoutLMv3Layer` (L329), `LayoutLMv3Encoder` (L364), `LayoutLMv3Intermediate` (L480), `LayoutLMv3Output` (L496), `LayoutLMv3PreTrainedModel` (L511), `LayoutLMv3Model` (L533) … 4 more top-level declarations. |
| [`src/transformers/models/layoutlmv3/processing_layoutlmv3.py`#L24](../../../../OSS/transformers/src/transformers/models/layoutlmv3/processing_layoutlmv3.py#L24) | Processor class for LayoutLMv3.; key declarations: LayoutLMv3Processor **Declarations:** `LayoutLMv3Processor` (L24). |
| [`src/transformers/models/layoutlmv3/tokenization_layoutlmv3.py`#L114](../../../../OSS/transformers/src/transformers/models/layoutlmv3/tokenization_layoutlmv3.py#L114) | Tokenization class for LayoutLMv3. Same as LayoutLMv2, but RoBERTa-like BPE tokenization instead of WordPiece.; key declarations: LayoutLMv3Tokenizer **Declarations:** `LayoutLMv3Tokenizer` (L114). |
| [`tests/models/layoutlmv3/__init__.py`](../../../../OSS/transformers/tests/models/layoutlmv3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/layoutlmv3/test_image_processing_layoutlmv3.py`#L23](../../../../OSS/transformers/tests/models/layoutlmv3/test_image_processing_layoutlmv3.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv3ImageProcessingTester` (L23), `LayoutLMv3ImageProcessingTest` (L33). |
| [`tests/models/layoutlmv3/test_modeling_layoutlmv3.py`#L55](../../../../OSS/transformers/tests/models/layoutlmv3/test_modeling_layoutlmv3.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv3ModelTester` (L55), `LayoutLMv3ModelTest` (L256), `prepare_img` (L391), `LayoutLMv3ModelIntegrationTest` (L397). |
| [`tests/models/layoutlmv3/test_processing_layoutlmv3.py`#L34](../../../../OSS/transformers/tests/models/layoutlmv3/test_processing_layoutlmv3.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv3ProcessorTest` (L34), `LayoutLMv3ProcessorIntegrationTests` (L79). |
| [`tests/models/layoutlmv3/test_tokenization_layoutlmv3.py`#L50](../../../../OSS/transformers/tests/models/layoutlmv3/test_tokenization_layoutlmv3.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv3TokenizationTest` (L50). |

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
