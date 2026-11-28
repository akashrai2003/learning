# Minicpmv4 6 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/minicpmv4_6.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/minicpmv4_6.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MiniCPM-V` (L25), `Usage example` (L32), `Inference with Pipeline` (L34), `Inference on a single image` (L57), `Downsampling mode` (L89), `Thinking mode` (L108). |
| [`src/transformers/models/minicpmv4_6/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/minicpmv4_6/configuration_minicpmv4_6.py`#L31](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/configuration_minicpmv4_6.py#L31) | insert_layer_id (`int`, *optional*, defaults to 6):
    Vision encoder layer index after which the window-attention merger is applied.
window_kernel_size (`tuple[int, int]`, *optional*, defaults to `(2, 2)`):
    Window ; key declarations: MiniCPMV4_6VisionConfig, MiniCPMV4_6Config **Declarations:** `MiniCPMV4_6VisionConfig` (L31), `MiniCPMV4_6Config` (L66). |
| [`src/transformers/models/minicpmv4_6/image_processing_minicpmv4_6.py`#L36](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/image_processing_minicpmv4_6.py#L36) | max_slice_nums (`int`, *optional*, defaults to 9):
    Maximum number of slices when splitting a high-resolution image.
scale_resolution (`int`, *optional*, defaults to 448):
    Target resolution for individual slices.
; key declarations: ensure_divide, MiniCPMV4_6ImageProcessorKwargs, MiniCPMV4_6ImageProcessor **Declarations:** `ensure_divide` (L36), `MiniCPMV4_6ImageProcessorKwargs` (L40), `MiniCPMV4_6ImageProcessor` (L68). |
| [`src/transformers/models/minicpmv4_6/image_processing_pil_minicpmv4_6.py`#L37](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/image_processing_pil_minicpmv4_6.py#L37) | PIL Image processor class for MiniCPM-V 4.6.; key declarations: ensure_divide, MiniCPMV4_6ImageProcessorPilKwargs, MiniCPMV4_6ImageProcessorPil **Declarations:** `ensure_divide` (L37), `MiniCPMV4_6ImageProcessorPilKwargs` (L41), `MiniCPMV4_6ImageProcessorPil` (L69). |
| [`src/transformers/models/minicpmv4_6/modeling_minicpmv4_6.py`#L51](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/modeling_minicpmv4_6.py#L51) | This is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of variable
resolution.

The modifications are adapted from [Patch n' Pack: NaViT, a Vision Transformer for any Aspect Ratio ; key declarations: MiniCPMV4_6VisionEmbeddings, MiniCPMV4_6VisionMLP, repeat_kv, eager_attention_forward, MiniCPMV4_6VisionAttention, MiniCPMV4_6VisionEncoderLayer, MiniCPMV4_6VisionEncoder, MiniCPMV4_6ViTWindowAttentionMerger **Declarations:** `MiniCPMV4_6VisionEmbeddings` (L51), `MiniCPMV4_6VisionMLP` (L97), `repeat_kv` (L112), `eager_attention_forward` (L124), `MiniCPMV4_6VisionAttention` (L149), `MiniCPMV4_6VisionEncoderLayer` (L238), `MiniCPMV4_6VisionEncoder` (L272), `MiniCPMV4_6ViTWindowAttentionMerger` (L300), `MiniCPMV4_6VisionPreTrainedModel` (L397), `MiniCPMV4_6VisionModel` (L411), `MiniCPMV4_6DownsampleMLP` (L495), `MiniCPMV4_6Merger` (L514) … 3 more top-level declarations. |
| [`src/transformers/models/minicpmv4_6/modular_minicpmv4_6.py`#L54](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/modular_minicpmv4_6.py#L54) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MiniCPMV4_6VisionConfig` (L54), `MiniCPMV4_6Config` (L78), `MiniCPMV4_6VisionEmbeddings` (L122), `MiniCPMV4_6VisionMLP` (L139), `MiniCPMV4_6VisionAttention` (L143), `MiniCPMV4_6VisionEncoderLayer` (L230), `MiniCPMV4_6VisionEncoder` (L237), `MiniCPMV4_6ViTWindowAttentionMerger` (L245), `MiniCPMV4_6VisionPreTrainedModel` (L342), `MiniCPMV4_6VisionModel` (L356), `MiniCPMV4_6DownsampleMLP` (L440), `MiniCPMV4_6Merger` (L459) … 3 more top-level declarations. |
| [`src/transformers/models/minicpmv4_6/processing_minicpmv4_6.py`#L27](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/processing_minicpmv4_6.py#L27) | use_image_id (`bool`, *optional*):
    Whether to prepend an image-id tag (``<image_id>N</image_id>``) before
    each image placeholder. If unset, defaults to the image processor's `use_image_id`.; key declarations: MiniCPMV4_6ProcessorKwargs, MiniCPMV4_6Processor **Declarations:** `MiniCPMV4_6ProcessorKwargs` (L27), `MiniCPMV4_6Processor` (L38). |
| [`src/transformers/models/minicpmv4_6/video_processing_minicpmv4_6.py`#L46](../../../../OSS/transformers/src/transformers/models/minicpmv4_6/video_processing_minicpmv4_6.py#L46) | Video processor for MiniCPM-V 4.6.

MiniCPM-V treats video as a sequence of images: frames are extracted and
optionally sub-second frames are stacked into composite images.; key declarations: ensure_divide, MiniCPMV4_6VideoProcessorKwargs, MiniCPMV4_6VideoProcessor **Declarations:** `ensure_divide` (L46), `MiniCPMV4_6VideoProcessorKwargs` (L50), `MiniCPMV4_6VideoProcessor` (L84). |
| [`tests/models/minicpmv4_6/__init__.py`](../../../../OSS/transformers/tests/models/minicpmv4_6/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/minicpmv4_6/test_image_processing_minicpmv4_6.py`#L34](../../../../OSS/transformers/tests/models/minicpmv4_6/test_image_processing_minicpmv4_6.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMV4_6ImageProcessingTester` (L34), `MiniCPMV4_6ImageProcessingTest` (L71). |
| [`tests/models/minicpmv4_6/test_modeling_minicpmv4_6.py`#L43](../../../../OSS/transformers/tests/models/minicpmv4_6/test_modeling_minicpmv4_6.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMV4_6VisionText2TextModelTester` (L43), `MiniCPMV4_6ModelTest` (L103), `MiniCPMV4_6IntegrationTest` (L224). |
| [`tests/models/minicpmv4_6/test_processing_minicpmv4_6.py`#L36](../../../../OSS/transformers/tests/models/minicpmv4_6/test_processing_minicpmv4_6.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMV4_6ProcessorTest` (L36). |
| [`tests/models/minicpmv4_6/test_video_processing_minicpmv4_6.py`#L38](../../../../OSS/transformers/tests/models/minicpmv4_6/test_video_processing_minicpmv4_6.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMV4_6VideoProcessingTester` (L38), `MiniCPMV4_6VideoProcessingTest` (L128). |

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

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
