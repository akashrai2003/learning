# Minimax M3 Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/minimax_m3_vl.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/minimax_m3_vl.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `MiniMax-M3-VL` (L22), `Overview` (L24), `Architecture` (L28), `Block-sparse attention (Lightning Indexer)` (L29), `Vision tower` (L45), `Usage examples` (L51). |
| [`src/transformers/models/minimax_m3_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/minimax_m3_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/minimax_m3_vl/configuration_minimax_m3_vl.py`#L29](../../../../OSS/transformers/src/transformers/models/minimax_m3_vl/configuration_minimax_m3_vl.py#L29) | dense_intermediate_size (`int`, *optional*, defaults to 12288):
    Intermediate size of the dense MLP used on layers whose `mlp_layer_types` entry is `"dense"`.
shared_intermediate_size (`int`, *optional*, defaults to 3; key declarations: MiniMaxM3VLTextConfig, MiniMaxM3VLVisionConfig, MiniMaxM3VLConfig **Declarations:** `MiniMaxM3VLTextConfig` (L29), `MiniMaxM3VLVisionConfig` (L154), `MiniMaxM3VLConfig` (L183). |
| [`src/transformers/models/minimax_m3_vl/image_processing_minimax_m3_vl.py`#L36](../../../../OSS/transformers/src/transformers/models/minimax_m3_vl/image_processing_minimax_m3_vl.py#L36) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: MiniMaxM3VLImageProcessorKwargs, smart_resize, MiniMaxM3VLImageProcessor **Declarations:** `MiniMaxM3VLImageProcessorKwargs` (L36), `smart_resize` (L57), `MiniMaxM3VLImageProcessor` (L87). |
| [`src/transformers/models/minimax_m3_vl/modeling_minimax_m3_vl.py`#L57](../../../../OSS/transformers/src/transformers/models/minimax_m3_vl/modeling_minimax_m3_vl.py#L57) | Gemma-style RMSNorm: normalizes in fp32 and scales by `weight + 1`.; key declarations: MiniMaxM3VLSparseCacheLayer, MiniMaxM3VLSparseStaticCacheLayer, MiniMaxM3VLRMSNorm, MiniMaxM3VLDenseMLP, MiniMaxM3VLExperts, MiniMaxM3VLTopKRouter, MiniMaxM3VLSparseMoeBlock, MiniMaxM3VLRotaryEmbedding **Declarations:** `MiniMaxM3VLSparseCacheLayer` (L57), `MiniMaxM3VLSparseStaticCacheLayer` (L96), `MiniMaxM3VLRMSNorm` (L153), `MiniMaxM3VLDenseMLP` (L175), `MiniMaxM3VLExperts` (L194), `MiniMaxM3VLTopKRouter` (L234), `MiniMaxM3VLSparseMoeBlock` (L255), `MiniMaxM3VLRotaryEmbedding` (L278), `repeat_kv` (L328), `eager_attention_forward` (L340), `apply_rotary_pos_emb` (L365), `rotate_half` (L401) … 12 more top-level declarations. |
| [`src/transformers/models/minimax_m3_vl/modular_minimax_m3_vl.py`#L68](../../../../OSS/transformers/src/transformers/models/minimax_m3_vl/modular_minimax_m3_vl.py#L68) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MiniMaxM3VLTextConfig` (L68), `MiniMaxM3VLVisionConfig` (L168), `MiniMaxM3VLConfig` (L197), `MiniMaxM3VLSparseCacheLayer` (L226), `MiniMaxM3VLSparseStaticCacheLayer` (L265), `MiniMaxM3VLRMSNorm` (L322), `MiniMaxM3VLDenseMLP` (L326), `MiniMaxM3VLExperts` (L344), `MiniMaxM3VLTopKRouter` (L360), `MiniMaxM3VLSparseMoeBlock` (L377), `MiniMaxM3VLRotaryEmbedding` (L386), `MiniMaxM3VLAttention` (L390) … 12 more top-level declarations. |
| [`src/transformers/models/minimax_m3_vl/processing_minimax_m3_vl.py`#L26](../../../../OSS/transformers/src/transformers/models/minimax_m3_vl/processing_minimax_m3_vl.py#L26) | Combines tokenizer + image_processor + video_processor for MiniMax M3 VL.

Expands `IMAGE_TOKEN` / `VIDEO_TOKEN` markers in the prompt into the matching
number of placeholder tokens (one per merged patch), wrapped in `VI; key declarations: MiniMaxM3VLProcessor **Declarations:** `MiniMaxM3VLProcessor` (L26). |
| [`src/transformers/models/minimax_m3_vl/video_processing_minimax_m3_vl.py`#L23](../../../../OSS/transformers/src/transformers/models/minimax_m3_vl/video_processing_minimax_m3_vl.py#L23) | Video processor for MiniMax M3 VL.; key declarations: MiniMaxM3VLVideoProcessorKwargs, MiniMaxM3VLVideoProcessor **Declarations:** `MiniMaxM3VLVideoProcessorKwargs` (L23), `MiniMaxM3VLVideoProcessor` (L58). |
| [`tests/models/minimax_m3_vl/__init__.py`](../../../../OSS/transformers/tests/models/minimax_m3_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/minimax_m3_vl/test_modeling_minimax_m3_vl.py`#L63](../../../../OSS/transformers/tests/models/minimax_m3_vl/test_modeling_minimax_m3_vl.py#L63) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniMaxM3VLVisionText2TextModelTester` (L63), `MiniMaxM3VLModelTest` (L125), `MiniMaxM3VLIntegrationTest` (L381). |
| [`tests/models/minimax_m3_vl/test_video_processing_minimax_m3_vl.py`#L39](../../../../OSS/transformers/tests/models/minimax_m3_vl/test_video_processing_minimax_m3_vl.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniMaxM3VLVideoProcessingTester` (L39), `MiniMaxM3VLVideoProcessingTest` (L129). |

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
