# Pp Chart2Table model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pp_chart2table.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/pp_chart2table.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PP-Chart2Table` (L18), `Overview` (L21), `Model Architecture` (L25), `Usage` (L29), `Single input inference` (L31), `PPChart2TableProcessor uses hardcoded "Chart to table" instruction internally via chat template` (L44). |
| [`src/transformers/models/pp_chart2table/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pp_chart2table/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pp_chart2table/configuration_pp_chart2table.py`#L30](../../../../OSS/transformers/src/transformers/models/pp_chart2table/configuration_pp_chart2table.py#L30) | output_channels (`int`, *optional*, defaults to 256):
    Dimensionality of the output channels in the Patch Encoder.
use_abs_pos (`bool`, *optional*, defaults to `True`):
    Whether to use absolute position embedding.
; key declarations: PPChart2TableVisionConfig, PPChart2TableConfig **Declarations:** `PPChart2TableVisionConfig` (L30), `PPChart2TableConfig` (L70). |
| [`src/transformers/models/pp_chart2table/image_processing_pil_pp_chart2table.py`#L26](../../../../OSS/transformers/src/transformers/models/pp_chart2table/image_processing_pil_pp_chart2table.py#L26) | Python implementation/support module; key declarations: PPChart2TableImageProcessorPil **Declarations:** `PPChart2TableImageProcessorPil` (L26). |
| [`src/transformers/models/pp_chart2table/image_processing_pp_chart2table.py`#L26](../../../../OSS/transformers/src/transformers/models/pp_chart2table/image_processing_pp_chart2table.py#L26) | Python implementation/support module; key declarations: PPChart2TableImageProcessor **Declarations:** `PPChart2TableImageProcessor` (L26). |
| [`src/transformers/models/pp_chart2table/modular_pp_chart2table.py`#L31](../../../../OSS/transformers/src/transformers/models/pp_chart2table/modular_pp_chart2table.py#L31) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PPChart2TableConfig` (L31), `PPChart2TableImageProcessor` (L52), `PPChart2TableImageProcessorPil` (L63), `PPChart2TableProcessor` (L74). |
| [`src/transformers/models/pp_chart2table/processing_pp_chart2table.py`#L30](../../../../OSS/transformers/src/transformers/models/pp_chart2table/processing_pp_chart2table.py#L30) | Python implementation/support module; key declarations: PPChart2TableProcessor **Declarations:** `PPChart2TableProcessor` (L30). |
| [`tests/models/pp_chart2table/__init__.py`](../../../../OSS/transformers/tests/models/pp_chart2table/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pp_chart2table/test_image_processing_pp_chart2table.py`#L23](../../../../OSS/transformers/tests/models/pp_chart2table/test_image_processing_pp_chart2table.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPChart2TableImageProcessingTester` (L23), `PPChart2TableImageProcessingTest` (L33). |
| [`tests/models/pp_chart2table/test_modeling_pp_chart2table.py`#L27](../../../../OSS/transformers/tests/models/pp_chart2table/test_modeling_pp_chart2table.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPChart2TableIntegrationTest` (L27). |
| [`tests/models/pp_chart2table/test_processing_pp_chart2table.py`#L25](../../../../OSS/transformers/tests/models/pp_chart2table/test_processing_pp_chart2table.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPChart2TableProcessorTest` (L25). |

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
