# Lfm2 Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lfm2_vl.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/lfm2_vl.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LFM2-VL` (L19), `Overview` (L21), `Architecture` (L25), `Example` (L34), `Load model and processor` (L43), `Load image and create conversation` (L52). |
| [`src/transformers/models/lfm2_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lfm2_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lfm2_vl/configuration_lfm2_vl.py`#L25](../../../../OSS/transformers/src/transformers/models/lfm2_vl/configuration_lfm2_vl.py#L25) | PyTorch LFM2-VL model.; key declarations: Lfm2VlConfig **Declarations:** `Lfm2VlConfig` (L25). |
| [`src/transformers/models/lfm2_vl/image_processing_lfm2_vl.py`#L40](../../../../OSS/transformers/src/transformers/models/lfm2_vl/image_processing_lfm2_vl.py#L40) | Returns the closest integer to 'number' that is divisible by 'factor'.; key declarations: round_by_factor, find_closest_aspect_ratio, get_image_size_for_max_num_patches, convert_image_to_patches, pad_along_first_dim, Lfm2VlImageProcessorKwargs, Lfm2VlImageProcessor **Declarations:** `round_by_factor` (L40), `find_closest_aspect_ratio` (L45), `get_image_size_for_max_num_patches` (L87), `convert_image_to_patches` (L134), `pad_along_first_dim` (L150), `Lfm2VlImageProcessorKwargs` (L166), `Lfm2VlImageProcessor` (L218). |
| [`src/transformers/models/lfm2_vl/modeling_lfm2_vl.py`#L45](../../../../OSS/transformers/src/transformers/models/lfm2_vl/modeling_lfm2_vl.py#L45) | Python implementation/support module; key declarations: Lfm2VlMultiModalProjector, Lfm2VlPreTrainedModel, Lfm2VlCausalLMOutputWithPast, Lfm2VlModelOutputWithPast, Lfm2VlModel, Lfm2VlForConditionalGeneration **Declarations:** `Lfm2VlMultiModalProjector` (L45), `Lfm2VlPreTrainedModel` (L85), `Lfm2VlCausalLMOutputWithPast` (L100), `Lfm2VlModelOutputWithPast` (L112), `Lfm2VlModel` (L127), `Lfm2VlForConditionalGeneration` (L283). |
| [`src/transformers/models/lfm2_vl/modular_lfm2_vl.py`#L39](../../../../OSS/transformers/src/transformers/models/lfm2_vl/modular_lfm2_vl.py#L39) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Lfm2VlMultiModalProjector` (L39), `Lfm2VlPreTrainedModel` (L78), `Lfm2VlCausalLMOutputWithPast` (L83), `Lfm2VlModelOutputWithPast` (L87), `Lfm2VlModel` (L91), `Lfm2VlForConditionalGeneration` (L237). |
| [`src/transformers/models/lfm2_vl/processing_lfm2_vl.py`#L33](../../../../OSS/transformers/src/transformers/models/lfm2_vl/processing_lfm2_vl.py#L33) | use_image_special_tokens (`bool`, *optional*, defaults to `True`):
    Deprecated, use [`Lfm2VlProcessorKwargs.use_image_special_tokens`] instead.
    Whether to use special image tokens (`<\\|image_start\\|>` and `<\\|image_e; key declarations: DeprecatedLfm2VlTextKwargs, Lfm2VlProcessorKwargs, Lfm2VlProcessor **Declarations:** `DeprecatedLfm2VlTextKwargs` (L33), `Lfm2VlProcessorKwargs` (L45), `Lfm2VlProcessor` (L58). |
| [`tests/models/lfm2_vl/__init__.py`](../../../../OSS/transformers/tests/models/lfm2_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lfm2_vl/test_image_processing_lfm2_vl.py`#L39](../../../../OSS/transformers/tests/models/lfm2_vl/test_image_processing_lfm2_vl.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Lfm2VlImageProcessingTester` (L39), `Lfm2VlImageProcessingTest` (L66). |
| [`tests/models/lfm2_vl/test_modeling_lfm2_vl.py`#L46](../../../../OSS/transformers/tests/models/lfm2_vl/test_modeling_lfm2_vl.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Lfm2VlModelTester` (L46), `Lfm2VlModelTest` (L136), `Lfm2VlForConditionalGenerationIntegrationTest` (L192), `Lfm2_5VlForConditionalGenerationIntegrationTest` (L293). |
| [`tests/models/lfm2_vl/test_processing_lfm2_vl.py`#L36](../../../../OSS/transformers/tests/models/lfm2_vl/test_processing_lfm2_vl.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Lfm2VlProcessorTest` (L36). |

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
