# Pp Doclayout V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pp_doclayout_v2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/pp_doclayout_v2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PP-DocLayoutV2` (L18), `Overview` (L21), `Model Architecture` (L25), `Usage` (L33), `Single input inference` (L35), `Batched inference` (L87). |
| [`src/transformers/models/pp_doclayout_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pp_doclayout_v2/configuration_pp_doclayout_v2.py`#L30](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v2/configuration_pp_doclayout_v2.py#L30) | has_relative_attention_bias (`bool`, *optional*, defaults to `True`):
    Whether or not to use a relative attention bias in the self-attention mechanism.
has_spatial_attention_bias (`bool`, *optional*, defaults to `True; key declarations: PPDocLayoutV2ReadingOrderConfig, PPDocLayoutV2Config **Declarations:** `PPDocLayoutV2ReadingOrderConfig` (L30), `PPDocLayoutV2Config` (L106). |
| [`src/transformers/models/pp_doclayout_v2/image_processing_pp_doclayout_v2.py`#L34](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v2/image_processing_pp_doclayout_v2.py#L34) | Python implementation/support module; key declarations: PPDocLayoutV2ImageProcessor **Declarations:** `PPDocLayoutV2ImageProcessor` (L34). |
| [`src/transformers/models/pp_doclayout_v2/modeling_pp_doclayout_v2.py`#L54](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v2/modeling_pp_doclayout_v2.py#L54) | PPDocLayoutV2 text embeddings. Same as `RobertaEmbeddings` but with added spatial (layout) embeddings.; key declarations: PPDocLayoutV2GlobalPointer, PPDocLayoutV2PositionRelationEmbedding, eager_attention_forward, PPDocLayoutV2ReadingOrderSelfAttention, PPDocLayoutV2ReadingOrderSelfOutput, PPDocLayoutV2ReadingOrderIntermediate, PPDocLayoutV2ReadingOrderOutput, PPDocLayoutV2ReadingOrderAttention **Declarations:** `PPDocLayoutV2GlobalPointer` (L54), `PPDocLayoutV2PositionRelationEmbedding` (L74), `eager_attention_forward` (L140), `PPDocLayoutV2ReadingOrderSelfAttention` (L172), `PPDocLayoutV2ReadingOrderSelfOutput` (L227), `PPDocLayoutV2ReadingOrderIntermediate` (L241), `PPDocLayoutV2ReadingOrderOutput` (L256), `PPDocLayoutV2ReadingOrderAttention` (L270), `PPDocLayoutV2ReadingOrderLayer` (L294), `PPDocLayoutV2ReadingOrderEncoder` (L329), `PPDocLayoutV2TextEmbeddings` (L455), `MultiScaleDeformableAttention` (L572) … 12 more top-level declarations. |
| [`src/transformers/models/pp_doclayout_v2/modular_pp_doclayout_v2.py`#L61](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v2/modular_pp_doclayout_v2.py#L61) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PPDocLayoutV2ReadingOrderConfig` (L61), `PPDocLayoutV2Config` (L137), `PPDocLayoutV2ImageProcessor` (L291), `PPDocLayoutV2GlobalPointer` (L370), `PPDocLayoutV2PositionRelationEmbedding` (L376), `PPDocLayoutV2ReadingOrderSelfAttention` (L442), `PPDocLayoutV2ReadingOrderSelfOutput` (L446), `PPDocLayoutV2ReadingOrderIntermediate` (L459), `PPDocLayoutV2ReadingOrderOutput` (L463), `PPDocLayoutV2ReadingOrderAttention` (L476), `PPDocLayoutV2ReadingOrderLayer` (L483), `PPDocLayoutV2ReadingOrderEncoder` (L491) … 8 more top-level declarations. |
| [`tests/models/pp_doclayout_v2/__init__.py`](../../../../OSS/transformers/tests/models/pp_doclayout_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pp_doclayout_v2/test_image_processing_pp_doclayout_v2.py`#L22](../../../../OSS/transformers/tests/models/pp_doclayout_v2/test_image_processing_pp_doclayout_v2.py#L22) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPDocLayoutV2ImageProcessingTester` (L22), `PPDocLayoutV2ImageProcessingTest` (L32). |
| [`tests/models/pp_doclayout_v2/test_modeling_pp_doclayout_v2.py`#L50](../../../../OSS/transformers/tests/models/pp_doclayout_v2/test_modeling_pp_doclayout_v2.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPDocLayoutV2ModelTester` (L50), `PPDocLayoutV2ModelTest` (L310), `PPDocLayoutV2ModelIntegrationTest` (L577). |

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
