# Efficientnet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/efficientnet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/efficientnet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `EfficientNet` (L18), `Overview` (L21), `EfficientNetConfig` (L34), `EfficientNetImageProcessor` (L38), `EfficientNetImageProcessorPil` (L43), `EfficientNetModel` (L48). |
| [`src/transformers/models/efficientnet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/efficientnet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/efficientnet/configuration_efficientnet.py`#L24](../../../../OSS/transformers/src/transformers/models/efficientnet/configuration_efficientnet.py#L24) | EfficientNet model configuration; key declarations: EfficientNetConfig **Declarations:** `EfficientNetConfig` (L24). |
| [`src/transformers/models/efficientnet/convert_efficientnet_to_pytorch.py`#L122](../../../../OSS/transformers/src/transformers/models/efficientnet/convert_efficientnet_to_pytorch.py#L122) | Convert EfficientNet checkpoints from the original repository.

URL: https://github.com/keras-team/keras/blob/v2.11.0/keras/applications/efficientnet.py; key declarations: get_efficientnet_config, prepare_img, convert_image_processor, rename_keys, replace_params, convert_efficientnet_checkpoint **Declarations:** `get_efficientnet_config` (L122), `prepare_img` (L143), `convert_image_processor` (L150), `rename_keys` (L162), `replace_params` (L230), `convert_efficientnet_checkpoint` (L251). |
| [`src/transformers/models/efficientnet/image_processing_efficientnet.py`#L35](../../../../OSS/transformers/src/transformers/models/efficientnet/image_processing_efficientnet.py#L35) | Image processor class for EfficientNet.; key declarations: EfficientNetImageProcessorKwargs, EfficientNetImageProcessor **Declarations:** `EfficientNetImageProcessorKwargs` (L35), `EfficientNetImageProcessor` (L48). |
| [`src/transformers/models/efficientnet/image_processing_pil_efficientnet.py`#L31](../../../../OSS/transformers/src/transformers/models/efficientnet/image_processing_pil_efficientnet.py#L31) | Image processor class for EfficientNet.; key declarations: EfficientNetImageProcessorKwargs, EfficientNetImageProcessorPil **Declarations:** `EfficientNetImageProcessorKwargs` (L31), `EfficientNetImageProcessorPil` (L44). |
| [`src/transformers/models/efficientnet/modeling_efficientnet.py`#L36](../../../../OSS/transformers/src/transformers/models/efficientnet/modeling_efficientnet.py#L36) | PyTorch EfficientNet model.; key declarations: round_filters, correct_pad, EfficientNetEmbeddings, EfficientNetDepthwiseConv2d, EfficientNetExpansionLayer, EfficientNetDepthwiseLayer, EfficientNetSqueezeExciteLayer, EfficientNetFinalBlockLayer **Declarations:** `round_filters` (L36), `correct_pad` (L51), `EfficientNetEmbeddings` (L71), `EfficientNetDepthwiseConv2d` (L96), `EfficientNetExpansionLayer` (L122), `EfficientNetDepthwiseLayer` (L148), `EfficientNetSqueezeExciteLayer` (L187), `EfficientNetFinalBlockLayer` (L226), `EfficientNetBlock` (L259), `EfficientNetEncoder` (L340), `EfficientNetPreTrainedModel` (L431), `EfficientNetModel` (L452) … 1 more top-level declarations. |
| [`tests/models/efficientnet/__init__.py`](../../../../OSS/transformers/tests/models/efficientnet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/efficientnet/test_image_processing_efficientnet.py`#L31](../../../../OSS/transformers/tests/models/efficientnet/test_image_processing_efficientnet.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EfficientNetImageProcessingTester` (L31), `EfficientNetImageProcessorTest` (L47). |
| [`tests/models/efficientnet/test_modeling_efficientnet.py`#L41](../../../../OSS/transformers/tests/models/efficientnet/test_modeling_efficientnet.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EfficientNetModelTester` (L41), `EfficientNetModelTest` (L114), `prepare_img` (L222), `EfficientNetModelIntegrationTest` (L229). |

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
