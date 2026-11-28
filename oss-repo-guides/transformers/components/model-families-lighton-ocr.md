# Lighton Ocr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lighton_ocr.md`#L17](../../../../OSS/transformers/docs/source/en/model_doc/lighton_ocr.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the **Headings:** `LightOnOcr` (L17), `Usage` (L28), `LightOnOcrConfig` (L55), `LightOnOcrProcessor` (L59), `LightOnOcrModel` (L64), `LightOnOcrForConditionalGeneration` (L70). |
| [`src/transformers/models/lighton_ocr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lighton_ocr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lighton_ocr/configuration_lighton_ocr.py`#L30](../../../../OSS/transformers/src/transformers/models/lighton_ocr/configuration_lighton_ocr.py#L30) | Example:

```python
>>> from transformers import LightOnOcrConfig, LightOnOcrForConditionalGeneration

>>> # Initializing a LightOnOcr configuration
>>> configuration = LightOnOcrConfig()

>>> # Initializing a model from; key declarations: LightOnOcrConfig **Declarations:** `LightOnOcrConfig` (L30). |
| [`src/transformers/models/lighton_ocr/modeling_lighton_ocr.py`#L47](../../../../OSS/transformers/src/transformers/models/lighton_ocr/modeling_lighton_ocr.py#L47) | Learned merging of spatial_merge_size ** 2 patches; key declarations: LightOnOcrRMSNorm, LightOnOcrPatchMerger, LightOnOcrMultiModalProjector, LightOnOcrModelOutputWithPast, LightOnOcrPreTrainedModel, LightOnOcrModel, LightOnOcrCausalLMOutputWithPast, LightOnOcrForConditionalGeneration **Declarations:** `LightOnOcrRMSNorm` (L47), `LightOnOcrPatchMerger` (L67), `LightOnOcrMultiModalProjector` (L105), `LightOnOcrModelOutputWithPast` (L126), `LightOnOcrPreTrainedModel` (L137), `LightOnOcrModel` (L156), `LightOnOcrCausalLMOutputWithPast` (L259), `LightOnOcrForConditionalGeneration` (L274). |
| [`src/transformers/models/lighton_ocr/modular_lighton_ocr.py`#L44](../../../../OSS/transformers/src/transformers/models/lighton_ocr/modular_lighton_ocr.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LightOnOcrConfig` (L44), `LightOnOcrProcessor` (L113), `LightOnOcrMultiModalProjector` (L196), `LightOnOcrModelOutputWithPast` (L206), `LightOnOcrModel` (L210), `LightOnOcrForConditionalGeneration` (L287). |
| [`src/transformers/models/lighton_ocr/processing_lighton_ocr.py`#L30](../../../../OSS/transformers/src/transformers/models/lighton_ocr/processing_lighton_ocr.py#L30) | Calculate the number of image tokens given the image size and patch size.

Args:
    image_size (`tuple[int, int]`):
        The size of the image as `(height, width)`.
    patch_size (`tuple[int, int]`):
        The pat; key declarations: _num_image_tokens, get_resize_output_image_size, LightOnOcrProcessor **Declarations:** `_num_image_tokens` (L30), `get_resize_output_image_size` (L50), `LightOnOcrProcessor` (L90). |
| [`tests/models/lighton_ocr/__init__.py`#L1](../../../../OSS/transformers/tests/models/lighton_ocr/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lighton_ocr/test_modeling_lighton_ocr.py`#L49](../../../../OSS/transformers/tests/models/lighton_ocr/test_modeling_lighton_ocr.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LightOnOcrVisionText2TextModelTester` (L49), `LightOnOcrForConditionalGenerationModelTest` (L179), `LightOnOcrForConditionalGenerationIntegrationTest` (L405). |
| [`tests/models/lighton_ocr/test_processing_lighton_ocr.py`#L36](../../../../OSS/transformers/tests/models/lighton_ocr/test_processing_lighton_ocr.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LightOnOcrProcessorTest` (L36). |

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
