# Prophetnet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/prophetnet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/prophetnet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ProphetNet` (L18), `Overview` (L21), `Usage tips` (L43), `Resources` (L49), `ProphetNetConfig` (L55), `ProphetNetTokenizer` (L59). |
| [`src/transformers/models/prophetnet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/prophetnet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/prophetnet/configuration_prophetnet.py`#L24](../../../../OSS/transformers/src/transformers/models/prophetnet/configuration_prophetnet.py#L24) | ProphetNet model configuration; key declarations: ProphetNetConfig **Declarations:** `ProphetNetConfig` (L24). |
| [`src/transformers/models/prophetnet/convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py`#L36](../../../../OSS/transformers/src/transformers/models/prophetnet/convert_prophetnet_original_pytorch_checkpoint_to_pytorch.py#L36) | Convert ProphetNet checkpoint.; key declarations: convert_prophetnet_checkpoint_to_pytorch **Declarations:** `convert_prophetnet_checkpoint_to_pytorch` (L36). |
| [`src/transformers/models/prophetnet/modeling_prophetnet.py`#L38](../../../../OSS/transformers/src/transformers/models/prophetnet/modeling_prophetnet.py#L38) | PyTorch ProphetNet model, ported from ProphetNet repo(fairsequery_states version).; key declarations: softmax, ngram_attention_bias, compute_relative_buckets, compute_all_stream_relative_buckets, ProphetNetSeq2SeqLMOutput, ProphetNetSeq2SeqModelOutput, ProphetNetDecoderModelOutput, ProphetNetDecoderLMOutput **Declarations:** `softmax` (L38), `ngram_attention_bias` (L45), `compute_relative_buckets` (L67), `compute_all_stream_relative_buckets` (L94), `ProphetNetSeq2SeqLMOutput` (L123), `ProphetNetSeq2SeqModelOutput` (L175), `ProphetNetDecoderModelOutput` (L224), `ProphetNetDecoderLMOutput` (L268), `ProphetNetPreTrainedModel` (L315), `ProphetNetPositionalEmbeddings` (L343), `ProphetNetAttention` (L386), `ProphetNetFeedForward` (L505) … 9 more top-level declarations. |
| [`src/transformers/models/prophetnet/tokenization_prophetnet.py`#L29](../../../../OSS/transformers/src/transformers/models/prophetnet/tokenization_prophetnet.py#L29) | Runs basic whitespace cleaning and splitting on a piece of text.; key declarations: whitespace_tokenize, BasicTokenizer, WordpieceTokenizer, load_vocab, ProphetNetTokenizer **Declarations:** `whitespace_tokenize` (L29), `BasicTokenizer` (L38), `WordpieceTokenizer` (L199), `load_vocab` (L256), `ProphetNetTokenizer` (L267). |
| [`tests/models/prophetnet/__init__.py`](../../../../OSS/transformers/tests/models/prophetnet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/prophetnet/test_modeling_prophetnet.py`#L42](../../../../OSS/transformers/tests/models/prophetnet/test_modeling_prophetnet.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ProphetNetModelTester` (L42), `ProphetNetStandaloneDecoderModelTester` (L436), `ProphetNetStandaloneEncoderModelTester` (L646), `ProphetNetModelTest` (L748), `ProphetNetStandaloneDecoderModelTest` (L982), `ProphetNetStandaloneEncoderModelTest` (L1022), `ProphetNetModelIntegrationTest` (L1039). |
| [`tests/models/prophetnet/test_tokenization_prophetnet.py`#L33](../../../../OSS/transformers/tests/models/prophetnet/test_tokenization_prophetnet.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ProphetNetTokenizationTest` (L33). |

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
