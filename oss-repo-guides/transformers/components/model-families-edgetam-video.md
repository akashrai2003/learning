# Edgetam Video model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/edgetam_video.md`#L27](../../../../OSS/transformers/docs/source/en/model_doc/edgetam_video.md#L27) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `EdgeTAMVideo` (L27), `Overview` (L29), `Usage example` (L42), `Video Segmentation and Tracking` (L44), `Basic Video Tracking` (L48), `Load video frames (example assumes you have a list of PIL Images)` (L57). |
| [`src/transformers/models/edgetam_video/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/edgetam_video/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/edgetam_video/configuration_edgetam_video.py`#L32](../../../../OSS/transformers/src/transformers/models/edgetam_video/configuration_edgetam_video.py#L32) | mask_input_channels (`int`, *optional*, defaults to 16):
    The number of channels to be fed to the `MaskDecoder` module.
num_point_embeddings (`int`, *optional*, defaults to 4):
    The number of point embeddings to be; key declarations: EdgeTamVideoPromptEncoderConfig, EdgeTamVideoMaskDecoderConfig, EdgeTamVideoConfig **Declarations:** `EdgeTamVideoPromptEncoderConfig` (L32), `EdgeTamVideoMaskDecoderConfig` (L57), `EdgeTamVideoConfig` (L96). |
| [`src/transformers/models/edgetam_video/convert_edgetam_video_to_hf.py`#L43](../../../../OSS/transformers/src/transformers/models/edgetam_video/convert_edgetam_video_to_hf.py#L43) | Convert SAM checkpoints from the original repository.

URL: https://github.com/facebookresearch/segment-anything-2.; key declarations: get_config, replace_keys, convert_edgetam_checkpoint **Declarations:** `get_config` (L43), `replace_keys` (L110), `convert_edgetam_checkpoint` (L235). |
| [`src/transformers/models/edgetam_video/modeling_edgetam_video.py`#L55](../../../../OSS/transformers/src/transformers/models/edgetam_video/modeling_edgetam_video.py#L55) | LayerNorm that supports two data formats: channels_last (default) or channels_first.
The ordering of the dimensions in the inputs. channels_last corresponds to inputs with shape (batch_size, height,
width, channels) whil; key declarations: EdgeTamVideoLayerNorm, EdgeTamVideoMemoryFuserCXBlock, EdgeTamVideoVisionEncoderOutput, EdgeTamVideoVisionRotaryEmbedding, eager_attention_forward, EdgeTamVideoAttention, rotate_pairwise, apply_rotary_pos_emb_2d_self_attn **Declarations:** `EdgeTamVideoLayerNorm` (L55), `EdgeTamVideoMemoryFuserCXBlock` (L82), `EdgeTamVideoVisionEncoderOutput` (L120), `EdgeTamVideoVisionRotaryEmbedding` (L136), `eager_attention_forward` (L198), `EdgeTamVideoAttention` (L220), `rotate_pairwise` (L291), `apply_rotary_pos_emb_2d_self_attn` (L309), `EdgeTamVideoRoPESelfAttention` (L338), `apply_rotary_pos_emb_2d_cross_attn` (L399), `EdgeTamVideoRoPECrossAttention` (L474), `EdgeTamVideoTwoWayAttentionBlock` (L550) … 12 more top-level declarations. |
| [`src/transformers/models/edgetam_video/modular_edgetam_video.py`#L64](../../../../OSS/transformers/src/transformers/models/edgetam_video/modular_edgetam_video.py#L64) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `EdgeTamVideoPromptEncoderConfig` (L64), `EdgeTamVideoMaskDecoderConfig` (L70), `EdgeTamVideoConfig` (L76), `EdgeTamVideoLayerNorm` (L297), `EdgeTamVideoMemoryFuserCXBlock` (L301), `EdgeTamVideoVisionEncoderOutput` (L305), `EdgeTamVideoVisionRotaryEmbedding` (L309), `EdgeTamVideoAttention` (L313), `apply_rotary_pos_emb_2d_self_attn` (L317), `apply_rotary_pos_emb_2d_cross_attn` (L346), `EdgeTamVideoRoPESelfAttention` (L421), `EdgeTamVideoRoPECrossAttention` (L482) … 12 more top-level declarations. |
| [`tests/models/edgetam_video/__init__.py`](../../../../OSS/transformers/tests/models/edgetam_video/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/edgetam_video/test_modeling_edgetam_video.py`#L42](../../../../OSS/transformers/tests/models/edgetam_video/test_modeling_edgetam_video.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_image` (L42), `prepare_groceries_image` (L48), `prepare_dog_img` (L54), `prepare_video` (L60), `EdgeTamVideoModelIntegrationTest` (L67). |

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
