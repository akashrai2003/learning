# Videomt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/videomt.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/videomt.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `VidEoMT` (L22), `Overview` (L25), `Architecture Info` (L42), `Usage Examples` (L53), `Video Instance Segmentation` (L57), `Sample 8 frames to keep the example lightweight.` (L73). |
| [`src/transformers/models/videomt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/videomt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/videomt/configuration_videomt.py`#L29](../../../../OSS/transformers/src/transformers/models/videomt/configuration_videomt.py#L29) | layerscale_value (`float`, *optional*, defaults to 1.0):
    Initial value for the LayerScale parameter.
num_upscale_blocks (`int`, *optional*, defaults to 2):
    Number of upsampling blocks used in the decoder or segme; key declarations: VideomtConfig **Declarations:** `VideomtConfig` (L29). |
| [`src/transformers/models/videomt/convert_videomt_to_hf.py`#L130](../../../../OSS/transformers/src/transformers/models/videomt/convert_videomt_to_hf.py#L130) | Convert official VidEoMT checkpoints from https://huggingface.co/tue-mps/VidEoMT to HF format.

URL of the original Github implementation: https://github.com/tue-mps/VidEoMT. We have cloned it locally at /Users/nielsrogg; key declarations: infer_num_attention_heads, infer_videomt_config, infer_backbone_model_name, _build_reference_load_dict, _ReferenceLayerScaleAdapter, _prepare_reference_model_for_verify, load_reference_videomt_class, _rename_key **Declarations:** `infer_num_attention_heads` (L130), `infer_videomt_config` (L142), `infer_backbone_model_name` (L170), `_build_reference_load_dict` (L182), `_ReferenceLayerScaleAdapter` (L230), `_prepare_reference_model_for_verify` (L239), `load_reference_videomt_class` (L275), `_rename_key` (L336), `_split_qkv` (L344), `convert_state_dict` (L349), `convert_checkpoint` (L370), `verify_conversion_against_github_reference` (L467) … 3 more top-level declarations. |
| [`src/transformers/models/videomt/modeling_videomt.py`#L50](../../../../OSS/transformers/src/transformers/models/videomt/modeling_videomt.py#L50) | This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial
`hidden_states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a
Transformer.; key declarations: VideomtPatchEmbeddings, VideomtEmbeddings, VideomtMLP, VideomtGatedMLP, eager_attention_forward, VideomtAttention, VideomtSwiGLUFFN, VideomtDropPath **Declarations:** `VideomtPatchEmbeddings` (L50), `VideomtEmbeddings` (L83), `VideomtMLP` (L128), `VideomtGatedMLP` (L145), `eager_attention_forward` (L161), `VideomtAttention` (L184), `VideomtSwiGLUFFN` (L243), `VideomtDropPath` (L259), `VideomtLayer` (L283), `VideomtLayerScale` (L318), `VideomtForUniversalSegmentationOutput` (L338), `sample_point` (L367) … 12 more top-level declarations. |
| [`src/transformers/models/videomt/modular_videomt.py`#L43](../../../../OSS/transformers/src/transformers/models/videomt/modular_videomt.py#L43) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VideomtConfig` (L43), `VideomtPatchEmbeddings` (L47), `VideomtEmbeddings` (L61), `VideomtMLP` (L93), `VideomtGatedMLP` (L97), `VideomtLayer` (L101), `VideomtLayerScale` (L105), `VideomtForUniversalSegmentationOutput` (L120), `VideomtPreTrainedModel` (L148), `VideomtLayerNorm2d` (L158), `VideomtScaleLayer` (L162), `VideomtScaleBlock` (L166) … 1 more top-level declarations. |
| [`src/transformers/models/videomt/video_processing_videomt.py`#L27](../../../../OSS/transformers/src/transformers/models/videomt/video_processing_videomt.py#L27) | Video processor class for Videomt.; key declarations: check_segment_validity, compute_segments, VideomtVideoProcessor **Declarations:** `check_segment_validity` (L27), `compute_segments` (L72), `VideomtVideoProcessor` (L147). |
| [`tests/models/videomt/__init__.py`](../../../../OSS/transformers/tests/models/videomt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/videomt/test_modeling_videomt.py`#L46](../../../../OSS/transformers/tests/models/videomt/test_modeling_videomt.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideomtForUniversalSegmentationTester` (L46), `VideomtForUniversalSegmentationTest` (L107), `VideomtForUniversalSegmentationIntegrationTest` (L161). |
| [`tests/models/videomt/test_video_processing_videomt.py`#L35](../../../../OSS/transformers/tests/models/videomt/test_video_processing_videomt.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideomtVideoProcessingTester` (L35), `VideomtVideoProcessingTest` (L116). |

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
