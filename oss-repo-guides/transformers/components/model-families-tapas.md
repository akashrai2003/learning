# Tapas model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/tapas.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/tapas.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TAPAS` (L18), `Overview` (L21), `Usage tips` (L50), `Usage: fine-tuning` (L57), `for example, the base sized model with default SQA configuration` (L83), `or, the base sized model with WTQ configuration` (L86). |
| [`src/transformers/models/tapas/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/tapas/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/tapas/configuration_tapas.py`#L32](../../../../OSS/transformers/src/transformers/models/tapas/configuration_tapas.py#L32) | TAPAS configuration. Based on the BERT configuration with added parameters.

Hyperparameters are taken from run_task_main.py and hparam_utils.py of the original implementation. URLS:

- https://github.com/google-research; key declarations: TapasConfig **Declarations:** `TapasConfig` (L32). |
| [`src/transformers/models/tapas/convert_tapas_original_tf_checkpoint_to_pytorch.py`#L36](../../../../OSS/transformers/src/transformers/models/tapas/convert_tapas_original_tf_checkpoint_to_pytorch.py#L36) | Convert TAPAS checkpoint.; key declarations: load_tf_weights_in_tapas, convert_tf_checkpoint_to_pytorch **Declarations:** `load_tf_weights_in_tapas` (L36), `convert_tf_checkpoint_to_pytorch` (L170). |
| [`src/transformers/models/tapas/modeling_tapas.py`#L50](../../../../OSS/transformers/src/transformers/models/tapas/modeling_tapas.py#L50) | PyTorch TAPAS model.; key declarations: TableQuestionAnsweringOutput, TapasEmbeddings, TapasSelfAttention, TapasSelfOutput, TapasAttention, TapasIntermediate, TapasOutput, TapasLayer **Declarations:** `TableQuestionAnsweringOutput` (L50), `TapasEmbeddings` (L68), `TapasSelfAttention` (L145), `TapasSelfOutput` (L236), `TapasAttention` (L250), `TapasIntermediate` (L280), `TapasOutput` (L296), `TapasLayer` (L310), `TapasEncoder` (L377), `TapasPooler` (L430), `TapasPredictionHeadTransform` (L446), `TapasLMPredictionHead` (L464) … 12 more top-level declarations. |
| [`src/transformers/models/tapas/tokenization_tapas.py`#L51](../../../../OSS/transformers/src/transformers/models/tapas/tokenization_tapas.py#L51) | Tokenization class for TAPAS model.; key declarations: TapasTruncationStrategy, TokenCoordinates, TokenizedTable, SerializedExample, _is_inner_wordpiece, load_vocab, whitespace_tokenize, TapasTokenizer **Declarations:** `TapasTruncationStrategy` (L51), `TokenCoordinates` (L64), `TokenizedTable` (L71), `SerializedExample` (L77), `_is_inner_wordpiece` (L84), `load_vocab` (L88), `whitespace_tokenize` (L99), `TapasTokenizer` (L149), `BasicTokenizer` (L1985), `WordpieceTokenizer` (L2146), `Relation` (L2212), `Date` (L2225) … 12 more top-level declarations. |
| [`tests/models/tapas/__init__.py`](../../../../OSS/transformers/tests/models/tapas/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/tapas/test_modeling_tapas.py`#L65](../../../../OSS/transformers/tests/models/tapas/test_modeling_tapas.py#L65) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TapasModelTester` (L65), `TapasModelTest` (L374), `prepare_tapas_single_inputs_for_inference` (L489), `prepare_tapas_batch_inputs_for_inference` (L501), `prepare_tapas_batch_inputs_for_training` (L514), `TapasModelIntegrationTest` (L532), `TapasUtilitiesTest` (L879). |
| [`tests/models/tapas/test_tokenization_tapas.py`#L45](../../../../OSS/transformers/tests/models/tapas/test_tokenization_tapas.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TapasTokenizationTest` (L45). |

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
