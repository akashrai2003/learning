# Convnext model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/convnext.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/convnext.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ConvNeXT` (L18), `Overview` (L21), `Resources` (L44), `ConvNextConfig` (L55), `ConvNextImageProcessor` (L59), `ConvNextImageProcessorPil` (L64). |
| [`src/transformers/models/convnext/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/convnext/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/convnext/configuration_convnext.py`#L25](../../../../OSS/transformers/src/transformers/models/convnext/configuration_convnext.py#L25) | ConvNeXT model configuration; key declarations: ConvNextConfig **Declarations:** `ConvNextConfig` (L25). |
| [`src/transformers/models/convnext/convert_convnext_to_pytorch.py`#L36](../../../../OSS/transformers/src/transformers/models/convnext/convert_convnext_to_pytorch.py#L36) | Convert ConvNext checkpoints from the original repository.

URL: https://github.com/facebookresearch/ConvNeXt; key declarations: get_convnext_config, rename_key, prepare_img, convert_convnext_checkpoint **Declarations:** `get_convnext_config` (L36), `rename_key` (L81), `prepare_img` (L114), `convert_convnext_checkpoint` (L122). |
| [`src/transformers/models/convnext/image_processing_convnext.py`#L33](../../../../OSS/transformers/src/transformers/models/convnext/image_processing_convnext.py#L33) | Image processor class for ConvNeXT.; key declarations: ConvNextImageProcessorKwargs, ConvNextImageProcessor **Declarations:** `ConvNextImageProcessorKwargs` (L33), `ConvNextImageProcessor` (L43). |
| [`src/transformers/models/convnext/image_processing_pil_convnext.py`#L33](../../../../OSS/transformers/src/transformers/models/convnext/image_processing_pil_convnext.py#L33) | Image processor class for ConvNeXT.; key declarations: ConvNextImageProcessorKwargs, ConvNextImageProcessorPil **Declarations:** `ConvNextImageProcessorKwargs` (L33), `ConvNextImageProcessorPil` (L43). |
| [`src/transformers/models/convnext/modeling_convnext.py`#L39](../../../../OSS/transformers/src/transformers/models/convnext/modeling_convnext.py#L39) | Generated/copy-linked implementation from `transformers.models.swin.modular_swin.SwinDropPath with SwinDropPath->ConvNextDropPath`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.swin.modular_swin.SwinDropPath with SwinDropPath->ConvNextDropPath`. **Declarations:** `ConvNextLayerNorm` (L39), `ConvNextEmbeddings` (L65), `ConvNextDropPath` (L90), `ConvNextLayer` (L114), `ConvNextStage` (L157), `ConvNextPreTrainedModel` (L194), `ConvNextEncoder` (L209), `ConvNextModel` (L250), `ConvNextForImageClassification` (L292), `ConvNextBackbone` (L335). |
| [`tests/models/convnext/__init__.py`](../../../../OSS/transformers/tests/models/convnext/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/convnext/test_image_processing_convnext.py`#L23](../../../../OSS/transformers/tests/models/convnext/test_image_processing_convnext.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ConvNextImageProcessingTester` (L23), `ConvNextImageProcessingTest` (L36). |
| [`tests/models/convnext/test_modeling_convnext.py`#L42](../../../../OSS/transformers/tests/models/convnext/test_modeling_convnext.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ConvNextModelTester` (L42), `ConvNextModelTest` (L147), `prepare_img` (L250), `ConvNextModelIntegrationTest` (L257), `ConvNextBackboneTest` (L284). |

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
