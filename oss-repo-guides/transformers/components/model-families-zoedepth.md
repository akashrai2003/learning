# Zoedepth model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/zoedepth.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/zoedepth.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ZoeDepth` (L19), `interpolate to original size and visualize the prediction` (L76), `ZoeDepth dynamically pads the input image, so pass the original image size as argument` (L77), `to `post_process_depth_estimation` to remove the padding and resize to original dimensions.` (L78), `Notes` (L93), `Resources` (L108). |
| [`src/transformers/models/zoedepth/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/zoedepth/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/zoedepth/configuration_zoedepth.py`#L32](../../../../OSS/transformers/src/transformers/models/zoedepth/configuration_zoedepth.py#L32) | ZoeDepth model configuration; key declarations: ZoeDepthConfig **Declarations:** `ZoeDepthConfig` (L32). |
| [`src/transformers/models/zoedepth/convert_zoedepth_to_hf.py`#L36](../../../../OSS/transformers/src/transformers/models/zoedepth/convert_zoedepth_to_hf.py#L36) | Convert ZoeDepth checkpoints from the original repository. URL: https://github.com/isl-org/ZoeDepth.

Original logits where obtained by running the following code:
!git clone -b understanding_zoedepth https://github.com/; key declarations: get_zoedepth_config, rename_key, read_in_q_k_v_metric_head, convert_state_dict, remove_ignore_keys, read_in_q_k_v, prepare_img, convert_zoedepth_checkpoint **Declarations:** `get_zoedepth_config` (L36), `rename_key` (L74), `read_in_q_k_v_metric_head` (L231), `convert_state_dict` (L256), `remove_ignore_keys` (L267), `read_in_q_k_v` (L280), `prepare_img` (L298), `convert_zoedepth_checkpoint` (L305). |
| [`src/transformers/models/zoedepth/image_processing_pil_zoedepth.py`#L52](../../../../OSS/transformers/src/transformers/models/zoedepth/image_processing_pil_zoedepth.py#L52) | Image processor class for ZoeDepth.; key declarations: ZoeDepthImageProcessorKwargs, get_resize_output_image_size, ZoeDepthImageProcessorPil **Declarations:** `ZoeDepthImageProcessorKwargs` (L52), `get_resize_output_image_size` (L72), `ZoeDepthImageProcessorPil` (L113). |
| [`src/transformers/models/zoedepth/image_processing_zoedepth.py`#L46](../../../../OSS/transformers/src/transformers/models/zoedepth/image_processing_zoedepth.py#L46) | Image processor class for ZoeDepth.; key declarations: ZoeDepthImageProcessorKwargs, get_resize_output_image_size, ZoeDepthImageProcessor **Declarations:** `ZoeDepthImageProcessorKwargs` (L46), `get_resize_output_image_size` (L65), `ZoeDepthImageProcessor` (L105). |
| [`src/transformers/models/zoedepth/modeling_zoedepth.py`#L40](../../../../OSS/transformers/src/transformers/models/zoedepth/modeling_zoedepth.py#L40) | PyTorch ZoeDepth model.; key declarations: ZoeDepthDepthEstimatorOutput, ZoeDepthReassembleStage, ZoeDepthReassembleLayer, ZoeDepthFeatureFusionStage, ZoeDepthPreActResidualLayer, ZoeDepthFeatureFusionLayer, ZoeDepthNeck, ZoeDepthRelativeDepthEstimationHead **Declarations:** `ZoeDepthDepthEstimatorOutput` (L40), `ZoeDepthReassembleStage` (L55), `ZoeDepthReassembleLayer` (L129), `ZoeDepthFeatureFusionStage` (L153), `ZoeDepthPreActResidualLayer` (L178), `ZoeDepthFeatureFusionLayer` (L241), `ZoeDepthNeck` (L278), `ZoeDepthRelativeDepthEstimationHead` (L332), `log_binom` (L376), `LogBinomialSoftmax` (L383), `ZoeDepthConditionalLogBinomialSoftmax` (L427), `ZoeDepthSeedBinRegressor` (L494) … 12 more top-level declarations. |
| [`tests/models/zoedepth/__init__.py`](../../../../OSS/transformers/tests/models/zoedepth/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/zoedepth/test_image_processing_zoedepth.py`#L32](../../../../OSS/transformers/tests/models/zoedepth/test_image_processing_zoedepth.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ZoeDepthDepthOutputProxy` (L32), `ZoeDepthImageProcessingTester` (L36), `ZoeDepthImageProcessingTest` (L64). |
| [`tests/models/zoedepth/test_modeling_zoedepth.py`#L42](../../../../OSS/transformers/tests/models/zoedepth/test_modeling_zoedepth.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ZoeDepthModelTester` (L42), `ZoeDepthModelTest` (L129), `prepare_img` (L191), `ZoeDepthModelIntegrationTest` (L199). |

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
