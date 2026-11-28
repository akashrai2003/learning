# Roc Bert model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/roc_bert.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/roc_bert.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `RoCBert` (L19), `RoCBertConfig` (L79), `RoCBertTokenizer` (L84), `RoCBertModel` (L92), `RoCBertForPreTraining` (L97), `RoCBertForCausalLM` (L102). |
| [`src/transformers/models/roc_bert/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/roc_bert/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/roc_bert/configuration_roc_bert.py`#L24](../../../../OSS/transformers/src/transformers/models/roc_bert/configuration_roc_bert.py#L24) | RoCBert model configuration; key declarations: RoCBertConfig **Declarations:** `RoCBertConfig` (L24). |
| [`src/transformers/models/roc_bert/modeling_roc_bert.py`#L51](../../../../OSS/transformers/src/transformers/models/roc_bert/modeling_roc_bert.py#L51) | PyTorch RoCBert model.; key declarations: RoCBertEmbeddings, eager_attention_forward, RoCBertSelfAttention, RoCBertCrossAttention, RoCBertSelfOutput, RoCBertAttention, RoCBertIntermediate, RoCBertOutput **Declarations:** `RoCBertEmbeddings` (L51), `eager_attention_forward` (L175), `RoCBertSelfAttention` (L204), `RoCBertCrossAttention` (L273), `RoCBertSelfOutput` (L349), `RoCBertAttention` (L364), `RoCBertIntermediate` (L395), `RoCBertOutput` (L411), `RoCBertLayer` (L426), `RoCBertEncoder` (L493), `RoCBertPooler` (L527), `RoCBertPredictionHeadTransform` (L543) … 11 more top-level declarations. |
| [`src/transformers/models/roc_bert/tokenization_roc_bert.py`#L49](../../../../OSS/transformers/src/transformers/models/roc_bert/tokenization_roc_bert.py#L49) | Tokenization classes for RoCBert.; key declarations: load_vocab, whitespace_tokenize, RoCBertTokenizer, RoCBertBasicTokenizer, RoCBertWordpieceTokenizer **Declarations:** `load_vocab` (L49), `whitespace_tokenize` (L60), `RoCBertTokenizer` (L69), `RoCBertBasicTokenizer` (L1101), `RoCBertWordpieceTokenizer` (L1262). |
| [`tests/models/roc_bert/__init__.py`](../../../../OSS/transformers/tests/models/roc_bert/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/roc_bert/test_modeling_roc_bert.py`#L44](../../../../OSS/transformers/tests/models/roc_bert/test_modeling_roc_bert.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RoCBertModelTester` (L44), `RoCBertModelTest` (L509), `RoCBertModelIntegrationTest` (L691). |
| [`tests/models/roc_bert/test_tokenization_roc_bert.py`#L35](../../../../OSS/transformers/tests/models/roc_bert/test_tokenization_roc_bert.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BertTokenizationTest` (L35). |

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
