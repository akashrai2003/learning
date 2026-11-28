# Kimi K25 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/kimi_k25.md`#L23](../../../../OSS/transformers/docs/source/en/model_doc/kimi_k25.md#L23) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `KimiK-2.5, KimiK-2.6, KimiK-2.7` (L23), `Overview` (L28), `Usage examples` (L38), `Kimi_K25ImageProcessor` (L85), `Kimi_K25Processor` (L89), `Kimi_K25VideoProcessor` (L93). |
| [`src/transformers/models/kimi_k25/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/kimi_k25/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/kimi_k25/configuration_kimi_k25.py`#L29](../../../../OSS/transformers/src/transformers/models/kimi_k25/configuration_kimi_k25.py#L29) | pos_emb_height (`int`, *optional*):
    Initial position embedding height.
pos_emb_width (`int`, *optional*):
    Initial position embedding width.
pos_emb_time (`int`, *optional*):
    Initial position embedding time di; key declarations: Kimi_K25VisionConfig, Kimi_K25Config **Declarations:** `Kimi_K25VisionConfig` (L29), `Kimi_K25Config` (L59). |
| [`src/transformers/models/kimi_k25/image_processing_kimi_k25.py`#L35](../../../../OSS/transformers/src/transformers/models/kimi_k25/image_processing_kimi_k25.py#L35) | Torchvision Image processor class for KimiK2.5.; key declarations: Kimi_K25ImageProcessorKwargs, navit_resize, Kimi_K25ImageProcessor **Declarations:** `Kimi_K25ImageProcessorKwargs` (L35), `navit_resize` (L50), `Kimi_K25ImageProcessor` (L86). |
| [`src/transformers/models/kimi_k25/modeling_kimi_k25.py`#L57](../../../../OSS/transformers/src/transformers/models/kimi_k25/modeling_kimi_k25.py#L57) | Per-patch index into a temporal embedding table whose row `0` is a zero pad, or pop
`"frame_index"` from `kwargs`.

Single-frame clips (`t == 1`, images) map every patch to `0` (no temporal term); frame `f` of a
multi-fr; key declarations: Kimi_K25ModelOutputWithPast, Kimi_K25CausalLMOutputWithPast, get_vision_frame_index, Kimi_K25VisionPositionEmbeddings, Kimi_K25VisionPatchEmbed, Kimi_K25VisionRotaryEmbedding, Kimi_K25VisionMLP, rotate_half **Declarations:** `Kimi_K25ModelOutputWithPast` (L57), `Kimi_K25CausalLMOutputWithPast` (L69), `get_vision_frame_index` (L79), `Kimi_K25VisionPositionEmbeddings` (L98), `Kimi_K25VisionPatchEmbed` (L143), `Kimi_K25VisionRotaryEmbedding` (L158), `Kimi_K25VisionMLP` (L218), `rotate_half` (L229), `apply_rotary_pos_emb_vision` (L236), `repeat_kv` (L250), `eager_attention_forward` (L262), `Kimi_K25VisionAttention` (L287) … 7 more top-level declarations. |
| [`src/transformers/models/kimi_k25/modular_kimi_k25.py`#L62](../../../../OSS/transformers/src/transformers/models/kimi_k25/modular_kimi_k25.py#L62) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `get_vision_frame_index` (L62), `get_vision_temporal_merge_index` (L81), `Kimi_K25VisionConfig` (L141), `Kimi_K25Config` (L171), `Kimi_K25ModelOutputWithPast` (L202), `Kimi_K25CausalLMOutputWithPast` (L206), `Kimi_K25VisionPositionEmbeddings` (L210), `Kimi_K25VisionPatchEmbed` (L255), `Kimi_K25VisionRotaryEmbedding` (L270), `Kimi_K25VisionMLP` (L280), `Kimi_K25VisionAttention` (L285), `Kimi_K25VisionEncoderLayer` (L367) … 6 more top-level declarations. |
| [`src/transformers/models/kimi_k25/processing_kimi_k25.py`#L34](../../../../OSS/transformers/src/transformers/models/kimi_k25/processing_kimi_k25.py#L34) | Python implementation/support module; key declarations: Kimi_K25Processor **Declarations:** `Kimi_K25Processor` (L34). |
| [`src/transformers/models/kimi_k25/video_processing_kimi_k25.py`#L37](../../../../OSS/transformers/src/transformers/models/kimi_k25/video_processing_kimi_k25.py#L37) | video processor class for KimiK2.5.; key declarations: navit_resize, Kimi_K25VideoProcessorInitKwargs, Kimi_K25VideoProcessor **Declarations:** `navit_resize` (L37), `Kimi_K25VideoProcessorInitKwargs` (L72), `Kimi_K25VideoProcessor` (L91). |
| [`tests/models/kimi_k25/__init__.py`](../../../../OSS/transformers/tests/models/kimi_k25/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/kimi_k25/test_image_processing_kimi_k25.py`#L38](../../../../OSS/transformers/tests/models/kimi_k25/test_image_processing_kimi_k25.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kimi26ImageProcessingTester` (L38), `Kimi26ImageProcessingTest` (L78). |
| [`tests/models/kimi_k25/test_modeling_kimi_k25.py`#L46](../../../../OSS/transformers/tests/models/kimi_k25/test_modeling_kimi_k25.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kimi_K25VisionText2TextModelTester` (L46), `Kimi_K25ModelTest` (L126), `KimiK25IntegrationTest` (L160). |
| [`tests/models/kimi_k25/test_processing_kimi_k25.py`#L32](../../../../OSS/transformers/tests/models/kimi_k25/test_processing_kimi_k25.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kimi_K25ProcessorTest` (L32). |
| [`tests/models/kimi_k25/test_video_processing_kimi_k25.py`#L38](../../../../OSS/transformers/tests/models/kimi_k25/test_video_processing_kimi_k25.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kimi_k25VideoProcessingTester` (L38), `Kimi_k25VideoProcessingTest` (L136). |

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
