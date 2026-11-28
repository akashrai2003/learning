# Glmga model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glmga.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/glmga.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Glmga` (L22), `Overview` (L24), `Usage examples` (L38), `GlmgaConfig` (L46), `GlmgaImageProcessor` (L50), `GlmgaVideoProcessor` (L54). |
| [`src/transformers/models/glmga/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glmga/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glmga/configuration_glmga.py`#L30](../../../../OSS/transformers/src/transformers/models/glmga/configuration_glmga.py#L30) | image_start_token_id (`int`, *optional*, defaults to 151339):
    The image start token index to encode the start of image.
image_end_token_id (`int`, *optional*, defaults to 151340):
    The image end token index to enc; key declarations: GlmgaConfig **Declarations:** `GlmgaConfig` (L30). |
| [`src/transformers/models/glmga/image_processing_glmga.py`#L34](../../../../OSS/transformers/src/transformers/models/glmga/image_processing_glmga.py#L34) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: GlmgaImageProcessorKwargs, smart_resize, GlmgaImageProcessor **Declarations:** `GlmgaImageProcessorKwargs` (L34), `smart_resize` (L53), `GlmgaImageProcessor` (L90). |
| [`src/transformers/models/glmga/image_processing_pil_glmga.py`#L32](../../../../OSS/transformers/src/transformers/models/glmga/image_processing_pil_glmga.py#L32) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: GlmgaImageProcessorKwargs, smart_resize, GlmgaImageProcessorPil **Declarations:** `GlmgaImageProcessorKwargs` (L32), `smart_resize` (L51), `GlmgaImageProcessorPil` (L88). |
| [`src/transformers/models/glmga/modular_glmga.py`#L43](../../../../OSS/transformers/src/transformers/models/glmga/modular_glmga.py#L43) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GlmgaConfig` (L43), `GlmgaImageProcessorKwargs` (L70), `GlmgaImageProcessor` (L85), `GlmgaImageProcessorPil` (L154), `GlmgaVideoProcessorInitKwargs` (L217), `GlmgaVideoProcessor` (L241). |
| [`src/transformers/models/glmga/video_processing_glmga.py`#L42](../../../../OSS/transformers/src/transformers/models/glmga/video_processing_glmga.py#L42) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: GlmgaVideoProcessorInitKwargs, smart_resize, GlmgaVideoProcessor **Declarations:** `GlmgaVideoProcessorInitKwargs` (L42), `smart_resize` (L66), `GlmgaVideoProcessor` (L103). |
| [`tests/models/glmga/__init__.py`](../../../../OSS/transformers/tests/models/glmga/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glmga/test_video_processing_glmga.py`#L35](../../../../OSS/transformers/tests/models/glmga/test_video_processing_glmga.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GlmgaVideoProcessingTester` (L35), `GlmgaVideoProcessingTest` (L155). |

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
