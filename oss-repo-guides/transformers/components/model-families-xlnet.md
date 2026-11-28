# Xlnet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/xlnet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/xlnet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `XLNet` (L18), `Overview` (L21), `Usage tips` (L42), `Resources` (L53), `XLNetConfig` (L61), `XLNetTokenizer` (L65). |
| [`src/transformers/models/xlnet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/xlnet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/xlnet/configuration_xlnet.py`#L28](../../../../OSS/transformers/src/transformers/models/xlnet/configuration_xlnet.py#L28) | XLNet configuration; key declarations: XLNetConfig **Declarations:** `XLNetConfig` (L28). |
| [`src/transformers/models/xlnet/convert_xlnet_original_tf_checkpoint_to_pytorch.py`#L47](../../../../OSS/transformers/src/transformers/models/xlnet/convert_xlnet_original_tf_checkpoint_to_pytorch.py#L47) | Convert BERT checkpoint.; key declarations: build_tf_xlnet_to_pytorch_map, load_tf_weights_in_xlnet, convert_xlnet_checkpoint_to_pytorch **Declarations:** `build_tf_xlnet_to_pytorch_map` (L47), `load_tf_weights_in_xlnet` (L130), `convert_xlnet_checkpoint_to_pytorch` (L197). |
| [`src/transformers/models/xlnet/modeling_xlnet.py`#L39](../../../../OSS/transformers/src/transformers/models/xlnet/modeling_xlnet.py#L39) | PyTorch XLNet model.; key declarations: XLNetRelativeAttention, XLNetFeedForward, XLNetLayer, XLNetPoolerStartLogits, XLNetPoolerEndLogits, XLNetPoolerAnswerClass, XLNetSequenceSummary, XLNetPreTrainedModel **Declarations:** `XLNetRelativeAttention` (L39), `XLNetFeedForward` (L286), `XLNetLayer` (L309), `XLNetPoolerStartLogits` (L358), `XLNetPoolerEndLogits` (L395), `XLNetPoolerAnswerClass` (L465), `XLNetSequenceSummary` (L531), `XLNetPreTrainedModel` (L629), `XLNetModelOutput` (L659), `XLNetLMHeadModelOutput` (L684), `XLNetForSequenceClassificationOutput` (L712), `XLNetForTokenClassificationOutput` (L737) … 10 more top-level declarations. |
| [`src/transformers/models/xlnet/tokenization_xlnet.py`#L38](../../../../OSS/transformers/src/transformers/models/xlnet/tokenization_xlnet.py#L38) | Tokenization classes for XLNet model.; key declarations: XLNetTokenizer **Declarations:** `XLNetTokenizer` (L38). |
| [`tests/models/xlnet/__init__.py`](../../../../OSS/transformers/tests/models/xlnet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/xlnet/test_modeling_xlnet.py`#L42](../../../../OSS/transformers/tests/models/xlnet/test_modeling_xlnet.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `XLNetModelTester` (L42), `XLNetModelTest` (L490), `XLNetModelLanguageGenerationTest` (L673). |
| [`tests/models/xlnet/test_tokenization_xlnet.py`#L28](../../../../OSS/transformers/tests/models/xlnet/test_tokenization_xlnet.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `XLNetTokenizationTest` (L28). |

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
