# Depth Pro model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/depth_pro.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/depth_pro.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DepthPro` (L18), `Overview` (L21), `Usage Tips` (L38), `Architecture and Configuration` (L74), `Field-of-View (FOV) Prediction` (L96), `Using Scaled Dot Product Attention (SDPA)` (L131). |
| [`src/transformers/models/depth_pro/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/depth_pro/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/depth_pro/configuration_depth_pro.py`#L28](../../../../OSS/transformers/src/transformers/models/depth_pro/configuration_depth_pro.py#L28) | DepthPro model configuration; key declarations: DepthProConfig **Declarations:** `DepthProConfig` (L28). |
| [`src/transformers/models/depth_pro/convert_depth_pro_weights_to_hf.py`#L96](../../../../OSS/transformers/src/transformers/models/depth_pro/convert_depth_pro_weights_to_hf.py#L96) | new key which looks like this
xxxx.(q\\|k\\|v).xxx    (m, n)

is converted to
xxxx.q.xxxx         (m//3, n)
xxxx.k.xxxx         (m//3, n)
xxxx.v.xxxx         (m//3, n); key declarations: convert_old_keys_to_new_keys, get_qkv_state_dict, write_model, write_image_processor, main **Declarations:** `convert_old_keys_to_new_keys` (L96), `get_qkv_state_dict` (L110), `write_model` (L131), `write_image_processor` (L203), `main` (L209). |
| [`src/transformers/models/depth_pro/image_processing_depth_pro.py`#L45](../../../../OSS/transformers/src/transformers/models/depth_pro/image_processing_depth_pro.py#L45) | Image processor class for DepthPro.; key declarations: DepthProImageProcessor **Declarations:** `DepthProImageProcessor` (L45). |
| [`src/transformers/models/depth_pro/modeling_depth_pro.py`#L39](../../../../OSS/transformers/src/transformers/models/depth_pro/modeling_depth_pro.py#L39) | PyTorch DepthPro model.; key declarations: DepthProOutput, DepthProDepthEstimatorOutput, split_to_patches, reshape_features, merge_patches, reconstruct_feature_maps, DepthProPatchEncoder, DepthProImageEncoder **Declarations:** `DepthProOutput` (L39), `DepthProDepthEstimatorOutput` (L59), `split_to_patches` (L74), `reshape_features` (L91), `merge_patches` (L103), `reconstruct_feature_maps` (L181), `DepthProPatchEncoder` (L220), `DepthProImageEncoder` (L336), `DepthProEncoder` (L391), `DepthProFeatureUpsampleBlock` (L441), `DepthProFeatureUpsample` (L487), `DepthProFeatureProjection` (L542) … 11 more top-level declarations. |
| [`tests/models/depth_pro/__init__.py`](../../../../OSS/transformers/tests/models/depth_pro/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/depth_pro/test_image_processing_depth_pro.py`#L23](../../../../OSS/transformers/tests/models/depth_pro/test_image_processing_depth_pro.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DepthProImageProcessingTester` (L23), `DepthProImageProcessingTest` (L33). |
| [`tests/models/depth_pro/test_modeling_depth_pro.py`#L43](../../../../OSS/transformers/tests/models/depth_pro/test_modeling_depth_pro.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DepthProModelTester` (L43), `DepthProModelTest` (L197), `prepare_img` (L302), `DepthProModelIntegrationTest` (L310). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
