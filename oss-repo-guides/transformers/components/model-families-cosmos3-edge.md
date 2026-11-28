# Cosmos3 Edge model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/cosmos3_edge.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/cosmos3_edge.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Cosmos3 Edge` (L18), `Usage` (L30), `Cosmos3EdgeConfig` (L65), `Cosmos3EdgeTextConfig` (L69), `Cosmos3EdgeVisionConfig` (L73), `Cosmos3EdgeProcessor` (L77). |
| [`src/transformers/models/cosmos3_edge/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/cosmos3_edge/configuration_cosmos3_edge.py`#L28](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/configuration_cosmos3_edge.py#L28) | ```python
>>> from transformers import Cosmos3EdgeTextModel, Cosmos3EdgeTextConfig

>>> # Initializing a Cosmos3EdgeText cosmos3_edge_text-7b style configuration
>>> configuration = Cosmos3EdgeTextConfig()

>>> # Initial; key declarations: Cosmos3EdgeTextConfig, Cosmos3EdgeVisionConfig, Cosmos3EdgeConfig **Declarations:** `Cosmos3EdgeTextConfig` (L28), `Cosmos3EdgeVisionConfig` (L118), `Cosmos3EdgeConfig` (L141). |
| [`src/transformers/models/cosmos3_edge/image_processing_cosmos3_edge.py`#L33](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/image_processing_cosmos3_edge.py#L33) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Cosmos3EdgeImageProcessorKwargs, smart_resize, Cosmos3EdgeImageProcessor **Declarations:** `Cosmos3EdgeImageProcessorKwargs` (L33), `smart_resize` (L48), `Cosmos3EdgeImageProcessor` (L85). |
| [`src/transformers/models/cosmos3_edge/image_processing_pil_cosmos3_edge.py`#L32](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/image_processing_pil_cosmos3_edge.py#L32) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Cosmos3EdgeImageProcessorKwargs, smart_resize, Cosmos3EdgeImageProcessorPil **Declarations:** `Cosmos3EdgeImageProcessorKwargs` (L32), `smart_resize` (L47), `Cosmos3EdgeImageProcessorPil` (L84). |
| [`src/transformers/models/cosmos3_edge/modeling_cosmos3_edge.py`#L56](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/modeling_cosmos3_edge.py#L56) | Rotates half the hidden dims of the input.; key declarations: Cosmos3EdgeTextRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Cosmos3EdgeTextAttention, Cosmos3EdgeTextMLP, Cosmos3EdgeTextRMSNorm **Declarations:** `Cosmos3EdgeTextRotaryEmbedding` (L56), `rotate_half` (L120), `apply_rotary_pos_emb` (L128), `repeat_kv` (L153), `eager_attention_forward` (L165), `Cosmos3EdgeTextAttention` (L191), `Cosmos3EdgeTextMLP` (L259), `Cosmos3EdgeTextRMSNorm` (L278), `Cosmos3EdgeTextDecoderLayer` (L298), `Cosmos3EdgeVisionEmbeddings` (L340), `Cosmos3EdgeVisionAttention` (L433), `Cosmos3EdgeMLP` (L517) … 8 more top-level declarations. |
| [`src/transformers/models/cosmos3_edge/modular_cosmos3_edge.py`#L85](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/modular_cosmos3_edge.py#L85) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Cosmos3EdgeTextConfig` (L85), `Cosmos3EdgeVisionConfig` (L144), `Cosmos3EdgeConfig` (L162), `Cosmos3EdgeTextRotaryEmbedding` (L200), `Cosmos3EdgeTextAttention` (L204), `Cosmos3EdgeTextMLP` (L208), `Cosmos3EdgeTextRMSNorm` (L218), `Cosmos3EdgeTextDecoderLayer` (L222), `Cosmos3EdgeVisionEmbeddings` (L244), `Cosmos3EdgeVisionAttention` (L315), `Cosmos3EdgeVisionEncoderLayer` (L381), `Cosmos3EdgeEncoder` (L409) … 12 more top-level declarations. |
| [`src/transformers/models/cosmos3_edge/processing_cosmos3_edge.py`#L34](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/processing_cosmos3_edge.py#L34) | Construct a Cosmos3 Edge multimodal prompt from image, video, and text inputs.; key declarations: Cosmos3EdgeProcessor **Declarations:** `Cosmos3EdgeProcessor` (L34). |
| [`src/transformers/models/cosmos3_edge/video_processing_cosmos3_edge.py`#L38](../../../../OSS/transformers/src/transformers/models/cosmos3_edge/video_processing_cosmos3_edge.py#L38) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Cosmos3EdgeVideoProcessorInitKwargs, smart_resize, Cosmos3EdgeVideoProcessor **Declarations:** `Cosmos3EdgeVideoProcessorInitKwargs` (L38), `smart_resize` (L53), `Cosmos3EdgeVideoProcessor` (L90). |
| [`tests/models/cosmos3_edge/__init__.py`#L1](../../../../OSS/transformers/tests/models/cosmos3_edge/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/cosmos3_edge/test_image_processing_cosmos3_edge.py`#L26](../../../../OSS/transformers/tests/models/cosmos3_edge/test_image_processing_cosmos3_edge.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cosmos3EdgeImageProcessingTester` (L26), `Cosmos3EdgeImageProcessingTest` (L56). |
| [`tests/models/cosmos3_edge/test_modeling_cosmos3_edge.py`#L49](../../../../OSS/transformers/tests/models/cosmos3_edge/test_modeling_cosmos3_edge.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cosmos3EdgeTextModelTester` (L49), `Cosmos3EdgeTextModelTest` (L105), `Cosmos3EdgeVisionText2TextModelTester` (L118), `Cosmos3EdgeModelTest` (L195), `Cosmos3EdgeForConditionalGenerationIntegrationTest` (L214). |
| [`tests/models/cosmos3_edge/test_processing_cosmos3_edge.py`#L47](../../../../OSS/transformers/tests/models/cosmos3_edge/test_processing_cosmos3_edge.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cosmos3EdgeProcessorTest` (L47). |
| [`tests/models/cosmos3_edge/test_video_processing_cosmos3_edge.py`#L33](../../../../OSS/transformers/tests/models/cosmos3_edge/test_video_processing_cosmos3_edge.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cosmos3EdgeVideoProcessingTester` (L33), `Cosmos3EdgeVideoProcessingTest` (L110). |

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
