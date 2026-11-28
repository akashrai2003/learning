# Hy V4 Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/hy_v4_vl.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/hy_v4_vl.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `HYV4VL` (L14), `Overview` (L16), `Usage` (L22), `Image inputs` (L39), `Video inputs` (L87), `Usage Tips` (L143). |
| [`src/transformers/models/hy_v4_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/hy_v4_vl/configuration_hy_v4_vl.py`#L29](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/configuration_hy_v4_vl.py#L29) | interpolate_mode (`str`, *optional*, defaults to `"bilinear"`):
    Interpolation mode for the learned patch positional embeddings.
out_hidden_size (`int`, *optional*, defaults to 6144):
    Width of the visual features ; key declarations: HYV4VLVisionConfig, HYV4VLTextConfig, HYV4VLConfig **Declarations:** `HYV4VLVisionConfig` (L29), `HYV4VLTextConfig` (L67), `HYV4VLConfig` (L213). |
| [`src/transformers/models/hy_v4_vl/image_processing_hy_v4_vl.py`#L37](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/image_processing_hy_v4_vl.py#L37) | min_pixels (`int`, *optional*, defaults to `512 * 512`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `2048 * 2048`):
    The max pixels of the image to resize the image; key declarations: HYV4VLImageProcessorKwargs, smart_resize, HYV4VLImageProcessor **Declarations:** `HYV4VLImageProcessorKwargs` (L37), `smart_resize` (L58), `HYV4VLImageProcessor` (L88). |
| [`src/transformers/models/hy_v4_vl/image_processing_pil_hy_v4_vl.py`#L34](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/image_processing_pil_hy_v4_vl.py#L34) | min_pixels (`int`, *optional*, defaults to `512 * 512`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `2048 * 2048`):
    The max pixels of the image to resize the image; key declarations: HYV4VLImageProcessorKwargs, smart_resize, HYV4VLImageProcessorPil **Declarations:** `HYV4VLImageProcessorKwargs` (L34), `smart_resize` (L55), `HYV4VLImageProcessorPil` (L85). |
| [`src/transformers/models/hy_v4_vl/modeling_hy_v4_vl.py`#L64](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/modeling_hy_v4_vl.py#L64) | Rotates half the hidden dims of the input.; key declarations: rotate_half, apply_rotary_pos_emb, HYV4VLIndexer, repeat_kv, eager_attention_forward, HYV4VLAttention, HYV4VLUnweightedRMSNorm, HYV4VLMLP **Declarations:** `rotate_half` (L64), `apply_rotary_pos_emb` (L71), `HYV4VLIndexer` (L105), `repeat_kv` (L211), `eager_attention_forward` (L223), `HYV4VLAttention` (L257), `HYV4VLUnweightedRMSNorm` (L423), `HYV4VLMLP` (L433), `HYV4VLTopkRouter` (L449), `HYV4VLExperts` (L491), `HYV4VLMoE` (L528), `HYV4VLHyperConnection` (L552) … 12 more top-level declarations. |
| [`src/transformers/models/hy_v4_vl/modular_hy_v4_vl.py`#L66](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/modular_hy_v4_vl.py#L66) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HYV4VLVisionConfig` (L66), `HYV4VLTextConfig` (L93), `HYV4VLConfig` (L152), `HYV4VLAttention` (L166), `HYV4VLPreTrainedModel` (L175), `HYV4VLRMSNorm` (L186), `HYV4VLVisionPatchEmbed` (L190), `HYV4VLVisionPatchMerger` (L208), `HYV4VLVisionAttention` (L253), `HYV4VLVisionModel` (L260), `HYV4VLRotaryEmbedding` (L267), `HYV4VLTextModel` (L271) … 7 more top-level declarations. |
| [`src/transformers/models/hy_v4_vl/processing_hy_v4_vl.py`#L25](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/processing_hy_v4_vl.py#L25) | Python implementation/support module; key declarations: HYV4VLProcessor **Declarations:** `HYV4VLProcessor` (L25). |
| [`src/transformers/models/hy_v4_vl/video_processing_hy_v4_vl.py`#L38](../../../../OSS/transformers/src/transformers/models/hy_v4_vl/video_processing_hy_v4_vl.py#L38) | size (`dict[str, int]`, *optional*):
    Total clip pixel budget, given by the required `longest_edge` key. A `shortest_edge` entry, which existing
    configs carry, is accepted but not used: frames are never upscaled.
; key declarations: HYV4VLVideoProcessorInitKwargs, smart_resize, HYV4VLVideoProcessor **Declarations:** `HYV4VLVideoProcessorInitKwargs` (L38), `smart_resize` (L65), `HYV4VLVideoProcessor` (L102). |
| [`tests/models/hy_v4_vl/__init__.py`](../../../../OSS/transformers/tests/models/hy_v4_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/hy_v4_vl/test_image_processing_hy_v4_vl.py`#L35](../../../../OSS/transformers/tests/models/hy_v4_vl/test_image_processing_hy_v4_vl.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HYV4VLImageProcessingTester` (L35), `HYV4VLImageProcessorTest` (L66). |
| [`tests/models/hy_v4_vl/test_modeling_hy_v4_vl.py`#L40](../../../../OSS/transformers/tests/models/hy_v4_vl/test_modeling_hy_v4_vl.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HYV4VLVisionText2TextModelTester` (L40), `HYV4VLModelTest` (L132), `HYV4VLIntegrationTest` (L237). |
| [`tests/models/hy_v4_vl/test_processing_hy_v4_vl.py`#L54](../../../../OSS/transformers/tests/models/hy_v4_vl/test_processing_hy_v4_vl.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HYV4VLProcessorTest` (L54). |
| [`tests/models/hy_v4_vl/test_video_processing_hy_v4_vl.py`#L38](../../../../OSS/transformers/tests/models/hy_v4_vl/test_video_processing_hy_v4_vl.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HYV4VLVideoProcessingTester` (L38), `HYV4VLVideoProcessingTest` (L81). |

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
