# Ovis2 5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/ovis2_5.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/ovis2_5.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Ovis2.5` (L18), `Overview` (L20), `Usage` (L36), `Image inference` (L42), `Video inference` (L88), `Thinking mode` (L125). |
| [`src/transformers/models/ovis2_5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/ovis2_5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/ovis2_5/configuration_ovis2_5.py`#L29](../../../../OSS/transformers/src/transformers/models/ovis2_5/configuration_ovis2_5.py#L29) | window_size (`int`, *optional*, defaults to 112):
    Window size, in input pixels, used by windowed vision-attention layers.
temporal_patch_size (`int`, *optional*, defaults to 1):
    Number of consecutive video frames; key declarations: Ovis2_5VisionConfig, Ovis2_5Config **Declarations:** `Ovis2_5VisionConfig` (L29), `Ovis2_5Config` (L75). |
| [`src/transformers/models/ovis2_5/image_processing_ovis2_5.py`#L34](../../../../OSS/transformers/src/transformers/models/ovis2_5/image_processing_ovis2_5.py#L34) | patch_size (`int`, *optional*, defaults to 16):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Ovis2_5ImageProcessorKwargs, smart_resize, Ovis2_5ImageProcessor **Declarations:** `Ovis2_5ImageProcessorKwargs` (L34), `smart_resize` (L49), `Ovis2_5ImageProcessor` (L98). |
| [`src/transformers/models/ovis2_5/image_processing_pil_ovis2_5.py`#L32](../../../../OSS/transformers/src/transformers/models/ovis2_5/image_processing_pil_ovis2_5.py#L32) | patch_size (`int`, *optional*, defaults to 16):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Ovis2_5ImageProcessorKwargs, smart_resize, Ovis2_5ImageProcessorPil **Declarations:** `Ovis2_5ImageProcessorKwargs` (L32), `smart_resize` (L47), `Ovis2_5ImageProcessorPil` (L96). |
| [`src/transformers/models/ovis2_5/modeling_ovis2_5.py`#L62](../../../../OSS/transformers/src/transformers/models/ovis2_5/modeling_ovis2_5.py#L62) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: Ovis2_5VisionRotaryEmbedding, Ovis2_5VisionEmbeddings, Ovis2_5VisionMLP, eager_attention_forward, rotate_half, repeat_kv, apply_rotary_pos_emb_vision, Ovis2_5VisionAttention **Declarations:** `Ovis2_5VisionRotaryEmbedding` (L62), `Ovis2_5VisionEmbeddings` (L122), `Ovis2_5VisionMLP` (L189), `eager_attention_forward` (L204), `rotate_half` (L229), `repeat_kv` (L236), `apply_rotary_pos_emb_vision` (L248), `Ovis2_5VisionAttention` (L262), `Ovis2_5VisionEncoderLayer` (L368), `Ovis2_5VisualTokenProjector` (L410), `Ovis2_5VisualEmbeddingProjection` (L439), `Ovis2_5MultiModalProjector` (L446) … 4 more top-level declarations. |
| [`src/transformers/models/ovis2_5/modular_ovis2_5.py`#L57](../../../../OSS/transformers/src/transformers/models/ovis2_5/modular_ovis2_5.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Ovis2_5ImageProcessorKwargs` (L57), `smart_resize` (L68), `Ovis2_5ImageProcessor` (L116), `Ovis2_5ImageProcessorPil` (L127), `Ovis2_5VideoProcessorInitKwargs` (L138), `Ovis2_5VideoProcessor` (L153), `Ovis2_5VisionConfig` (L236), `Ovis2_5Config` (L273), `Ovis2_5VisionRotaryEmbedding` (L302), `Ovis2_5VisionEmbeddings` (L306), `Ovis2_5VisionMLP` (L357), `Ovis2_5VisionAttention` (L361) … 8 more top-level declarations. |
| [`src/transformers/models/ovis2_5/processing_ovis2_5.py`#L21](../../../../OSS/transformers/src/transformers/models/ovis2_5/processing_ovis2_5.py#L21) | Processor class for Ovis2.5.; key declarations: Ovis2_5Processor **Declarations:** `Ovis2_5Processor` (L21). |
| [`src/transformers/models/ovis2_5/video_processing_ovis2_5.py`#L34](../../../../OSS/transformers/src/transformers/models/ovis2_5/video_processing_ovis2_5.py#L34) | patch_size (`int`, *optional*, defaults to 16):
    The spatial patch size used by the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size used by the vision encoder.
merge; key declarations: Ovis2_5VideoProcessorInitKwargs, smart_resize, Ovis2_5VideoProcessor **Declarations:** `Ovis2_5VideoProcessorInitKwargs` (L34), `smart_resize` (L49), `Ovis2_5VideoProcessor` (L98). |
| [`tests/models/ovis2_5/__init__.py`](../../../../OSS/transformers/tests/models/ovis2_5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/ovis2_5/test_image_processing_ovis2_5.py`#L34](../../../../OSS/transformers/tests/models/ovis2_5/test_image_processing_ovis2_5.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ovis2_5ImageProcessingTester` (L34), `Ovis2_5ImageProcessingTest` (L66). |
| [`tests/models/ovis2_5/test_modeling_ovis2_5.py`#L46](../../../../OSS/transformers/tests/models/ovis2_5/test_modeling_ovis2_5.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ovis2_5VisionText2TextModelTester` (L46), `Ovis2_5ModelTest` (L114), `Ovis2_5IntegrationTest` (L198). |
| [`tests/models/ovis2_5/test_processing_ovis2_5.py`#L27](../../../../OSS/transformers/tests/models/ovis2_5/test_processing_ovis2_5.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ovis2_5ProcessorTest` (L27). |
| [`tests/models/ovis2_5/test_video_processing_ovis2_5.py`#L31](../../../../OSS/transformers/tests/models/ovis2_5/test_video_processing_ovis2_5.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ovis2_5VideoProcessingTester` (L31), `Ovis2_5VideoProcessingTest` (L103). |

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
