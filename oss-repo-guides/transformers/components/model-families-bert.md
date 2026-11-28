# Bert model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/bert.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/bert.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `BERT` (L24), `Notes` (L85), `BertConfig` (L89), `BertTokenizer` (L94), `BertTokenizerLegacy` (L100), `BertModel` (L104). |
| [`src/transformers/models/bert/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/bert/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/bert/configuration_bert.py`#L25](../../../../OSS/transformers/src/transformers/models/bert/configuration_bert.py#L25) | BERT model configuration; key declarations: BertConfig **Declarations:** `BertConfig` (L25). |
| [`src/transformers/models/bert/convert_bert_original_tf2_checkpoint_to_pytorch.py`#L43](../../../../OSS/transformers/src/transformers/models/bert/convert_bert_original_tf2_checkpoint_to_pytorch.py#L43) | This script can be used to convert a head-less TF2.x Bert model to PyTorch, as published on the official (now
deprecated) GitHub: https://github.com/tensorflow/models/tree/v2.3.0/official/nlp/bert

TF2.x uses different v; key declarations: load_tf2_weights_in_bert, convert_tf2_checkpoint_to_pytorch **Declarations:** `load_tf2_weights_in_bert` (L43), `convert_tf2_checkpoint_to_pytorch` (L213). |
| [`src/transformers/models/bert/convert_bert_original_tf_checkpoint_to_pytorch.py`#L27](../../../../OSS/transformers/src/transformers/models/bert/convert_bert_original_tf_checkpoint_to_pytorch.py#L27) | Convert BERT checkpoint.; key declarations: convert_tf_checkpoint_to_pytorch **Declarations:** `convert_tf_checkpoint_to_pytorch` (L27). |
| [`src/transformers/models/bert/convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py`#L42](../../../../OSS/transformers/src/transformers/models/bert/convert_bert_token_dropping_original_tf2_checkpoint_to_pytorch.py#L42) | This script converts a lm-head checkpoint from the "Token Dropping" implementation into a PyTorch-compatible BERT
model. The official implementation of "Token Dropping" can be found in the TensorFlow Models repository:

; key declarations: convert_checkpoint_to_pytorch **Declarations:** `convert_checkpoint_to_pytorch` (L42). |
| [`src/transformers/models/bert/modeling_bert.py`#L54](../../../../OSS/transformers/src/transformers/models/bert/modeling_bert.py#L54) | PyTorch BERT model.; key declarations: BertEmbeddings, eager_attention_forward, BertSelfAttention, BertCrossAttention, BertSelfOutput, BertAttention, BertIntermediate, BertOutput **Declarations:** `BertEmbeddings` (L54), `eager_attention_forward` (L112), `BertSelfAttention` (L140), `BertCrossAttention` (L208), `BertSelfOutput` (L283), `BertAttention` (L297), `BertIntermediate` (L327), `BertOutput` (L342), `BertLayer` (L356), `BertEncoder` (L422), `BertPooler` (L455), `BertPredictionHeadTransform` (L470) … 12 more top-level declarations. |
| [`src/transformers/models/bert/tokenization_bert.py`#L30](../../../../OSS/transformers/src/transformers/models/bert/tokenization_bert.py#L30) | Tokenization classes for Bert.; key declarations: load_vocab, BertTokenizer **Declarations:** `load_vocab` (L30), `BertTokenizer` (L41). |
| [`src/transformers/models/bert/tokenization_bert_legacy.py`#L29](../../../../OSS/transformers/src/transformers/models/bert/tokenization_bert_legacy.py#L29) | Tokenization classes for Bert.; key declarations: load_vocab, whitespace_tokenize, BertTokenizerLegacy, BasicTokenizer, WordpieceTokenizer **Declarations:** `load_vocab` (L29), `whitespace_tokenize` (L40), `BertTokenizerLegacy` (L49), `BasicTokenizer` (L258), `WordpieceTokenizer` (L419). |
| [`tests/models/bert/__init__.py`](../../../../OSS/transformers/tests/models/bert/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/bert/test_modeling_bert.py`#L48](../../../../OSS/transformers/tests/models/bert/test_modeling_bert.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BertModelTester` (L48), `BertModelTest` (L414), `BertModelIntegrationTest` (L556). |
| [`tests/models/bert/test_tokenization_bert.py`#L27](../../../../OSS/transformers/tests/models/bert/test_tokenization_bert.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BertTokenizationTest` (L27). |
| [`tests/models/bert/test_tokenization_bert_legacy.py`#L56](../../../../OSS/transformers/tests/models/bert/test_tokenization_bert_legacy.py#L56) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BertTokenizerLegacyTest` (L56), `WhitespaceTokenizeTest` (L160). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
