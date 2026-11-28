# Sapiens2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sapiens2.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/sapiens2.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Sapiens2` (L22), `Overview` (L31), `Usage examples` (L51), `outputs.pooler_output is the CLS token (whole-image embedding)` (L73), `Patch tokens shaped (batch, height, width, channels)` (L98), `outputs.normals shape: (batch_size, 3, height, width) — raw, unnormalized XYZ normals` (L126). |
| [`src/transformers/models/sapiens2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sapiens2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sapiens2/configuration_sapiens2.py`#L28](../../../../OSS/transformers/src/transformers/models/sapiens2/configuration_sapiens2.py#L28) | upsample_out_channels (`list[int]`, *optional*):
    Output channel counts for each upsample block.
    The first block takes `hidden_size` channels as input; subsequent blocks use the previous output.
upsample_kernel_si; key declarations: Sapiens2HeadConfig, Sapiens2Config **Declarations:** `Sapiens2HeadConfig` (L28), `Sapiens2Config` (L116). |
| [`src/transformers/models/sapiens2/image_processing_sapiens2.py`#L43](../../../../OSS/transformers/src/transformers/models/sapiens2/image_processing_sapiens2.py#L43) | do_reduce_labels (`bool`, *optional*, defaults to `self.do_reduce_labels`):
    Whether or not to reduce all label values of segmentation maps by 1. Usually used for datasets where 0
    is used for background, and backg; key declarations: Sapiens2ImageProcessorKwargs, box_xywh_to_xyxy, box_xywh_to_cxcywh, boxes_to_crop_params, crop_and_resize, gaussian_blur_preserve_max, get_keypoint_predictions, post_dark_unbiased_data_processing **Declarations:** `Sapiens2ImageProcessorKwargs` (L43), `box_xywh_to_xyxy` (L61), `box_xywh_to_cxcywh` (L67), `boxes_to_crop_params` (L73), `crop_and_resize` (L111), `gaussian_blur_preserve_max` (L174), `get_keypoint_predictions` (L204), `post_dark_unbiased_data_processing` (L229), `generate_udp_gaussian_heatmaps` (L301), `Sapiens2ImageProcessor` (L407). |
| [`src/transformers/models/sapiens2/modeling_sapiens2.py`#L56](../../../../OSS/transformers/src/transformers/models/sapiens2/modeling_sapiens2.py#L56) | cls_tokens (`tuple(torch.Tensor)`, *optional*):
    CLS token from each selected feature stage, each of shape `(batch_size, hidden_size)`.
    Only present when `config.return_class_token=True`.; key declarations: Sapiens2BackboneOutput, Sapiens2PoseEstimatorOutput, Sapiens2NormalEstimatorOutput, Sapiens2PointmapEstimatorOutput, Sapiens2ImageMattingOutput, Sapiens2Embeddings, get_patches_center_coordinates, augment_patches_center_coordinates **Declarations:** `Sapiens2BackboneOutput` (L56), `Sapiens2PoseEstimatorOutput` (L75), `Sapiens2NormalEstimatorOutput` (L99), `Sapiens2PointmapEstimatorOutput` (L126), `Sapiens2ImageMattingOutput` (L156), `Sapiens2Embeddings` (L178), `get_patches_center_coordinates` (L216), `augment_patches_center_coordinates` (L244), `Sapiens2RopePositionEmbedding` (L273), `Sapiens2RMSNorm` (L331), `rotate_half` (L351), `eager_attention_forward` (L358) … 12 more top-level declarations. |
| [`src/transformers/models/sapiens2/modular_sapiens2.py`#L78](../../../../OSS/transformers/src/transformers/models/sapiens2/modular_sapiens2.py#L78) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Sapiens2BackboneOutput` (L78), `Sapiens2PoseEstimatorOutput` (L88), `Sapiens2NormalEstimatorOutput` (L107), `Sapiens2PointmapEstimatorOutput` (L134), `Sapiens2ImageMattingOutput` (L164), `boxes_to_crop_params` (L181), `crop_and_resize` (L219), `gaussian_blur_preserve_max` (L282), `get_keypoint_predictions` (L312), `post_dark_unbiased_data_processing` (L337), `generate_udp_gaussian_heatmaps` (L409), `Sapiens2ImageProcessorKwargs` (L514) … 12 more top-level declarations. |
| [`tests/models/sapiens2/__init__.py`](../../../../OSS/transformers/tests/models/sapiens2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sapiens2/test_image_processing_sapiens2.py`#L46](../../../../OSS/transformers/tests/models/sapiens2/test_image_processing_sapiens2.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sapiens2ImageProcessingTester` (L46), `Sapiens2ImageProcessingTest` (L59). |
| [`tests/models/sapiens2/test_modeling_sapiens2.py`#L52](../../../../OSS/transformers/tests/models/sapiens2/test_modeling_sapiens2.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sapiens2ModelTester` (L52), `Sapiens2ModelTest` (L298), `prepare_img` (L396), `Sapiens2ModelIntegrationTest` (L407), `Sapiens2BackboneTest` (L894). |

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
