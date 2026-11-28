# Fsmt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/fsmt.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/fsmt.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `FSMT` (L18), `Overview` (L20), `Implementation Notes` (L38), `FSMTConfig` (L44), `FSMTTokenizer` (L48), `FSMTModel` (L56). |
| [`src/transformers/models/fsmt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/fsmt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/fsmt/configuration_fsmt.py`#L24](../../../../OSS/transformers/src/transformers/models/fsmt/configuration_fsmt.py#L24) | FSMT configuration; key declarations: FSMTConfig **Declarations:** `FSMTConfig` (L24). |
| [`src/transformers/models/fsmt/convert_fsmt_original_pytorch_checkpoint_to_pytorch.py`#L77](../../../../OSS/transformers/src/transformers/models/fsmt/convert_fsmt_original_pytorch_checkpoint_to_pytorch.py#L77) | Python implementation/support module; key declarations: rewrite_dict_keys, convert_fsmt_checkpoint_to_pytorch **Declarations:** `rewrite_dict_keys` (L77), `convert_fsmt_checkpoint_to_pytorch` (L89). |
| [`src/transformers/models/fsmt/modeling_fsmt.py`#L174](../../../../OSS/transformers/src/transformers/models/fsmt/modeling_fsmt.py#L174) | PyTorch Fairseq model, ported from https://github.com/pytorch/fairseq/tree/master/examples/wmt19; key declarations: invert_mask, triu_onnx, _prepare_fsmt_decoder_inputs, PretrainedFSMTModel, _make_linear_from_emb, _check_shapes, shift_tokens_right, make_padding_mask **Declarations:** `invert_mask` (L174), `triu_onnx` (L180), `_prepare_fsmt_decoder_inputs` (L188), `PretrainedFSMTModel` (L216), `_make_linear_from_emb` (L237), `_check_shapes` (L245), `shift_tokens_right` (L250), `make_padding_mask` (L263), `EncoderLayer` (L274), `FSMTEncoder` (L320), `DecoderLayer` (L432), `FSMTDecoder` (L515) … 7 more top-level declarations. |
| [`src/transformers/models/fsmt/tokenization_fsmt.py`#L34](../../../../OSS/transformers/src/transformers/models/fsmt/tokenization_fsmt.py#L34) | Tokenization classes for FSMT.; key declarations: get_pairs, replace_unicode_punct, remove_non_printing_char, FSMTTokenizer **Declarations:** `get_pairs` (L34), `replace_unicode_punct` (L47), `remove_non_printing_char` (L90), `FSMTTokenizer` (L112). |
| [`tests/models/fsmt/__init__.py`](../../../../OSS/transformers/tests/models/fsmt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/fsmt/test_modeling_fsmt.py`#L52](../../../../OSS/transformers/tests/models/fsmt/test_modeling_fsmt.py#L52) | Test/support module; exercises TestSinusoidalPositionalEmbeddings **Declarations:** `FSMTModelTester` (L52), `prepare_fsmt_inputs_dict` (L127), `FSMTModelTest` (L141), `FSMTHeadTests` (L304), `_assert_tensors_equal` (L391), `_long_tensor` (L405), `FSMTModelIntegrationTests` (L423), `TestSinusoidalPositionalEmbeddings` (L507). |
| [`tests/models/fsmt/test_tokenization_fsmt.py`#L31](../../../../OSS/transformers/tests/models/fsmt/test_tokenization_fsmt.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FSMTTokenizationTest` (L31). |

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
