# Qwen3 Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen3_vl.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/qwen3_vl.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen3-VL` (L24), `Qwen3VLConfig` (L85), `Qwen3VLVisionConfig` (L89), `Qwen3VLTextConfig` (L93), `Qwen3VLProcessor` (L97), `Qwen3VLVideoProcessor` (L102). |
| [`src/transformers/models/qwen3_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen3_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen3_vl/configuration_qwen3_vl.py`#L29](../../../../OSS/transformers/src/transformers/models/qwen3_vl/configuration_qwen3_vl.py#L29) | out_hidden_size (`int`, *optional*, defaults to 3584):
    The output hidden size of the vision model.
num_position_embeddings (`int`, *optional*, defaults to 2304):
    The maximum sequence length that this model might ; key declarations: Qwen3VLVisionConfig, Qwen3VLTextConfig, Qwen3VLConfig **Declarations:** `Qwen3VLVisionConfig` (L29), `Qwen3VLTextConfig` (L62), `Qwen3VLConfig` (L111). |
| [`src/transformers/models/qwen3_vl/modeling_qwen3_vl.py`#L68](../../../../OSS/transformers/src/transformers/models/qwen3_vl/modeling_qwen3_vl.py#L68) | deepstack_features (`List[torch.Tensor]`, *optional*):
    List of hidden-states (feature maps) from deepstack layers.; key declarations: BaseModelOutputWithDeepstackFeatures, Qwen3VLVisionMLP, Qwen3VLVisionPatchEmbed, Qwen3VLVisionRotaryEmbedding, Qwen3VLVisionPatchMerger, rotate_half, apply_rotary_pos_emb_vision, repeat_kv **Declarations:** `BaseModelOutputWithDeepstackFeatures` (L68), `Qwen3VLVisionMLP` (L77), `Qwen3VLVisionPatchEmbed` (L90), `Qwen3VLVisionRotaryEmbedding` (L110), `Qwen3VLVisionPatchMerger` (L170), `rotate_half` (L186), `apply_rotary_pos_emb_vision` (L193), `repeat_kv` (L207), `eager_attention_forward` (L219), `Qwen3VLVisionAttention` (L244), `Qwen3VLVisionBlock` (L327), `Qwen3VLTextRotaryEmbedding` (L357) … 10 more top-level declarations. |
| [`src/transformers/models/qwen3_vl/modular_qwen3_vl.py`#L89](../../../../OSS/transformers/src/transformers/models/qwen3_vl/modular_qwen3_vl.py#L89) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `BaseModelOutputWithDeepstackFeatures` (L89), `Qwen3VLVisionConfig` (L100), `Qwen3VLTextConfig` (L133), `Qwen3VLConfig` (L182), `Qwen3VLVisionMLP` (L220), `Qwen3VLVisionPatchEmbed` (L233), `Qwen3VLVisionRotaryEmbedding` (L245), `Qwen3VLVisionPatchMerger` (L249), `Qwen3VLVisionAttention` (L265), `Qwen3VLVisionBlock` (L271), `Qwen3VLTextRotaryEmbedding` (L280), `Qwen3VLTextAttention` (L302) … 9 more top-level declarations. |
| [`src/transformers/models/qwen3_vl/processing_qwen3_vl.py`#L35](../../../../OSS/transformers/src/transformers/models/qwen3_vl/processing_qwen3_vl.py#L35) | Python implementation/support module; key declarations: Qwen3VLProcessor **Declarations:** `Qwen3VLProcessor` (L35). |
| [`src/transformers/models/qwen3_vl/video_processing_qwen3_vl.py`#L41](../../../../OSS/transformers/src/transformers/models/qwen3_vl/video_processing_qwen3_vl.py#L41) | patch_size (`int`, *optional*, defaults to 16):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Qwen3VLVideoProcessorInitKwargs, smart_resize, Qwen3VLVideoProcessor **Declarations:** `Qwen3VLVideoProcessorInitKwargs` (L41), `smart_resize` (L75), `Qwen3VLVideoProcessor` (L112). |
| [`tests/models/qwen3_vl/__init__.py`](../../../../OSS/transformers/tests/models/qwen3_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen3_vl/test_modeling_qwen3_vl.py`#L52](../../../../OSS/transformers/tests/models/qwen3_vl/test_modeling_qwen3_vl.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3VLVisionText2TextModelTester` (L52), `Qwen3VLModelTest` (L128), `Qwen3VLTextModelPositionIdsTest` (L493), `Qwen3VLIntegrationTest` (L594). |
| [`tests/models/qwen3_vl/test_processing_qwen3_vl.py`#L30](../../../../OSS/transformers/tests/models/qwen3_vl/test_processing_qwen3_vl.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3VLProcessorTest` (L30). |
| [`tests/models/qwen3_vl/test_video_processing_qwen3_vl.py`#L34](../../../../OSS/transformers/tests/models/qwen3_vl/test_video_processing_qwen3_vl.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3VLVideoProcessingTester` (L34), `Qwen3VLVideoProcessingTest` (L152). |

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
