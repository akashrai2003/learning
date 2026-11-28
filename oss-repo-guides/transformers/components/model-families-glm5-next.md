# Glm5 Next model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm5_next.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/glm5_next.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `GLM-5.3-Flash` (L22), `Overview` (L24), `GLM-5.3-Flash` (L29), `Notes` (L38), `Glm5NextConfig` (L42), `Glm5NextTextConfig` (L46). |
| [`src/transformers/models/glm5_next/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm5_next/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm5_next/configuration_glm5_next.py`#L29](../../../../OSS/transformers/src/transformers/models/glm5_next/configuration_glm5_next.py#L29) | n_group (`int`, *optional*, defaults to 1):
    Number of routed expert groups.
mlp_layer_types (`list[str]`, *optional*):
    Per-layer feed-forward schedule. Values are `"dense"` or `"sparse"`.
index_topk (`int`, *opti; key declarations: Glm5NextTextConfig, Glm5NextVisionConfig, Glm5NextConfig **Declarations:** `Glm5NextTextConfig` (L29), `Glm5NextVisionConfig` (L227), `Glm5NextConfig` (L264). |
| [`src/transformers/models/glm5_next/image_processing_glm5_next.py`#L34](../../../../OSS/transformers/src/transformers/models/glm5_next/image_processing_glm5_next.py#L34) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Glm5NextImageProcessorKwargs, smart_resize, Glm5NextImageProcessor **Declarations:** `Glm5NextImageProcessorKwargs` (L34), `smart_resize` (L60), `Glm5NextImageProcessor` (L125). |
| [`src/transformers/models/glm5_next/image_processing_pil_glm5_next.py`#L32](../../../../OSS/transformers/src/transformers/models/glm5_next/image_processing_pil_glm5_next.py#L32) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Glm5NextImageProcessorKwargs, smart_resize, Glm5NextImageProcessorPil **Declarations:** `Glm5NextImageProcessorKwargs` (L32), `smart_resize` (L58), `Glm5NextImageProcessorPil` (L123). |
| [`src/transformers/models/glm5_next/modeling_glm5_next.py`#L67](../../../../OSS/transformers/src/transformers/models/glm5_next/modeling_glm5_next.py#L67) | Collection of expert weights stored as 3D tensors.; key declarations: Glm5NextTextRMSNorm, Glm5NextTextMLP, Glm5NextTextExperts, Glm5NextTextTopkRouter, Glm5NextTextMoE, Glm5NextTextUnweightedRMSNorm, Glm5NextTextHyperConnection, Glm5NextTextHyperHead **Declarations:** `Glm5NextTextRMSNorm` (L67), `Glm5NextTextMLP` (L87), `Glm5NextTextExperts` (L109), `Glm5NextTextTopkRouter` (L146), `Glm5NextTextMoE` (L187), `Glm5NextTextUnweightedRMSNorm` (L211), `Glm5NextTextHyperConnection` (L220), `Glm5NextTextHyperHead` (L331), `Glm5NextTextForgetGate` (L338), `Glm5NextTextRMSNormGated` (L373), `apply_mask_to_padding_states` (L395), `causal_conv1d_update` (L408) … 12 more top-level declarations. |
| [`src/transformers/models/glm5_next/modular_glm5_next.py`#L99](../../../../OSS/transformers/src/transformers/models/glm5_next/modular_glm5_next.py#L99) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Glm5NextTextConfig` (L99), `Glm5NextVisionConfig` (L254), `Glm5NextConfig` (L271), `Glm5NextTextRMSNorm` (L317), `Glm5NextTextMLP` (L321), `Glm5NextTextExperts` (L335), `Glm5NextTextTopkRouter` (L350), `Glm5NextTextMoE` (L354), `Glm5NextTextHyperConnection` (L364), `Glm5NextTextHyperHead` (L372), `Glm5NextTextForgetGate` (L379), `Glm5NextTextRMSNormGated` (L413) … 12 more top-level declarations. |
| [`src/transformers/models/glm5_next/processing_glm5_next.py`#L33](../../../../OSS/transformers/src/transformers/models/glm5_next/processing_glm5_next.py#L33) | Python implementation/support module; key declarations: Glm5NextProcessor **Declarations:** `Glm5NextProcessor` (L33). |
| [`src/transformers/models/glm5_next/video_processing_glm5_next.py`#L43](../../../../OSS/transformers/src/transformers/models/glm5_next/video_processing_glm5_next.py#L43) | patch_size (`int`, *optional*, defaults to 14):
    The spacial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Glm5NextVideoProcessorInitKwargs, smart_resize, Glm5NextVideoProcessor **Declarations:** `Glm5NextVideoProcessorInitKwargs` (L43), `smart_resize` (L74), `Glm5NextVideoProcessor` (L139). |
| [`tests/models/glm5_next/__init__.py`](../../../../OSS/transformers/tests/models/glm5_next/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm5_next/test_image_processing_glm5_next.py`#L35](../../../../OSS/transformers/tests/models/glm5_next/test_image_processing_glm5_next.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm5NextImageProcessingTester` (L35), `Glm5NextImageProcessingTest` (L107). |
| [`tests/models/glm5_next/test_modeling_glm5_next.py`#L48](../../../../OSS/transformers/tests/models/glm5_next/test_modeling_glm5_next.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm5NextVisionText2TextModelTester` (L48), `Glm5NextModelTest` (L144), `Glm5NextIntegrationTest` (L423). |
| [`tests/models/glm5_next/test_processing_glm5_next.py`#L37](../../../../OSS/transformers/tests/models/glm5_next/test_processing_glm5_next.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_image` (L37), `_image_block` (L42), `_with_images` (L47), `_assistant_calls` (L57), `_tool_result` (L65), `Glm5NextProcessorTest` (L84). |
| [`tests/models/glm5_next/test_video_processing_glm5_next.py`#L33](../../../../OSS/transformers/tests/models/glm5_next/test_video_processing_glm5_next.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm5NextVideoProcessingTester` (L33), `Glm5NextVideoProcessingTest` (L165). |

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
