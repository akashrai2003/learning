# Vitmatte model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vitmatte.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/vitmatte.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ViTMatte` (L14), `Overview` (L17), `Resources` (L34), `VitMatteConfig` (L45), `VitMatteImageProcessor` (L49), `VitMatteImageProcessorPil` (L54). |
| [`src/transformers/models/vitmatte/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vitmatte/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vitmatte/configuration_vitmatte.py`#L25](../../../../OSS/transformers/src/transformers/models/vitmatte/configuration_vitmatte.py#L25) | VitMatte model configuration; key declarations: VitMatteConfig **Declarations:** `VitMatteConfig` (L25). |
| [`src/transformers/models/vitmatte/convert_vitmatte_to_hf.py`#L30](../../../../OSS/transformers/src/transformers/models/vitmatte/convert_vitmatte_to_hf.py#L30) | Convert VitMatte checkpoints from the original repository.

URL: https://github.com/hustvl/ViTMatte; key declarations: get_config, create_rename_keys, rename_key, convert_vitmatte_checkpoint **Declarations:** `get_config` (L30), `create_rename_keys` (L54), `rename_key` (L67), `convert_vitmatte_checkpoint` (L72). |
| [`src/transformers/models/vitmatte/image_processing_pil_vitmatte.py`#L34](../../../../OSS/transformers/src/transformers/models/vitmatte/image_processing_pil_vitmatte.py#L34) | Image processor class for ViTMatte.; key declarations: VitMatteImageProcessorKwargs, VitMatteImageProcessorPil **Declarations:** `VitMatteImageProcessorKwargs` (L34), `VitMatteImageProcessorPil` (L44). |
| [`src/transformers/models/vitmatte/image_processing_vitmatte.py`#L35](../../../../OSS/transformers/src/transformers/models/vitmatte/image_processing_vitmatte.py#L35) | Image processor class for ViTMatte.; key declarations: VitMatteImageProcessorKwargs, VitMatteImageProcessor **Declarations:** `VitMatteImageProcessorKwargs` (L35), `VitMatteImageProcessor` (L45). |
| [`src/transformers/models/vitmatte/modeling_vitmatte.py`#L34](../../../../OSS/transformers/src/transformers/models/vitmatte/modeling_vitmatte.py#L34) | PyTorch ViTMatte model.; key declarations: ImageMattingOutput, VitMattePreTrainedModel, VitMatteBasicConv3x3, VitMatteConvStream, VitMatteFusionBlock, VitMatteHead, VitMatteDetailCaptureModule, VitMatteForImageMatting **Declarations:** `ImageMattingOutput` (L34), `VitMattePreTrainedModel` (L53), `VitMatteBasicConv3x3` (L72), `VitMatteConvStream` (L98), `VitMatteFusionBlock` (L133), `VitMatteHead` (L150), `VitMatteDetailCaptureModule` (L174), `VitMatteForImageMatting` (L220). |
| [`tests/models/vitmatte/__init__.py`](../../../../OSS/transformers/tests/models/vitmatte/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vitmatte/test_image_processing_vitmatte.py`#L44](../../../../OSS/transformers/tests/models/vitmatte/test_image_processing_vitmatte.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VitMatteImageProcessingTester` (L44), `VitMatteImageProcessingTest` (L62). |
| [`tests/models/vitmatte/test_modeling_vitmatte.py`#L47](../../../../OSS/transformers/tests/models/vitmatte/test_modeling_vitmatte.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VitMatteModelTester` (L47), `VitMatteModelTest` (L126), `VitMatteModelIntegrationTest` (L263). |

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
