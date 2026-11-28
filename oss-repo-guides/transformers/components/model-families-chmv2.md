# Chmv2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/chmv2.md`#L17](../../../../OSS/transformers/docs/source/en/model_doc/chmv2.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `CHMv2` (L17), `Overview` (L24), `Usage examples` (L34), `CHMv2Config` (L59), `CHMv2ImageProcessor` (L63), `CHMv2ForDepthEstimation` (L69). |
| [`src/transformers/models/chmv2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/chmv2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/chmv2/configuration_chmv2.py`#L32](../../../../OSS/transformers/src/transformers/models/chmv2/configuration_chmv2.py#L32) | backbone_config (`Union[dict, "PreTrainedConfig"]`, *optional*):
    The configuration of the backbone model. Only DINOv3ViTConfig is currently supported.
patch_size (`int`, *optional*, defaults to 16):
    The patch siz; key declarations: CHMv2Config **Declarations:** `CHMv2Config` (L32). |
| [`src/transformers/models/chmv2/convert_chmv2_to_hf.py`#L82](../../../../OSS/transformers/src/transformers/models/chmv2/convert_chmv2_to_hf.py#L82) | Convert CHMv2 checkpoints from the original repository.

Usage:
    python -m transformers.models.chmv2.convert_chmv2_to_hf         --head_checkpoint_path /path/to/checkpoint.pth         --pytorch_dump_folder_path /path/; key declarations: convert_head_keys_to_new_keys, load_original_state_dict, get_chmv2_config, convert_backbone_keys, convert_head_keys, convert_chmv2_checkpoint, main **Declarations:** `convert_head_keys_to_new_keys` (L82), `load_original_state_dict` (L93), `get_chmv2_config` (L103), `convert_backbone_keys` (L138), `convert_head_keys` (L162), `convert_chmv2_checkpoint` (L176), `main` (L258). |
| [`src/transformers/models/chmv2/image_processing_chmv2.py`#L39](../../../../OSS/transformers/src/transformers/models/chmv2/image_processing_chmv2.py#L39) | ensure_multiple_of (`int`, *optional*, defaults to 1):
    If `do_resize` is `True`, the image is resized to a size that is a multiple of this value. Can be overridden
    by `ensure_multiple_of` in `preprocess`.
keep_as; key declarations: CHMv2ImageProcessorKwargs, get_resize_output_image_size, CHMv2ImageProcessor **Declarations:** `CHMv2ImageProcessorKwargs` (L39), `get_resize_output_image_size` (L59), `CHMv2ImageProcessor` (L99). |
| [`src/transformers/models/chmv2/modeling_chmv2.py`#L34](../../../../OSS/transformers/src/transformers/models/chmv2/modeling_chmv2.py#L34) | Reassemble stage that processes hidden states from the backbone into image-like feature
representations at various resolutions.; key declarations: _get_backbone_hidden_size, CHMv2ReassembleLayer, CHMv2ReassembleStage, CHMv2PreActResidualLayer, CHMv2FeatureFusionLayer, CHMv2UpsampleConvHead, CHMv2Head, CHMv2FeaturesToDepth **Declarations:** `_get_backbone_hidden_size` (L34), `CHMv2ReassembleLayer` (L41), `CHMv2ReassembleStage` (L63), `CHMv2PreActResidualLayer` (L119), `CHMv2FeatureFusionLayer` (L161), `CHMv2UpsampleConvHead` (L198), `CHMv2Head` (L223), `CHMv2FeaturesToDepth` (L268), `CHMv2PreTrainedModel` (L359), `CHMv2ForDepthEstimation` (L384). |
| [`src/transformers/models/chmv2/modular_chmv2.py`#L39](../../../../OSS/transformers/src/transformers/models/chmv2/modular_chmv2.py#L39) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `CHMv2Config` (L39), `CHMv2ImageProcessorKwargs` (L119), `CHMv2ImageProcessor` (L123), `CHMv2ReassembleLayer` (L173), `CHMv2ReassembleStage` (L177), `CHMv2PreActResidualLayer` (L233), `CHMv2FeatureFusionLayer` (L237), `CHMv2UpsampleConvHead` (L274), `CHMv2Head` (L299), `CHMv2FeaturesToDepth` (L344), `CHMv2PreTrainedModel` (L435), `CHMv2ForDepthEstimation` (L460). |
| [`tests/models/chmv2/__init__.py`](../../../../OSS/transformers/tests/models/chmv2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/chmv2/test_image_processing_chmv2.py`#L26](../../../../OSS/transformers/tests/models/chmv2/test_image_processing_chmv2.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CHMv2ImageProcessingTester` (L26), `CHMv2ImageProcessingTest` (L42). |
| [`tests/models/chmv2/test_modeling_chmv2.py`#L42](../../../../OSS/transformers/tests/models/chmv2/test_modeling_chmv2.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CHMv2ModelTester` (L42), `CHMv2ModelTest` (L133), `CHMv2IntegrationTest` (L176). |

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
