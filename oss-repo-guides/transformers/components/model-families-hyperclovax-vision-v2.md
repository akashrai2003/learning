# Hyperclovax Vision V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/hyperclovax_vision_v2.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/hyperclovax_vision_v2.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `HyperCLOVAX Vision V2` (L25), `Notes` (L146), `HyperCLOVAXVisionV2Config` (L220), `HyperCLOVAXVisionV2Processor` (L224), `HyperCLOVAXVisionV2Model` (L228), `HyperCLOVAXVisionV2ForConditionalGeneration` (L235). |
| [`src/transformers/models/hyperclovax_vision_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/hyperclovax_vision_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/hyperclovax_vision_v2/configuration_hyperclovax_vision_v2.py`#L29](../../../../OSS/transformers/src/transformers/models/hyperclovax_vision_v2/configuration_hyperclovax_vision_v2.py#L29) | ```python
>>> from transformers import HyperCLOVAXVisionV2Config, HyperCLOVAXVisionV2ForConditionalGeneration

>>> # Initializing a HyperCLOVAX Vision V2 configuration with defaults
>>> configuration = HyperCLOVAXVisionV; key declarations: HyperCLOVAXVisionV2Config **Declarations:** `HyperCLOVAXVisionV2Config` (L29). |
| [`src/transformers/models/hyperclovax_vision_v2/modeling_hyperclovax_vision_v2.py`#L41](../../../../OSS/transformers/src/transformers/models/hyperclovax_vision_v2/modeling_hyperclovax_vision_v2.py#L41) | Main EXAONE 4.5 conditional generation class.

Note: Unlike Qwen2VL, the EXAONE 4.5 vision encoder uses 2D rotary positional embeddings (2D-RoPE)
and adopts a Grouped Query Attention (GQA) structure throughout the multim; key declarations: HyperCLOVAXVisionV2PreTrainedModel, HyperCLOVAXVisionV2Model, HyperCLOVAXVisionV2ForConditionalGeneration **Declarations:** `HyperCLOVAXVisionV2PreTrainedModel` (L41), `HyperCLOVAXVisionV2Model` (L56), `HyperCLOVAXVisionV2ForConditionalGeneration` (L231). |
| [`src/transformers/models/hyperclovax_vision_v2/modular_hyperclovax_vision_v2.py`#L46](../../../../OSS/transformers/src/transformers/models/hyperclovax_vision_v2/modular_hyperclovax_vision_v2.py#L46) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HyperCLOVAXVisionV2Config` (L46), `HyperCLOVAXVisionV2PreTrainedModel` (L87), `HyperCLOVAXVisionV2Model` (L93), `HyperCLOVAXVisionV2ForConditionalGeneration` (L218), `HyperCLOVAXVisionV2Processor` (L320). |
| [`src/transformers/models/hyperclovax_vision_v2/processing_hyperclovax_vision_v2.py`#L30](../../../../OSS/transformers/src/transformers/models/hyperclovax_vision_v2/processing_hyperclovax_vision_v2.py#L30) | Python implementation/support module; key declarations: HyperCLOVAXVisionV2Processor **Declarations:** `HyperCLOVAXVisionV2Processor` (L30). |
| [`tests/models/hyperclovax_vision_v2/__init__.py`](../../../../OSS/transformers/tests/models/hyperclovax_vision_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/hyperclovax_vision_v2/test_modeling_hyperclovax_vision_v2.py`#L44](../../../../OSS/transformers/tests/models/hyperclovax_vision_v2/test_modeling_hyperclovax_vision_v2.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HCXVisionV2VisionText2TextModelTester` (L44), `HyperCLOVAXVisionV2ModelTest` (L79), `HyperCLOVAXVisionV2IntegrationTest` (L143), `HyperCLOVAXVisionV2TinyModelIntegrationTest` (L258). |
| [`tests/models/hyperclovax_vision_v2/test_processing_hyperclovax_vision_v2.py`#L33](../../../../OSS/transformers/tests/models/hyperclovax_vision_v2/test_processing_hyperclovax_vision_v2.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HyperCLOVAXVisionV2ProcessorTest` (L33), `HyperCLOVAXVisionV2ProcessorIntegrationTest` (L54). |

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
