# Perceiver model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/perceiver.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/perceiver.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Perceiver` (L18), `Overview` (L21), `Resources` (L92), `Perceiver specific outputs` (L104), `PerceiverConfig` (L114), `PerceiverTokenizer` (L118). |
| [`src/transformers/models/perceiver/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/perceiver/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/perceiver/configuration_perceiver.py`#L24](../../../../OSS/transformers/src/transformers/models/perceiver/configuration_perceiver.py#L24) | Perceiver model configuration; key declarations: PerceiverConfig **Declarations:** `PerceiverConfig` (L24). |
| [`src/transformers/models/perceiver/convert_perceiver_haiku_to_pytorch.py`#L50](../../../../OSS/transformers/src/transformers/models/perceiver/convert_perceiver_haiku_to_pytorch.py#L50) | Convert Perceiver checkpoints originally implemented in Haiku.; key declarations: prepare_img, rename_keys, convert_perceiver_checkpoint **Declarations:** `prepare_img` (L50), `rename_keys` (L58), `convert_perceiver_checkpoint` (L267). |
| [`src/transformers/models/perceiver/image_processing_perceiver.py`#L33](../../../../OSS/transformers/src/transformers/models/perceiver/image_processing_perceiver.py#L33) | Image processor class for Perceiver.; key declarations: PerceiverImageProcessor **Declarations:** `PerceiverImageProcessor` (L33). |
| [`src/transformers/models/perceiver/image_processing_pil_perceiver.py`#L31](../../../../OSS/transformers/src/transformers/models/perceiver/image_processing_pil_perceiver.py#L31) | Image processor class for Perceiver.; key declarations: PerceiverImageProcessorPil **Declarations:** `PerceiverImageProcessorPil` (L31). |
| [`src/transformers/models/perceiver/modeling_perceiver.py`#L53](../../../../OSS/transformers/src/transformers/models/perceiver/modeling_perceiver.py#L53) | PyTorch Perceiver model.; key declarations: PerceiverModelOutput, PerceiverDecoderOutput, PerceiverMaskedLMOutput, PerceiverClassifierOutput, PerceiverEmbeddings, PerceiverSelfAttention, PerceiverSelfOutput, PerceiverAttention **Declarations:** `PerceiverModelOutput` (L53), `PerceiverDecoderOutput` (L72), `PerceiverMaskedLMOutput` (L88), `PerceiverClassifierOutput` (L110), `PerceiverEmbeddings` (L125), `PerceiverSelfAttention` (L136), `PerceiverSelfOutput` (L246), `PerceiverAttention` (L256), `PerceiverMLP` (L335), `PerceiverLayer` (L354), `PerceiverEncoder` (L418), `PerceiverPreTrainedModel` (L529) … 12 more top-level declarations. |
| [`src/transformers/models/perceiver/tokenization_perceiver.py`#L23](../../../../OSS/transformers/src/transformers/models/perceiver/tokenization_perceiver.py#L23) | Tokenization class for Perceiver.; key declarations: PerceiverTokenizer **Declarations:** `PerceiverTokenizer` (L23). |
| [`tests/models/perceiver/__init__.py`](../../../../OSS/transformers/tests/models/perceiver/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/perceiver/test_image_processing_perceiver.py`#L34](../../../../OSS/transformers/tests/models/perceiver/test_image_processing_perceiver.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PerceiverImageProcessingTester` (L34), `PerceiverImageProcessingTest` (L51). |
| [`tests/models/perceiver/test_modeling_perceiver.py`#L71](../../../../OSS/transformers/tests/models/perceiver/test_modeling_perceiver.py#L71) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PerceiverModelTester` (L71), `PerceiverModelTest` (L289), `prepare_img` (L838), `prepare_optical_flow_images` (L844), `normalize` (L849), `extract_image_patches` (L853), `PerceiverModelIntegrationTest` (L871). |
| [`tests/models/perceiver/test_tokenization_perceiver.py`#L26](../../../../OSS/transformers/tests/models/perceiver/test_tokenization_perceiver.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PerceiverTokenizationTest` (L26). |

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
