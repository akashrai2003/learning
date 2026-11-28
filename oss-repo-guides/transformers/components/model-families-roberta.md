# Roberta model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/roberta.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/roberta.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `RoBERTa` (L24), `Notes` (L83), `RobertaConfig` (L87), `RobertaTokenizer` (L91), `RobertaTokenizerFast` (L97), `RobertaModel` (L101). |
| [`src/transformers/models/roberta/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/roberta/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/roberta/configuration_roberta.py`#L25](../../../../OSS/transformers/src/transformers/models/roberta/configuration_roberta.py#L25) | RoBERTa configuration; key declarations: RobertaConfig **Declarations:** `RobertaConfig` (L25). |
| [`src/transformers/models/roberta/convert_roberta_original_pytorch_checkpoint_to_pytorch.py`#L46](../../../../OSS/transformers/src/transformers/models/roberta/convert_roberta_original_pytorch_checkpoint_to_pytorch.py#L46) | Convert RoBERTa checkpoint.; key declarations: convert_roberta_checkpoint_to_pytorch **Declarations:** `convert_roberta_checkpoint_to_pytorch` (L46). |
| [`src/transformers/models/roberta/modeling_roberta.py`#L57](../../../../OSS/transformers/src/transformers/models/roberta/modeling_roberta.py#L57) | Construct the embeddings from word, position and token_type embeddings.; key declarations: RobertaEmbeddings, eager_attention_forward, RobertaSelfAttention, RobertaCrossAttention, RobertaSelfOutput, RobertaAttention, RobertaIntermediate, RobertaOutput **Declarations:** `RobertaEmbeddings` (L57), `eager_attention_forward` (L157), `RobertaSelfAttention` (L185), `RobertaCrossAttention` (L253), `RobertaSelfOutput` (L328), `RobertaAttention` (L342), `RobertaIntermediate` (L372), `RobertaOutput` (L387), `RobertaLayer` (L401), `RobertaPreTrainedModel` (L468), `RobertaEncoder` (L492), `RobertaPooler` (L525) … 9 more top-level declarations. |
| [`src/transformers/models/roberta/modular_roberta.py`#L45](../../../../OSS/transformers/src/transformers/models/roberta/modular_roberta.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `RobertaEmbeddings` (L45), `RobertaSelfAttention` (L138), `RobertaCrossAttention` (L142), `RobertaLayer` (L146), `RobertaPreTrainedModel` (L151), `RobertaModel` (L175), `RobertaForCausalLM` (L184), `RobertaForMaskedLM` (L293), `RobertaLMHead` (L374), `RobertaForSequenceClassification` (L402), `RobertaForMultipleChoice` (L483), `RobertaForTokenClassification` (L576) … 2 more top-level declarations. |
| [`src/transformers/models/roberta/tokenization_roberta.py`#L28](../../../../OSS/transformers/src/transformers/models/roberta/tokenization_roberta.py#L28) | Tokenization classes for RoBERTa.; key declarations: RobertaTokenizer **Declarations:** `RobertaTokenizer` (L28). |
| [`tests/models/roberta/__init__.py`](../../../../OSS/transformers/tests/models/roberta/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/roberta/test_modeling_roberta.py`#L53](../../../../OSS/transformers/tests/models/roberta/test_modeling_roberta.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RobertaModelTester` (L53), `RobertaModelTest` (L356), `RobertaModelIntegrationTest` (L546). |
| [`tests/models/roberta/test_tokenization_roberta.py`#L25](../../../../OSS/transformers/tests/models/roberta/test_tokenization_roberta.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `load_vocab` (L25), `load_merges` (L31), `RobertaTokenizationTest` (L43). |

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
