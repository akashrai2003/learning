# Tipsv2 Dpt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/tipsv2_dpt.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/tipsv2_dpt.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TIPSv2 DPT` (L18), `Overview` (L27), `Visualization` (L51), `Visualization` (L77), `Visualization` (L128), `Convert L2-normalized normals in [-1, 1] to RGB in [0, 255]` (L131). |
| [`src/transformers/models/tipsv2_dpt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/tipsv2_dpt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/tipsv2_dpt/configuration_tipsv2_dpt.py`#L30](../../../../OSS/transformers/src/transformers/models/tipsv2_dpt/configuration_tipsv2_dpt.py#L30) | neck_hidden_sizes (`list[int]`, *optional*, defaults to `[96, 192, 384, 768]`):
    The hidden sizes to project to for the feature maps of the backbone.
fusion_hidden_size (`int`, *optional*, defaults to 256):
    The nu; key declarations: Tipsv2DptConfig **Declarations:** `Tipsv2DptConfig` (L30). |
| [`src/transformers/models/tipsv2_dpt/image_processing_tipsv2_dpt.py`#L32](../../../../OSS/transformers/src/transformers/models/tipsv2_dpt/image_processing_tipsv2_dpt.py#L32) | Python implementation/support module; key declarations: Tipsv2DptImageProcessor **Declarations:** `Tipsv2DptImageProcessor` (L32). |
| [`src/transformers/models/tipsv2_dpt/modeling_tipsv2_dpt.py`#L38](../../../../OSS/transformers/src/transformers/models/tipsv2_dpt/modeling_tipsv2_dpt.py#L38) | normals (`torch.Tensor` of shape `(batch_size, 3, height, width)`):
    Raw normal map predictions (unnormalized).
segmentation_logits (`torch.Tensor` of shape `(batch_size, config.num_labels, height, width)`):
    Class; key declarations: Tipsv2DptDensePredictorOutput, Tipsv2DptNormalEstimatorOutput, Tipsv2DptReadoutProjectLayer, _get_backbone_hidden_size, Tipsv2DptReassembleLayer, Tipsv2DptReassembleStage, Tipsv2DptPreActResidualLayer, Tipsv2DptFeatureFusionLayer **Declarations:** `Tipsv2DptDensePredictorOutput` (L38), `Tipsv2DptNormalEstimatorOutput` (L64), `Tipsv2DptReadoutProjectLayer` (L85), `_get_backbone_hidden_size` (L97), `Tipsv2DptReassembleLayer` (L104), `Tipsv2DptReassembleStage` (L126), `Tipsv2DptPreActResidualLayer` (L190), `Tipsv2DptFeatureFusionLayer` (L222), `Tipsv2DptFeatureFusionStage` (L258), `Tipsv2DptNeck` (L285), `Tipsv2DptDecoder` (L333), `Tipsv2DptFeaturesToDepth` (L349) … 5 more top-level declarations. |
| [`src/transformers/models/tipsv2_dpt/modular_tipsv2_dpt.py`#L44](../../../../OSS/transformers/src/transformers/models/tipsv2_dpt/modular_tipsv2_dpt.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Tipsv2DptDensePredictorOutput` (L44), `Tipsv2DptNormalEstimatorOutput` (L64), `Tipsv2DptImageProcessor` (L69), `Tipsv2DptConfig` (L197), `Tipsv2DptReadoutProjectLayer` (L261), `Tipsv2DptReassembleLayer` (L265), `Tipsv2DptReassembleStage` (L269), `Tipsv2DptPreActResidualLayer` (L328), `Tipsv2DptFeatureFusionLayer` (L339), `Tipsv2DptFeatureFusionStage` (L345), `Tipsv2DptNeck` (L356), `Tipsv2DptDecoder` (L360) … 6 more top-level declarations. |
| [`tests/models/tipsv2_dpt/__init__.py`](../../../../OSS/transformers/tests/models/tipsv2_dpt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/tipsv2_dpt/test_image_processing_tipsv2_dpt.py`#L35](../../../../OSS/transformers/tests/models/tipsv2_dpt/test_image_processing_tipsv2_dpt.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Tipsv2DptImageProcessingTester` (L35), `Tipsv2DptImageProcessingTest` (L48). |
| [`tests/models/tipsv2_dpt/test_modeling_tipsv2_dpt.py`#L44](../../../../OSS/transformers/tests/models/tipsv2_dpt/test_modeling_tipsv2_dpt.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Tipsv2DptForDensePredictionTester` (L44), `Tipsv2DptForDensePredictionTest` (L184), `prepare_img` (L259), `Tipsv2DptForDensePredictionIntegrationTest` (L270). |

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
