# Tvp model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/tvp.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/tvp.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TVP` (L14), `Overview` (L17), `Usage tips and examples` (L34), `TvpConfig` (L166), `TvpImageProcessor` (L170), `TvpImageProcessorPil` (L175). |
| [`src/transformers/models/tvp/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/tvp/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/tvp/configuration_tvp.py`#L25](../../../../OSS/transformers/src/transformers/models/tvp/configuration_tvp.py#L25) | TVP model configuration; key declarations: TvpConfig **Declarations:** `TvpConfig` (L25). |
| [`src/transformers/models/tvp/image_processing_pil_tvp.py`#L36](../../../../OSS/transformers/src/transformers/models/tvp/image_processing_pil_tvp.py#L36) | Image processor class for TVP.; key declarations: get_resize_output_image_size, TvpImageProcessorKwargs, TvpImageProcessorPil **Declarations:** `get_resize_output_image_size` (L36), `TvpImageProcessorKwargs` (L56), `TvpImageProcessorPil` (L72). |
| [`src/transformers/models/tvp/image_processing_tvp.py`#L34](../../../../OSS/transformers/src/transformers/models/tvp/image_processing_tvp.py#L34) | Image processor class for TVP.; key declarations: TvpImageProcessorKwargs, TvpImageProcessor **Declarations:** `TvpImageProcessorKwargs` (L34), `TvpImageProcessor` (L50). |
| [`src/transformers/models/tvp/modeling_tvp.py`#L38](../../../../OSS/transformers/src/transformers/models/tvp/modeling_tvp.py#L38) | PyTorch TVP Model; key declarations: TvpVideoGroundingOutput, TvpLoss, TvpVisionModel, TvpVisualInputEmbedding, TvpTextInputEmbeddings, TvpAttention, TvpIntermediate, TvpOutputLayer **Declarations:** `TvpVideoGroundingOutput` (L38), `TvpLoss` (L56), `TvpVisionModel` (L136), `TvpVisualInputEmbedding` (L176), `TvpTextInputEmbeddings` (L289), `TvpAttention` (L325), `TvpIntermediate` (L395), `TvpOutputLayer` (L410), `TvpEncodeLayer` (L424), `TvpEncoder` (L450), `TvpPooler` (L503), `TvpPreTrainedModel` (L519) … 5 more top-level declarations. |
| [`src/transformers/models/tvp/processing_tvp.py`#L24](../../../../OSS/transformers/src/transformers/models/tvp/processing_tvp.py#L24) | Processor class for TVP.; key declarations: TvpProcessor **Declarations:** `TvpProcessor` (L24). |
| [`tests/models/tvp/__init__.py`](../../../../OSS/transformers/tests/models/tvp/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/tvp/test_image_processing_tvp.py`#L33](../../../../OSS/transformers/tests/models/tvp/test_image_processing_tvp.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TvpImageProcessingTester` (L33), `TvpImageProcessingTest` (L69). |
| [`tests/models/tvp/test_modeling_tvp.py`#L45](../../../../OSS/transformers/tests/models/tvp/test_modeling_tvp.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `test.models.videomae.test_modeling_videomae.VideoMAEModelTester with VideoMAE->TVP`. **Declarations:** `TVPModelTester` (L45), `TVPModelTest` (L166), `prepare_img` (L234), `TvpModelIntegrationTests` (L242). |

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
