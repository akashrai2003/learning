# Mistral3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mistral3.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/mistral3.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Mistral 3` (L24), `Notes` (L106), `Mistral3Config` (L233), `MistralCommonBackend` (L237), `Mistral3Model` (L241), `Mistral3ForConditionalGeneration` (L245). |
| [`src/transformers/models/mistral3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mistral3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mistral3/configuration_mistral3.py`#L26](../../../../OSS/transformers/src/transformers/models/mistral3/configuration_mistral3.py#L26) | Example:

```python
>>> from transformers import Mistral3ForConditionalGeneration, Mistral3Config, PixtralVisionConfig, MistralConfig

>>> # Initializing a Pixtral-vision config
>>> vision_config = PixtralVisionConfig()
; key declarations: Mistral3Config **Declarations:** `Mistral3Config` (L26). |
| [`src/transformers/models/mistral3/convert_mistral3_weights_to_hf.py`#L63](../../../../OSS/transformers/src/transformers/models/mistral3/convert_mistral3_weights_to_hf.py#L63) | Map of a key of the original state dict to the equivalent key in HF format; key declarations: map_old_key_to_new, read_json, permute_for_rope, convert_state_dict, convert_config, convert_and_write_model, convert_and_write_processor, main **Declarations:** `map_old_key_to_new` (L63), `read_json` (L74), `permute_for_rope` (L79), `convert_state_dict` (L87), `convert_config` (L118), `convert_and_write_model` (L171), `convert_and_write_processor` (L191), `main` (L217). |
| [`src/transformers/models/mistral3/modeling_mistral3.py`#L50](../../../../OSS/transformers/src/transformers/models/mistral3/modeling_mistral3.py#L50) | Model family source; read the linked implementation and follow its callers and tests. |
| [`src/transformers/models/mistral3/modular_mistral3.py`#L42](../../../../OSS/transformers/src/transformers/models/mistral3/modular_mistral3.py#L42) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Mistral3RMSNorm` (L42), `Mistral3PatchMerger` (L46), `Mistral3MultiModalProjector` (L84), `Mistral3CausalLMOutputWithPast` (L112), `Mistral3ModelOutputWithPast` (L116), `Mistral3PreTrainedModel` (L120), `Mistral3Model` (L124), `Mistral3ForConditionalGeneration` (L217). |
| [`tests/models/mistral3/__init__.py`](../../../../OSS/transformers/tests/models/mistral3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mistral3/test_modeling_mistral3.py`#L53](../../../../OSS/transformers/tests/models/mistral3/test_modeling_mistral3.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Mistral3VisionText2TextModelTester` (L53), `Mistral3ModelTest` (L159), `Mistral3IntegrationTest` (L240). |
| [`tests/models/mistral3/test_processing_mistral3.py`#L31](../../../../OSS/transformers/tests/models/mistral3/test_processing_mistral3.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Mistral3ProcessorTest` (L31). |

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
