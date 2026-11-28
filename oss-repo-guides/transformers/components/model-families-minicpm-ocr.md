# Minicpm Ocr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/minicpm_ocr.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/minicpm_ocr.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MiniCPM-OCR` (L25), `Usage example` (L33), `` (L57), `` (L58), `Document No : TD01167104` (L59), `Date : 25/12/2018 8:13:39 PM` (L60). |
| [`src/transformers/models/minicpm_ocr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/minicpm_ocr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/minicpm_ocr/configuration_minicpm_ocr.py`#L31](../../../../OSS/transformers/src/transformers/models/minicpm_ocr/configuration_minicpm_ocr.py#L31) | insert_layer_id (`int`, *optional*, defaults to 6):
    Vision encoder layer index after which the window-attention merger is applied.
window_kernel_size (`tuple[int, int]`, *optional*, defaults to `(2, 2)`):
    Window ; key declarations: MiniCPMOcrVisionConfig, MiniCPMOcrConfig **Declarations:** `MiniCPMOcrVisionConfig` (L31), `MiniCPMOcrConfig` (L66). |
| [`src/transformers/models/minicpm_ocr/image_processing_minicpm_ocr.py`#L40](../../../../OSS/transformers/src/transformers/models/minicpm_ocr/image_processing_minicpm_ocr.py#L40) | max_slice_nums (`int`, *optional*, defaults to 9):
    Maximum number of slices when splitting a high-resolution image.
scale_resolution (`int`, *optional*, defaults to 448):
    Target resolution for individual slices.
; key declarations: MiniCPMOcrImageProcessorKwargs, ensure_divide, adaptive_upsize_resolution, MiniCPMOcrImageProcessor **Declarations:** `MiniCPMOcrImageProcessorKwargs` (L40), `ensure_divide` (L74), `adaptive_upsize_resolution` (L85), `MiniCPMOcrImageProcessor` (L139). |
| [`src/transformers/models/minicpm_ocr/modeling_minicpm_ocr.py`#L51](../../../../OSS/transformers/src/transformers/models/minicpm_ocr/modeling_minicpm_ocr.py#L51) | This is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of variable
resolution.

The modifications are adapted from [Patch n' Pack: NaViT, a Vision Transformer for any Aspect Ratio ; key declarations: MiniCPMOcrVisionEmbeddings, MiniCPMOcrVisionMLP, repeat_kv, eager_attention_forward, MiniCPMOcrVisionAttention, MiniCPMOcrVisionEncoderLayer, MiniCPMOcrVisionEncoder, MiniCPMOcrViTWindowAttentionMerger **Declarations:** `MiniCPMOcrVisionEmbeddings` (L51), `MiniCPMOcrVisionMLP` (L97), `repeat_kv` (L112), `eager_attention_forward` (L124), `MiniCPMOcrVisionAttention` (L149), `MiniCPMOcrVisionEncoderLayer` (L238), `MiniCPMOcrVisionEncoder` (L272), `MiniCPMOcrViTWindowAttentionMerger` (L300), `MiniCPMOcrVisionPreTrainedModel` (L397), `MiniCPMOcrVisionModel` (L411), `MiniCPMOcrDownsampleMLP` (L495), `MiniCPMOcrMerger` (L514) … 3 more top-level declarations. |
| [`src/transformers/models/minicpm_ocr/modular_minicpm_ocr.py`#L45](../../../../OSS/transformers/src/transformers/models/minicpm_ocr/modular_minicpm_ocr.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `adaptive_upsize_resolution` (L45), `MiniCPMOcrVisionConfig` (L100), `MiniCPMOcrConfig` (L106), `MiniCPMOcrImageProcessorKwargs` (L125), `MiniCPMOcrImageProcessor` (L152), `MiniCPMOcrVideoProcessorKwargs` (L313), `MiniCPMOcrVideoProcessor` (L337), `MiniCPMOcrProcessor` (L341), `MiniCPMOcrModel` (L345), `MiniCPMOcrForConditionalGeneration` (L349). |
| [`src/transformers/models/minicpm_ocr/processing_minicpm_ocr.py`#L35](../../../../OSS/transformers/src/transformers/models/minicpm_ocr/processing_minicpm_ocr.py#L35) | use_image_id (`bool`, *optional*):
    Whether to prepend an image-id tag (``<image_id>N</image_id>``) before
    each image placeholder. If unset, defaults to the image processor's `use_image_id`.; key declarations: MiniCPMOcrProcessorKwargs, MiniCPMOcrProcessor **Declarations:** `MiniCPMOcrProcessorKwargs` (L35), `MiniCPMOcrProcessor` (L46). |
| [`src/transformers/models/minicpm_ocr/video_processing_minicpm_ocr.py`#L39](../../../../OSS/transformers/src/transformers/models/minicpm_ocr/video_processing_minicpm_ocr.py#L39) | max_num_frames (`int`, *optional*, defaults to 128):
    Maximum number of main frames to sample per video.
stack_frames (`int`, *optional*, defaults to 1):
    Sub-frames per second to stack.  ``1`` disables stacking.
m; key declarations: MiniCPMOcrVideoProcessorKwargs, ensure_divide, MiniCPMOcrVideoProcessor **Declarations:** `MiniCPMOcrVideoProcessorKwargs` (L39), `ensure_divide` (L72), `MiniCPMOcrVideoProcessor` (L77). |
| [`tests/models/minicpm_ocr/__init__.py`](../../../../OSS/transformers/tests/models/minicpm_ocr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/minicpm_ocr/test_image_processing_minicpm_ocr.py`#L35](../../../../OSS/transformers/tests/models/minicpm_ocr/test_image_processing_minicpm_ocr.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMOcrImageProcessingTester` (L35), `MiniCPMOcrImageProcessingTest` (L75). |
| [`tests/models/minicpm_ocr/test_modeling_minicpm_ocr.py`#L45](../../../../OSS/transformers/tests/models/minicpm_ocr/test_modeling_minicpm_ocr.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMOcrVisionText2TextModelTester` (L45), `MiniCPMOcrModelTest` (L149), `MiniCPMOcrIntegrationTest` (L288). |
| [`tests/models/minicpm_ocr/test_processing_minicpm_ocr.py`#L36](../../../../OSS/transformers/tests/models/minicpm_ocr/test_processing_minicpm_ocr.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMOcrProcessorTest` (L36). |
| [`tests/models/minicpm_ocr/test_video_processing_minicpm_ocr.py`#L38](../../../../OSS/transformers/tests/models/minicpm_ocr/test_video_processing_minicpm_ocr.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMOcrVideoProcessingTester` (L38), `MiniCPMOcrVideoProcessingTest` (L133). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
