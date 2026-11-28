# Mm Grounding Dino model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mm-grounding-dino.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/mm-grounding-dino.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MM Grounding DINO` (L19), `Prepare processor and model` (L42), `Prepare inputs` (L47), `Run inference` (L53), `Postprocess outputs` (L57), `Retrieve the first image result` (L64). |
| [`src/transformers/models/mm_grounding_dino/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mm_grounding_dino/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mm_grounding_dino/configuration_mm_grounding_dino.py`#L29](../../../../OSS/transformers/src/transformers/models/mm_grounding_dino/configuration_mm_grounding_dino.py#L29) | num_queries (`int`, *optional*, defaults to 900):
    Number of object queries, i.e. detection slots. This is the maximal number of objects
    [`MMGroundingDinoModel`] can detect in a single image.
auxiliary_loss (`bool; key declarations: MMGroundingDinoConfig **Declarations:** `MMGroundingDinoConfig` (L29). |
| [`src/transformers/models/mm_grounding_dino/convert_mm_grounding_dino_to_hf.py`#L241](../../../../OSS/transformers/src/transformers/models/mm_grounding_dino/convert_mm_grounding_dino_to_hf.py#L241) | Preprocesses old state dict to enable 1-1 mapping:
    - split qkv projections in Swin backbone
    - reorder reduction and norm parameters in Swin backbone
    - shift output norm indices in Swin backbone
    - shift ou; key declarations: get_mm_grounding_dino_config, get_mm_grounding_dino_processor, correct_unfold_reduction_order, correct_unfold_norm_order, preprocess_old_state, convert_old_keys_to_new_keys, convert_mm_to_hf_state, prepare_test_inputs **Declarations:** `get_mm_grounding_dino_config` (L241), `get_mm_grounding_dino_processor` (L288), `correct_unfold_reduction_order` (L296), `correct_unfold_norm_order` (L305), `preprocess_old_state` (L313), `convert_old_keys_to_new_keys` (L391), `convert_mm_to_hf_state` (L409), `prepare_test_inputs` (L422), `convert_mm_grounding_dino_checkpoint` (L431), `parse_args` (L481). |
| [`src/transformers/models/mm_grounding_dino/modeling_mm_grounding_dino.py`#L40](../../../../OSS/transformers/src/transformers/models/mm_grounding_dino/modeling_mm_grounding_dino.py#L40) | This module learns positional embeddings up to a fixed maximum size.; key declarations: MMGroundingDinoContrastiveEmbedding, MultiScaleDeformableAttention, MMGroundingDinoLearnedPositionEmbedding, MMGroundingDinoMultiscaleDeformableAttention, MMGroundingDinoBiMultiHeadAttention, MMGroundingDinoDropPath, MMGroundingDinoFusionLayer, MMGroundingDinoPreTrainedModel **Declarations:** `MMGroundingDinoContrastiveEmbedding` (L40), `MultiScaleDeformableAttention` (L65), `MMGroundingDinoLearnedPositionEmbedding` (L119), `MMGroundingDinoMultiscaleDeformableAttention` (L144), `MMGroundingDinoBiMultiHeadAttention` (L251), `MMGroundingDinoDropPath` (L402), `MMGroundingDinoFusionLayer` (L426), `MMGroundingDinoPreTrainedModel` (L494), `MMGroundingDinoFrozenBatchNorm2d` (L562), `replace_batch_norm` (L601), `MMGroundingDinoConvEncoder` (L625), `MMGroundingDinoConvModel` (L664) … 12 more top-level declarations. |
| [`src/transformers/models/mm_grounding_dino/modular_mm_grounding_dino.py`#L46](../../../../OSS/transformers/src/transformers/models/mm_grounding_dino/modular_mm_grounding_dino.py#L46) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MMGroundingDinoConfig` (L46), `MMGroundingDinoContrastiveEmbedding` (L155), `MMGroundingDinoPreTrainedModel` (L178), `MMGroundingDinoConvEncoder` (L185), `MMGroundingDinoConvModel` (L189), `MMGroundingDinoEncoder` (L193), `MMGroundingDinoDecoder` (L197), `MMGroundingDinoModel` (L201), `MMGroundingDinoMLPPredictionHead` (L257), `MMGroundingDinoForObjectDetection` (L261). |
| [`tests/models/mm_grounding_dino/__init__.py`](../../../../OSS/transformers/tests/models/mm_grounding_dino/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mm_grounding_dino/test_modeling_mm_grounding_dino.py`#L64](../../../../OSS/transformers/tests/models/mm_grounding_dino/test_modeling_mm_grounding_dino.py#L64) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.grounding_dino.test_modeling_grounding_dino.generate_fake_bounding_boxes`. **Declarations:** `generate_fake_bounding_boxes` (L64), `MMGroundingDinoModelTester` (L98), `MMGroundingDinoModelTest` (L253), `prepare_img` (L652), `prepare_text` (L657), `MMGroundingDinoModelIntegrationTests` (L665). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
