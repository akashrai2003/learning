# Qwen2 5 Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen2_5_vl.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/qwen2_5_vl.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen2.5-VL` (L24), `Notes` (L132), `Qwen2_5_VLConfig` (L234), `Qwen2_5_VLVisionConfig` (L238), `Qwen2_5_VLTextConfig` (L242), `Qwen2_5_VLProcessor` (L246). |
| [`src/transformers/models/qwen2_5_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen2_5_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen2_5_vl/configuration_qwen2_5_vl.py`#L36](../../../../OSS/transformers/src/transformers/models/qwen2_5_vl/configuration_qwen2_5_vl.py#L36) | tokens_per_second (`int`, *optional*, defaults to 41):
    Number of tokens to merge for each second of video.
window_size (`int`, *optional*, defaults to 11):
    Size of windows.
out_hidden_size (`int`, *optional*, def; key declarations: Qwen2_5_VLVisionConfig, Qwen2_5_VLTextConfig, Qwen2_5_VLConfig **Declarations:** `Qwen2_5_VLVisionConfig` (L36), `Qwen2_5_VLTextConfig` (L72), `Qwen2_5_VLConfig` (L161). |
| [`src/transformers/models/qwen2_5_vl/modeling_qwen2_5_vl.py`#L65](../../../../OSS/transformers/src/transformers/models/qwen2_5_vl/modeling_qwen2_5_vl.py#L65) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: Qwen2_5_VLRMSNorm, Qwen2_5_VLMLP, Qwen2_5_VisionPatchEmbed, Qwen2_5_VLVisionRotaryEmbedding, Qwen2_5_VLPatchMerger, rotate_half, apply_rotary_pos_emb_vision, repeat_kv **Declarations:** `Qwen2_5_VLRMSNorm` (L65), `Qwen2_5_VLMLP` (L85), `Qwen2_5_VisionPatchEmbed` (L99), `Qwen2_5_VLVisionRotaryEmbedding` (L125), `Qwen2_5_VLPatchMerger` (L185), `rotate_half` (L201), `apply_rotary_pos_emb_vision` (L208), `repeat_kv` (L222), `eager_attention_forward` (L234), `Qwen2_5_VLVisionAttention` (L259), `Qwen2_5_VLVisionBlock` (L342), `Qwen2_5_VLPreTrainedModel` (L373) … 9 more top-level declarations. |
| [`src/transformers/models/qwen2_5_vl/modular_qwen2_5_vl.py`#L68](../../../../OSS/transformers/src/transformers/models/qwen2_5_vl/modular_qwen2_5_vl.py#L68) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Qwen2_5_VLVisionConfig` (L68), `Qwen2_5_VLTextConfig` (L102), `Qwen2_5_VLConfig` (L106), `Qwen2_5_VLRMSNorm` (L110), `Qwen2_5_VLMLP` (L114), `Qwen2_5_VisionPatchEmbed` (L128), `Qwen2_5_VLVisionRotaryEmbedding` (L132), `Qwen2_5_VLPatchMerger` (L155), `Qwen2_5_VLVisionAttention` (L161), `Qwen2_5_VLVisionBlock` (L167), `Qwen2_5_VLPreTrainedModel` (L197), `Qwen2_5_VisionTransformerPretrainedModel` (L201) … 3 more top-level declarations. |
| [`src/transformers/models/qwen2_5_vl/processing_qwen2_5_vl.py`#L32](../../../../OSS/transformers/src/transformers/models/qwen2_5_vl/processing_qwen2_5_vl.py#L32) | Python implementation/support module; key declarations: Qwen2_5_VLProcessor **Declarations:** `Qwen2_5_VLProcessor` (L32). |
| [`tests/models/qwen2_5_vl/__init__.py`](../../../../OSS/transformers/tests/models/qwen2_5_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen2_5_vl/test_modeling_qwen2_5_vl.py`#L55](../../../../OSS/transformers/tests/models/qwen2_5_vl/test_modeling_qwen2_5_vl.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen2_5_VLVisionText2TextModelTester` (L55), `Qwen2_5_VLModelTest` (L181), `Qwen2_5_VLIntegrationTest` (L502). |
| [`tests/models/qwen2_5_vl/test_processing_qwen2_5_vl.py`#L32](../../../../OSS/transformers/tests/models/qwen2_5_vl/test_processing_qwen2_5_vl.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen2_5_VLProcessorTest` (L32). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
