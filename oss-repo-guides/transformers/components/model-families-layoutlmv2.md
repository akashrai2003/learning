# Layoutlmv2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/layoutlmv2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/layoutlmv2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LayoutLMV2` (L18), `Overview` (L20), `Usage tips` (L62), `Resources` (L132), `Usage: LayoutLMv2Processor` (L153), `dict_keys(['input_ids', 'token_type_ids', 'attention_mask', 'bbox', 'image'])` (L209). |
| [`src/transformers/models/layoutlmv2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/layoutlmv2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/layoutlmv2/configuration_layoutlmv2.py`#L29](../../../../OSS/transformers/src/transformers/models/layoutlmv2/configuration_layoutlmv2.py#L29) | LayoutLMv2 model configuration; key declarations: LayoutLMv2Config **Declarations:** `LayoutLMv2Config` (L29). |
| [`src/transformers/models/layoutlmv2/image_processing_layoutlmv2.py`#L42](../../../../OSS/transformers/src/transformers/models/layoutlmv2/image_processing_layoutlmv2.py#L42) | Image processor class for LayoutLMv2.; key declarations: normalize_box, apply_tesseract, LayoutLMv2ImageProcessorKwargs, LayoutLMv2ImageProcessor **Declarations:** `normalize_box` (L42), `apply_tesseract` (L51), `LayoutLMv2ImageProcessorKwargs` (L98), `LayoutLMv2ImageProcessor` (L118). |
| [`src/transformers/models/layoutlmv2/image_processing_pil_layoutlmv2.py`#L43](../../../../OSS/transformers/src/transformers/models/layoutlmv2/image_processing_pil_layoutlmv2.py#L43) | Image processor class for LayoutLMv2.; key declarations: LayoutLMv2ImageProcessorKwargs, normalize_box, apply_tesseract, LayoutLMv2ImageProcessorPil **Declarations:** `LayoutLMv2ImageProcessorKwargs` (L43), `normalize_box` (L63), `apply_tesseract` (L73), `LayoutLMv2ImageProcessorPil` (L121). |
| [`src/transformers/models/layoutlmv2/modeling_layoutlmv2.py`#L53](../../../../OSS/transformers/src/transformers/models/layoutlmv2/modeling_layoutlmv2.py#L53) | PyTorch LayoutLMv2 model.; key declarations: LayoutLMv2Embeddings, LayoutLMv2SelfAttention, LayoutLMv2Attention, LayoutLMv2SelfOutput, LayoutLMv2Intermediate, LayoutLMv2Output, LayoutLMv2Layer, relative_position_bucket **Declarations:** `LayoutLMv2Embeddings` (L53), `LayoutLMv2SelfAttention` (L98), `LayoutLMv2Attention` (L181), `LayoutLMv2SelfOutput` (L207), `LayoutLMv2Intermediate` (L222), `LayoutLMv2Output` (L238), `LayoutLMv2Layer` (L252), `relative_position_bucket` (L289), `LayoutLMv2Encoder` (L333), `LayoutLMv2PreTrainedModel` (L421), `my_convert_sync_batchnorm` (L450), `LayoutLMv2VisualBackbone` (L474) … 5 more top-level declarations. |
| [`src/transformers/models/layoutlmv2/processing_layoutlmv2.py`#L24](../../../../OSS/transformers/src/transformers/models/layoutlmv2/processing_layoutlmv2.py#L24) | Processor class for LayoutLMv2.; key declarations: LayoutLMv2Processor **Declarations:** `LayoutLMv2Processor` (L24). |
| [`src/transformers/models/layoutlmv2/tokenization_layoutlmv2.py`#L112](../../../../OSS/transformers/src/transformers/models/layoutlmv2/tokenization_layoutlmv2.py#L112) | Tokenization class for LayoutLMv2. Based on WordPiece.; key declarations: LayoutLMv2Tokenizer **Declarations:** `LayoutLMv2Tokenizer` (L112). |
| [`tests/models/layoutlmv2/__init__.py`](../../../../OSS/transformers/tests/models/layoutlmv2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/layoutlmv2/test_image_processing_layoutlmv2.py`#L42](../../../../OSS/transformers/tests/models/layoutlmv2/test_image_processing_layoutlmv2.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv2ImageProcessingTester` (L42), `LayoutLMv2ImageProcessingTest` (L52). |
| [`tests/models/layoutlmv2/test_modeling_layoutlmv2.py`#L48](../../../../OSS/transformers/tests/models/layoutlmv2/test_modeling_layoutlmv2.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv2ModelTester` (L48), `LayoutLMv2ModelTest` (L266), `prepare_layoutlmv2_batch_inputs` (L479), `LayoutLMv2ModelIntegrationTest` (L494). |
| [`tests/models/layoutlmv2/test_processing_layoutlmv2.py`#L36](../../../../OSS/transformers/tests/models/layoutlmv2/test_processing_layoutlmv2.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv2ProcessorTest` (L36), `LayoutLMv2ProcessorIntegrationTests` (L157). |
| [`tests/models/layoutlmv2/test_tokenization_layoutlmv2.py`#L56](../../../../OSS/transformers/tests/models/layoutlmv2/test_tokenization_layoutlmv2.py#L56) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LayoutLMv2TokenizationTest` (L56). |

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
