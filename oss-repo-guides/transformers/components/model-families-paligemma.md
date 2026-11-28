# Paligemma model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/paligemma.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/paligemma.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PaliGemma` (L24), `pip install torchao` (L91), `Notes` (L131), `PaliGemmaConfig` (L169), `PaliGemmaProcessor` (L173), `PaliGemmaModel` (L178). |
| [`src/transformers/models/paligemma/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/paligemma/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/paligemma/configuration_paligemma.py`#L24](../../../../OSS/transformers/src/transformers/models/paligemma/configuration_paligemma.py#L24) | PaliGemmamodel configuration; key declarations: PaliGemmaConfig **Declarations:** `PaliGemmaConfig` (L24). |
| [`src/transformers/models/paligemma/convert_paligemma2_weights_to_hf.py`#L80](../../../../OSS/transformers/src/transformers/models/paligemma/convert_paligemma2_weights_to_hf.py#L80) | Convert PaliGemma2 checkpoints from the original repository.; key declarations: get_paligemma2_config, slice_state_dict, flatten_nested_dict, convert_paligemma2_checkpoint **Declarations:** `get_paligemma2_config` (L80), `slice_state_dict` (L134), `flatten_nested_dict` (L281), `convert_paligemma2_checkpoint` (L301). |
| [`src/transformers/models/paligemma/convert_paligemma_weights_to_hf.py`#L45](../../../../OSS/transformers/src/transformers/models/paligemma/convert_paligemma_weights_to_hf.py#L45) | Convert PaliGemma checkpoints from the original repository.; key declarations: get_paligemma_config, slice_state_dict, flatten_nested_dict, convert_paligemma_checkpoint **Declarations:** `get_paligemma_config` (L45), `slice_state_dict` (L91), `flatten_nested_dict` (L205), `convert_paligemma_checkpoint` (L220). |
| [`src/transformers/models/paligemma/modeling_paligemma.py`#L52](../../../../OSS/transformers/src/transformers/models/paligemma/modeling_paligemma.py#L52) | PyTorch PaliGemmamodel.; key declarations: PaliGemmaModelOutputWithPast, PaliGemmaCausalLMOutputWithPast, PaliGemmaMultiModalProjector, PaliGemmaPreTrainedModel, PaliGemmaModel, PaliGemmaForConditionalGeneration **Declarations:** `PaliGemmaModelOutputWithPast` (L52), `PaliGemmaCausalLMOutputWithPast` (L64), `PaliGemmaMultiModalProjector` (L74), `PaliGemmaPreTrainedModel` (L86), `PaliGemmaModel` (L104), `PaliGemmaForConditionalGeneration` (L271). |
| [`src/transformers/models/paligemma/processing_paligemma.py`#L40](../../../../OSS/transformers/src/transformers/models/paligemma/processing_paligemma.py#L40) | Processor class for PaliGemma.; key declarations: DeprecatedPaliGemmaTextKwargs, DeprecatedPaliGemmaProcessorKwargs, PaliGemmaProcessor **Declarations:** `DeprecatedPaliGemmaTextKwargs` (L40), `DeprecatedPaliGemmaProcessorKwargs` (L51), `PaliGemmaProcessor` (L56). |
| [`tests/models/paligemma/__init__.py`](../../../../OSS/transformers/tests/models/paligemma/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/paligemma/test_modeling_paligemma.py`#L47](../../../../OSS/transformers/tests/models/paligemma/test_modeling_paligemma.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PaliGemmaVisionText2TextModelTester` (L47), `PaliGemmaForConditionalGenerationModelTest` (L172), `PaliGemmaForConditionalGenerationIntegrationTest` (L329). |
| [`tests/models/paligemma/test_processing_paligemma.py`#L27](../../../../OSS/transformers/tests/models/paligemma/test_processing_paligemma.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PaliGemmaProcessorTest` (L27). |
| [`tests/models/paligemma2/__init__.py`](../../../../OSS/transformers/tests/models/paligemma2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/paligemma2/test_modeling_paligemma2.py`#L40](../../../../OSS/transformers/tests/models/paligemma2/test_modeling_paligemma2.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PaliGemma2VisionText2TextModelTester` (L40), `PaliGemma2ForConditionalGenerationModelTest` (L167). |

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

**Coverage note:** these 12 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
