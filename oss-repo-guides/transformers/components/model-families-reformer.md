# Reformer model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/reformer.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/reformer.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Reformer` (L18), `Overview` (L21), `Usage tips` (L38), `Axial Positional Encodings` (L46), `LSH Self Attention` (L89), `Local Self Attention` (L121). |
| [`src/transformers/models/reformer/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/reformer/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/reformer/configuration_reformer.py`#L25](../../../../OSS/transformers/src/transformers/models/reformer/configuration_reformer.py#L25) | Reformer model configuration; key declarations: ReformerConfig **Declarations:** `ReformerConfig` (L25). |
| [`src/transformers/models/reformer/convert_reformer_trax_checkpoint_to_pytorch.py`#L33](../../../../OSS/transformers/src/transformers/models/reformer/convert_reformer_trax_checkpoint_to_pytorch.py#L33) | Convert Reformer checkpoint.; key declarations: set_param, set_layer_weights_in_torch_lsh, set_layer_weights_in_torch_local, set_block_weights_in_torch, set_model_weights_in_torch, convert_trax_checkpoint_to_pytorch **Declarations:** `set_param` (L33), `set_layer_weights_in_torch_lsh` (L42), `set_layer_weights_in_torch_local` (L62), `set_block_weights_in_torch` (L87), `set_model_weights_in_torch` (L140), `convert_trax_checkpoint_to_pytorch` (L187). |
| [`src/transformers/models/reformer/modeling_reformer.py`#L66](../../../../OSS/transformers/src/transformers/models/reformer/modeling_reformer.py#L66) | PyTorch REFORMER model.; key declarations: ReformerDynamicCache, _stable_argsort, _get_least_common_mult_chunk_len, _get_min_chunk_len, AxialPositionEmbeddings, PositionEmbeddings, ReformerEmbeddings, EfficientAttentionMixin **Declarations:** `ReformerDynamicCache` (L66), `_stable_argsort` (L152), `_get_least_common_mult_chunk_len` (L161), `_get_min_chunk_len` (L177), `AxialPositionEmbeddings` (L193), `PositionEmbeddings` (L298), `ReformerEmbeddings` (L312), `EfficientAttentionMixin` (L358), `LSHSelfAttention` (L416), `ReverseSort` (L1078), `LocalSelfAttention` (L1110), `ReformerSelfOutput` (L1333) … 12 more top-level declarations. |
| [`src/transformers/models/reformer/tokenization_reformer.py`#L31](../../../../OSS/transformers/src/transformers/models/reformer/tokenization_reformer.py#L31) | Tokenization class for model Reformer.; key declarations: ReformerTokenizer **Declarations:** `ReformerTokenizer` (L31). |
| [`tests/models/reformer/__init__.py`](../../../../OSS/transformers/tests/models/reformer/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/reformer/test_modeling_reformer.py`#L48](../../../../OSS/transformers/tests/models/reformer/test_modeling_reformer.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ReformerModelTester` (L48), `ReformerTesterMixin` (L501), `ReformerLocalAttnModelTest` (L588), `ReformerLSHAttnModelTest` (L721), `ReformerIntegrationTests` (L920). |
| [`tests/models/reformer/test_tokenization_reformer.py`#L13](../../../../OSS/transformers/tests/models/reformer/test_tokenization_reformer.py#L13) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ReformerTokenizationTest` (L13). |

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
