# Glm4V model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 15

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm4v.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/glm4v.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `GLM-V` (L21), `Overview` (L23), `Support Model` (L44), `Usage` (L60), `Glm4vConfig` (L178), `Glm4vVisionConfig` (L182). |
| [`src/transformers/models/glm4v/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm4v/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm4v/configuration_glm4v.py`#L29](../../../../OSS/transformers/src/transformers/models/glm4v/configuration_glm4v.py#L29) | out_hidden_size (`int`, *optional*, defaults to 4096):
    The output hidden size of the vision model.

Example:

```python
>>> from transformers import Glm4vVisionConfig, Glm4vVisionModel

>>> # Initializing a Glm4vVisi; key declarations: Glm4vVisionConfig, Glm4vTextConfig, Glm4vConfig **Declarations:** `Glm4vVisionConfig` (L29), `Glm4vTextConfig` (L74), `Glm4vConfig` (L133). |
| [`src/transformers/models/glm4v/convert_glm4v_mgt_weights_to_hf.py`#L27](../../../../OSS/transformers/src/transformers/models/glm4v/convert_glm4v_mgt_weights_to_hf.py#L27) | Python implementation/support module; key declarations: UnpicklerWrapper, dict_access_multi, _build_neox_to_llama_perm, _apply_rope_permute, merge_qkv, merge_qkv_vit, merge_glu, merge_glu_vit **Declarations:** `UnpicklerWrapper` (L27), `dict_access_multi` (L41), `_build_neox_to_llama_perm` (L47), `_apply_rope_permute` (L55), `merge_qkv` (L80), `merge_qkv_vit` (L132), `merge_glu` (L159), `merge_glu_vit` (L167), `split_glu` (L175), `merge_tensors` (L185), `save_sharded_model` (L203), `merge_tp_weights` (L282) … 1 more top-level declarations. |
| [`src/transformers/models/glm4v/image_processing_glm4v.py`#L38](../../../../OSS/transformers/src/transformers/models/glm4v/image_processing_glm4v.py#L38) | Image processor class for GLM-4.1V.; key declarations: Glm4vImageProcessorKwargs, smart_resize, Glm4vImageProcessor **Declarations:** `Glm4vImageProcessorKwargs` (L38), `smart_resize` (L53), `Glm4vImageProcessor` (L90). |
| [`src/transformers/models/glm4v/image_processing_pil_glm4v.py`#L37](../../../../OSS/transformers/src/transformers/models/glm4v/image_processing_pil_glm4v.py#L37) | Generated/copy-linked implementation from `transformers.models.glm4v.image_processing_glm4v.smart_resize`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.glm4v.image_processing_glm4v.smart_resize`. **Declarations:** `smart_resize` (L37), `Glm4vImageProcessorKwargs` (L73), `Glm4vImageProcessorPil` (L89). |
| [`src/transformers/models/glm4v/modeling_glm4v.py`#L59](../../../../OSS/transformers/src/transformers/models/glm4v/modeling_glm4v.py#L59) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: Glm4vRMSNorm, Glm4VisionMlp, Glm4vVisionPatchEmbed, Glm4vVisionRotaryEmbedding, Glm4vVisionPatchMerger, Glm4vVisionEmbeddings, rotate_half, apply_rotary_pos_emb_vision **Declarations:** `Glm4vRMSNorm` (L59), `Glm4VisionMlp` (L79), `Glm4vVisionPatchEmbed` (L93), `Glm4vVisionRotaryEmbedding` (L113), `Glm4vVisionPatchMerger` (L171), `Glm4vVisionEmbeddings` (L188), `rotate_half` (L262), `apply_rotary_pos_emb_vision` (L269), `repeat_kv` (L283), `eager_attention_forward` (L295), `Glm4vVisionAttention` (L320), `Glm4vVisionBlock` (L403) … 11 more top-level declarations. |
| [`src/transformers/models/glm4v/modular_glm4v.py`#L71](../../../../OSS/transformers/src/transformers/models/glm4v/modular_glm4v.py#L71) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Glm4vVisionConfig` (L71), `Glm4vTextConfig` (L116), `Glm4vConfig` (L175), `Glm4vRMSNorm` (L225), `Glm4VisionMlp` (L229), `Glm4vVisionPatchEmbed` (L235), `Glm4vVisionRotaryEmbedding` (L247), `Glm4vVisionPatchMerger` (L251), `Glm4vVisionEmbeddings` (L268), `Glm4vVisionAttention` (L342), `Glm4vVisionBlock` (L350), `Glm4vTextRotaryEmbedding` (L359) … 11 more top-level declarations. |
| [`src/transformers/models/glm4v/processing_glm4v.py`#L32](../../../../OSS/transformers/src/transformers/models/glm4v/processing_glm4v.py#L32) | Python implementation/support module; key declarations: Glm4vProcessor **Declarations:** `Glm4vProcessor` (L32). |
| [`src/transformers/models/glm4v/video_processing_glm4v.py`#L39](../../../../OSS/transformers/src/transformers/models/glm4v/video_processing_glm4v.py#L39) | Generated/copy-linked implementation from `transformers.models.glm4v.image_processing_glm4v.smart_resize`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.glm4v.image_processing_glm4v.smart_resize`. **Declarations:** `smart_resize` (L39), `Glm4vVideoProcessorInitKwargs` (L75), `Glm4vVideoProcessor` (L97). |
| [`tests/models/glm4v/__init__.py`](../../../../OSS/transformers/tests/models/glm4v/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm4v/test_image_processing_glm4v.py`#L36](../../../../OSS/transformers/tests/models/glm4v/test_image_processing_glm4v.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm4vImageProcessingTester` (L36), `Glm4vImageProcessingTest` (L88). |
| [`tests/models/glm4v/test_modeling_glm4v.py`#L51](../../../../OSS/transformers/tests/models/glm4v/test_modeling_glm4v.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm4vVisionText2TextModelTester` (L51), `Glm4vModelTest` (L175), `Glm4vIntegrationTest` (L245). |
| [`tests/models/glm4v/test_processing_glm4v.py`#L31](../../../../OSS/transformers/tests/models/glm4v/test_processing_glm4v.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm4vProcessorTest` (L31). |
| [`tests/models/glm4v/test_video_processing_glm4v.py`#L35](../../../../OSS/transformers/tests/models/glm4v/test_video_processing_glm4v.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm4vVideoProcessingTester` (L35), `Glm4vVideoProcessingTest` (L153). |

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

**Coverage note:** these 15 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
