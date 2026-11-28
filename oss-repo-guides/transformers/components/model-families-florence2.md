# Florence2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/florence2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/florence2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Florence-2` (L18), `Overview` (L26), `pip install bitsandbytes` (L96), `Notes` (L136), `Resources` (L156), `Florence2VisionConfig` (L161). |
| [`src/transformers/models/florence2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/florence2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/florence2/configuration_florence2.py`#L29](../../../../OSS/transformers/src/transformers/models/florence2/configuration_florence2.py#L29) | depths (`Tuple[int]`, *optional*, defaults to `(1, 1, 9, 1)`):
    The depth of the model.
patch_stride (`Tuple[int]`, *optional*, defaults to `(4, 2, 2, 2)`):
    The patch stride of the image.
patch_padding (`Tuple[int; key declarations: Florence2VisionConfig, Florence2Config **Declarations:** `Florence2VisionConfig` (L29), `Florence2Config` (L85). |
| [`src/transformers/models/florence2/convert_florence2_original_pytorch_to_hf.py`#L31](../../../../OSS/transformers/src/transformers/models/florence2/convert_florence2_original_pytorch_to_hf.py#L31) | The function helps in renaming vision convolution embedding layer weights.

Args:
    idx: stage number in original model; key declarations: convert_config, vision_conv_embeddings, vision_spatial_block, vision_channel_block, multi_modal_projector, language_model, convert_florence2_checkpoint **Declarations:** `convert_config` (L31), `vision_conv_embeddings` (L42), `vision_spatial_block` (L77), `vision_channel_block` (L185), `multi_modal_projector` (L293), `language_model` (L322), `convert_florence2_checkpoint` (L332). |
| [`src/transformers/models/florence2/modeling_florence2.py`#L57](../../../../OSS/transformers/src/transformers/models/florence2/modeling_florence2.py#L57) | This module learns positional embeddings up to a fixed maximum size.; key declarations: Florence2VisionLearnedAbsolutePositionEmbedding2D, Florence2VisionPositionalEmbeddingCosine1D, Florence2VisionMLP, Florence2VisionConvEmbed, Florence2DropPath, eager_attention_forward, Florence2VisionChannelAttention, Florence2VisionChannelBlock **Declarations:** `Florence2VisionLearnedAbsolutePositionEmbedding2D` (L57), `Florence2VisionPositionalEmbeddingCosine1D` (L82), `Florence2VisionMLP` (L117), `Florence2VisionConvEmbed` (L132), `Florence2DropPath` (L172), `eager_attention_forward` (L196), `Florence2VisionChannelAttention` (L224), `Florence2VisionChannelBlock` (L263), `Florence2VisionWindowAttention` (L325), `Florence2VisionSpatialBlock` (L402), `Florence2VisionBlock` (L462), `Florence2VisionPreTrainedModel` (L489) … 8 more top-level declarations. |
| [`src/transformers/models/florence2/modular_florence2.py`#L50](../../../../OSS/transformers/src/transformers/models/florence2/modular_florence2.py#L50) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Florence2VisionConfig` (L50), `Florence2Config` (L106), `Florence2Processor` (L143), `Florence2PostProcessor` (L372), `Florence2VisionLearnedAbsolutePositionEmbedding2D` (L791), `Florence2VisionPositionalEmbeddingCosine1D` (L816), `Florence2VisionMLP` (L851), `Florence2VisionConvEmbed` (L859), `Florence2DropPath` (L899), `Florence2VisionChannelAttention` (L903), `Florence2VisionChannelBlock` (L942), `Florence2VisionWindowAttention` (L1004) … 10 more top-level declarations. |
| [`src/transformers/models/florence2/processing_florence2.py`#L35](../../../../OSS/transformers/src/transformers/models/florence2/processing_florence2.py#L35) | Post-processor for Florence-2 model outputs. Parses generated text into structured results for various tasks
like object detection, OCR, phrase grounding, etc.

Args:
    tokenizer (`PreTrainedTokenizer`):
        The to; key declarations: Florence2Processor, Florence2PostProcessor **Declarations:** `Florence2Processor` (L35), `Florence2PostProcessor` (L264). |
| [`tests/models/florence2/__init__.py`](../../../../OSS/transformers/tests/models/florence2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/florence2/test_modeling_florence2.py`#L46](../../../../OSS/transformers/tests/models/florence2/test_modeling_florence2.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Florence2VisionText2TextModelTester` (L46), `Florence2ForConditionalGenerationModelTest` (L199), `prepare_img` (L236), `Florence2ForConditionalGenerationIntegrationTest` (L244). |
| [`tests/models/florence2/test_processing_florence2.py`#L31](../../../../OSS/transformers/tests/models/florence2/test_processing_florence2.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Florence2ProcessorTest` (L31). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
