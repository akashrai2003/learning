# Sam2 Video model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam2_video.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sam2_video.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SAM2 Video` (L18), `Overview` (L27), `Usage example` (L47), `Video Segmentation and Tracking` (L49), `Basic Video Tracking` (L53), `Load video frames (example assumes you have a list of PIL Images)` (L62). |
| [`src/transformers/models/sam2_video/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam2_video/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam2_video/configuration_sam2_video.py`#L32](../../../../OSS/transformers/src/transformers/models/sam2_video/configuration_sam2_video.py#L32) | mask_input_channels (`int`, *optional*, defaults to 16):
    The number of channels to be fed to the `MaskDecoder` module.
num_point_embeddings (`int`, *optional*, defaults to 4):
    The number of point embeddings to be; key declarations: Sam2VideoPromptEncoderConfig, Sam2VideoMaskDecoderConfig, Sam2VideoConfig **Declarations:** `Sam2VideoPromptEncoderConfig` (L32), `Sam2VideoMaskDecoderConfig` (L57), `Sam2VideoConfig` (L96). |
| [`src/transformers/models/sam2_video/convert_sam2_video_to_hf.py`#L43](../../../../OSS/transformers/src/transformers/models/sam2_video/convert_sam2_video_to_hf.py#L43) | Convert SAM checkpoints from the original repository.

URL: https://github.com/facebookresearch/segment-anything-2.; key declarations: get_config, replace_keys, convert_sam2_checkpoint **Declarations:** `get_config` (L43), `replace_keys` (L138), `convert_sam2_checkpoint` (L227). |
| [`src/transformers/models/sam2_video/modeling_sam2_video.py`#L52](../../../../OSS/transformers/src/transformers/models/sam2_video/modeling_sam2_video.py#L52) | Cache for vision features and model constants.; key declarations: Sam2VideoInferenceCache, Sam2VideoInferenceSession, Sam2VideoLayerNorm, Sam2VideoPositionEmbeddingSine, eager_attention_forward, Sam2VideoAttention, Sam2VideoTwoWayAttentionBlock, Sam2VideoFeedForward **Declarations:** `Sam2VideoInferenceCache` (L52), `Sam2VideoInferenceSession` (L104), `Sam2VideoLayerNorm` (L344), `Sam2VideoPositionEmbeddingSine` (L370), `eager_attention_forward` (L447), `Sam2VideoAttention` (L469), `Sam2VideoTwoWayAttentionBlock` (L540), `Sam2VideoFeedForward` (L617), `Sam2VideoImageSegmentationOutput` (L649), `Sam2VideoSegmentationOutput` (L690), `Sam2VideoPreTrainedModel` (L709), `Sam2VideoVisionRotaryEmbedding` (L739) … 12 more top-level declarations. |
| [`src/transformers/models/sam2_video/modular_sam2_video.py`#L63](../../../../OSS/transformers/src/transformers/models/sam2_video/modular_sam2_video.py#L63) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Sam2VideoPromptEncoderConfig` (L63), `Sam2VideoMaskDecoderConfig` (L67), `Sam2VideoConfig` (L73), `Sam2VideoInferenceCache` (L255), `Sam2VideoInferenceSession` (L307), `Sam2VideoProcessor` (L547), `Sam2VideoLayerNorm` (L844), `Sam2VideoPositionEmbeddingSine` (L848), `Sam2VideoTwoWayAttentionBlock` (L852), `Sam2VideoFeedForward` (L856), `Sam2VideoImageSegmentationOutput` (L860), `Sam2VideoSegmentationOutput` (L893) … 12 more top-level declarations. |
| [`src/transformers/models/sam2_video/processing_sam2_video.py`#L37](../../../../OSS/transformers/src/transformers/models/sam2_video/processing_sam2_video.py#L37) | Python implementation/support module; key declarations: Sam2VideoProcessor **Declarations:** `Sam2VideoProcessor` (L37). |
| [`src/transformers/models/sam2_video/video_processing_sam2_video.py`#L27](../../../../OSS/transformers/src/transformers/models/sam2_video/video_processing_sam2_video.py#L27) | Fast Image processor class for SAM2.; key declarations: Sam2VideoVideoProcessor **Declarations:** `Sam2VideoVideoProcessor` (L27). |
| [`tests/models/sam2_video/__init__.py`](../../../../OSS/transformers/tests/models/sam2_video/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam2_video/test_modeling_sam2_video.py`#L43](../../../../OSS/transformers/tests/models/sam2_video/test_modeling_sam2_video.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_image` (L43), `prepare_groceries_image` (L49), `prepare_dog_img` (L55), `prepare_video` (L61), `Sam2VideoModelIntegrationTest` (L68). |
| [`tests/models/sam2_video/test_processing_sam2_video.py`#L37](../../../../OSS/transformers/tests/models/sam2_video/test_processing_sam2_video.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Sam2VideoProcessorTest` (L37). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
