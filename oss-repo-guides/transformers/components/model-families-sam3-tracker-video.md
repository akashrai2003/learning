# Sam3 Tracker Video model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam3_tracker_video.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/sam3_tracker_video.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `SAM3 Tracker Video` (L20), `Overview` (L29), `Usage example` (L43), `Video Segmentation and Tracking` (L45), `Basic Video Tracking` (L47), `Load video frames (example assumes you have a list of PIL Images)` (L56). |
| [`src/transformers/models/sam3_tracker_video/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam3_tracker_video/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam3_tracker_video/configuration_sam3_tracker_video.py`#L34](../../../../OSS/transformers/src/transformers/models/sam3_tracker_video/configuration_sam3_tracker_video.py#L34) | mask_input_channels (`int`, *optional*, defaults to 16):
    The number of channels to be fed to the `MaskDecoder` module.
num_point_embeddings (`int`, *optional*, defaults to 4):
    The number of point embeddings to be; key declarations: Sam3TrackerVideoPromptEncoderConfig, Sam3TrackerVideoMaskDecoderConfig, Sam3TrackerVideoConfig **Declarations:** `Sam3TrackerVideoPromptEncoderConfig` (L34), `Sam3TrackerVideoMaskDecoderConfig` (L60), `Sam3TrackerVideoConfig` (L99). |
| [`src/transformers/models/sam3_tracker_video/modeling_sam3_tracker_video.py`#L56](../../../../OSS/transformers/src/transformers/models/sam3_tracker_video/modeling_sam3_tracker_video.py#L56) | Cache for vision features and model constants.; key declarations: Sam3TrackerVideoInferenceCache, Sam3TrackerVideoInferenceSession, Sam3TrackerVideoLayerNorm, Sam3TrackerVideoPositionEmbeddingSine, eager_attention_forward, Sam3TrackerVideoAttention, Sam3TrackerVideoTwoWayAttentionBlock, Sam3TrackerVideoFeedForward **Declarations:** `Sam3TrackerVideoInferenceCache` (L56), `Sam3TrackerVideoInferenceSession` (L108), `Sam3TrackerVideoLayerNorm` (L348), `Sam3TrackerVideoPositionEmbeddingSine` (L374), `eager_attention_forward` (L451), `Sam3TrackerVideoAttention` (L473), `Sam3TrackerVideoTwoWayAttentionBlock` (L544), `Sam3TrackerVideoFeedForward` (L621), `Sam3TrackerVideoImageSegmentationOutput` (L653), `Sam3TrackerVideoSegmentationOutput` (L694), `Sam3TrackerVideoPreTrainedModel` (L713), `Sam3TrackerVideoVisionRotaryEmbedding` (L743) … 12 more top-level declarations. |
| [`src/transformers/models/sam3_tracker_video/modular_sam3_tracker_video.py`#L60](../../../../OSS/transformers/src/transformers/models/sam3_tracker_video/modular_sam3_tracker_video.py#L60) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Sam3TrackerVideoPromptEncoderConfig` (L60), `Sam3TrackerVideoProcessor` (L76), `Sam3TrackerVideoMaskDecoderConfig` (L82), `Sam3TrackerVideoConfig` (L88), `Sam3TrackerVideoInferenceCache` (L299), `Sam3TrackerVideoInferenceSession` (L303), `Sam3TrackerVideoLayerNorm` (L307), `Sam3TrackerVideoPositionEmbeddingSine` (L311), `Sam3TrackerVideoAttention` (L315), `Sam3TrackerVideoTwoWayAttentionBlock` (L319), `Sam3TrackerVideoFeedForward` (L323), `Sam3TrackerVideoImageSegmentationOutput` (L327) … 12 more top-level declarations. |
| [`src/transformers/models/sam3_tracker_video/processing_sam3_tracker_video.py`#L39](../../../../OSS/transformers/src/transformers/models/sam3_tracker_video/processing_sam3_tracker_video.py#L39) | Python implementation/support module; key declarations: Sam3TrackerVideoProcessor **Declarations:** `Sam3TrackerVideoProcessor` (L39). |
| [`tests/models/sam3_tracker_video/__init__.py`](../../../../OSS/transformers/tests/models/sam3_tracker_video/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam3_tracker_video/test_modeling_sam3_tracker_video.py`#L42](../../../../OSS/transformers/tests/models/sam3_tracker_video/test_modeling_sam3_tracker_video.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_image` (L42), `prepare_groceries_image` (L48), `prepare_dog_img` (L54), `prepare_video` (L60), `Sam3TrackerVideoModelIntegrationTest` (L67). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
