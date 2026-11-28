# Glm46V model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm46v.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/glm46v.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `GLM-4.6V` (L21), `Overview` (L23), `Support Model` (L44), `Glm46VConfig` (L53), `Glm46VImageProcessor` (L57), `Glm46VVideoProcessor` (L62). |
| [`src/transformers/models/glm46v/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm46v/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm46v/configuration_glm46v.py`#L30](../../../../OSS/transformers/src/transformers/models/glm46v/configuration_glm46v.py#L30) | image_start_token_id (`int`, *optional*, defaults to 151339):
    The image start token index to encode the start of image.
image_end_token_id (`int`, *optional*, defaults to 151340):
    The image end token index to enc; key declarations: Glm46VConfig **Declarations:** `Glm46VConfig` (L30). |
| [`src/transformers/models/glm46v/image_processing_glm46v.py`#L34](../../../../OSS/transformers/src/transformers/models/glm46v/image_processing_glm46v.py#L34) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Glm46VImageProcessorKwargs, smart_resize, Glm46VImageProcessor **Declarations:** `Glm46VImageProcessorKwargs` (L34), `smart_resize` (L49), `Glm46VImageProcessor` (L86). |
| [`src/transformers/models/glm46v/image_processing_pil_glm46v.py`#L32](../../../../OSS/transformers/src/transformers/models/glm46v/image_processing_pil_glm46v.py#L32) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Glm46VImageProcessorKwargs, smart_resize, Glm46VImageProcessorPil **Declarations:** `Glm46VImageProcessorKwargs` (L32), `smart_resize` (L47), `Glm46VImageProcessorPil` (L84). |
| [`src/transformers/models/glm46v/modeling_glm46v.py`#L49](../../../../OSS/transformers/src/transformers/models/glm46v/modeling_glm46v.py#L49) | Python implementation/support module; key declarations: Glm46VPreTrainedModel, Glm46VModel, Glm46VForConditionalGeneration **Declarations:** `Glm46VPreTrainedModel` (L49), `Glm46VModel` (L64), `Glm46VForConditionalGeneration` (L433). |
| [`src/transformers/models/glm46v/modular_glm46v.py`#L33](../../../../OSS/transformers/src/transformers/models/glm46v/modular_glm46v.py#L33) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Glm46VConfig` (L33), `Glm46VPreTrainedModel` (L74), `Glm46VModel` (L79), `Glm46VForConditionalGeneration` (L88), `Glm46VProcessor` (L92), `Glm46VImageProcessorPil` (L97), `Glm46VImageProcessor` (L101), `Glm46VVideoProcessor` (L105). |
| [`src/transformers/models/glm46v/processing_glm46v.py`#L32](../../../../OSS/transformers/src/transformers/models/glm46v/processing_glm46v.py#L32) | Python implementation/support module; key declarations: Glm46VProcessor **Declarations:** `Glm46VProcessor` (L32). |
| [`src/transformers/models/glm46v/video_processing_glm46v.py`#L35](../../../../OSS/transformers/src/transformers/models/glm46v/video_processing_glm46v.py#L35) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: Glm46VVideoProcessorInitKwargs, smart_resize, Glm46VVideoProcessor **Declarations:** `Glm46VVideoProcessorInitKwargs` (L35), `smart_resize` (L56), `Glm46VVideoProcessor` (L93). |
| [`tests/models/glm46v/__init__.py`](../../../../OSS/transformers/tests/models/glm46v/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm46v/test_modeling_glm46v.py`#L50](../../../../OSS/transformers/tests/models/glm46v/test_modeling_glm46v.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm46VVisionText2TextModelTester` (L50), `Glm46VModelTest` (L178), `Glm46VIntegrationTest` (L201). |
| [`tests/models/glm46v/test_processing_glm46v.py`#L31](../../../../OSS/transformers/tests/models/glm46v/test_processing_glm46v.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm46VProcessorTest` (L31). |
| [`tests/models/glm46v/test_video_processing_glm46v.py`#L35](../../../../OSS/transformers/tests/models/glm46v/test_video_processing_glm46v.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Glm46VVideoProcessingTester` (L35), `Glm46VVideoProcessingTest` (L153). |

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
