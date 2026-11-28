# Mgp Str model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mgp-str.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/mgp-str.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MGP-STR` (L18), `Overview` (L21), `Inference example` (L37), `load a synthetic scene-text image` (L59), `MgpstrConfig` (L69), `MgpstrTokenizer` (L73). |
| [`src/transformers/models/mgp_str/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mgp_str/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mgp_str/configuration_mgp_str.py`#L24](../../../../OSS/transformers/src/transformers/models/mgp_str/configuration_mgp_str.py#L24) | MGP-STR model configuration; key declarations: MgpstrConfig **Declarations:** `MgpstrConfig` (L24). |
| [`src/transformers/models/mgp_str/modeling_mgp_str.py`#L36](../../../../OSS/transformers/src/transformers/models/mgp_str/modeling_mgp_str.py#L36) | PyTorch MGP-STR model.; key declarations: MgpstrModelOutput, MgpstrEmbeddings, MgpstrMlp, MgpstrAttention, MgpStrDropPath, MgpstrLayer, MgpstrEncoder, MgpstrA3Module **Declarations:** `MgpstrModelOutput` (L36), `MgpstrEmbeddings` (L59), `MgpstrMlp` (L105), `MgpstrAttention` (L125), `MgpStrDropPath` (L157), `MgpstrLayer` (L181), `MgpstrEncoder` (L207), `MgpstrA3Module` (L243), `MgpstrPreTrainedModel` (L272), `MgpstrModel` (L291), `MgpstrForSceneTextRecognition` (L346). |
| [`src/transformers/models/mgp_str/processing_mgp_str.py`#L29](../../../../OSS/transformers/src/transformers/models/mgp_str/processing_mgp_str.py#L29) | Processor class for MGP-STR.; key declarations: DecodeType, MgpstrProcessor **Declarations:** `DecodeType` (L29), `MgpstrProcessor` (L40). |
| [`src/transformers/models/mgp_str/tokenization_mgp_str.py`#L28](../../../../OSS/transformers/src/transformers/models/mgp_str/tokenization_mgp_str.py#L28) | Tokenization classes for MGT-STR CHAR.; key declarations: MgpstrTokenizer **Declarations:** `MgpstrTokenizer` (L28). |
| [`tests/models/mgp_str/__init__.py`](../../../../OSS/transformers/tests/models/mgp_str/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mgp_str/test_modeling_mgp_str.py`#L42](../../../../OSS/transformers/tests/models/mgp_str/test_modeling_mgp_str.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MgpstrModelTester` (L42), `MgpstrModelTest` (L118), `prepare_img` (L210), `MgpstrModelIntegrationTest` (L218). |
| [`tests/models/mgp_str/test_processing_mgp_str.py`#L37](../../../../OSS/transformers/tests/models/mgp_str/test_processing_mgp_str.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MgpstrProcessorTest` (L37). |
| [`tests/models/mgp_str/test_tokenization_mgp_str.py`#L28](../../../../OSS/transformers/tests/models/mgp_str/test_tokenization_mgp_str.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MgpstrTokenizationTest` (L28). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
