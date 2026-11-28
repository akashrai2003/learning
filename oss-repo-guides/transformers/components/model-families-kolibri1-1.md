# Kolibri1 1 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/kolibri1_1.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/kolibri1_1.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Kolibri 1.1` (L18), `Kolibri1_1Config` (L52), `Kolibri1_1Model` (L56), `Kolibri1_1ForCausalLM` (L61). |
| [`src/transformers/models/kolibri1_1/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/kolibri1_1/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/kolibri1_1/configuration_kolibri1_1.py`#L30](../../../../OSS/transformers/src/transformers/models/kolibri1_1/configuration_kolibri1_1.py#L30) | index_layers (`list[int]`, *optional*):
    Indices of the indexed-attention layers that select a new pool of candidate keys (indexers). Every other
    indexed-attention layer rescores the pool of the closest preceding ; key declarations: Kolibri1_1Config **Declarations:** `Kolibri1_1Config` (L30). |
| [`src/transformers/models/kolibri1_1/modeling_kolibri1_1.py`#L45](../../../../OSS/transformers/src/transformers/models/kolibri1_1/modeling_kolibri1_1.py#L45) | Round to NVFP4 and back: E2M1 values with one E4M3 scale per 16 consecutive values of the last dimension, rounded
to nearest-even. Kolibri 1.1 was trained with its sparse attention keys and values, and its routing querie; key declarations: nvfp4_fake_quantize, Kolibri1_1Indexer, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Kolibri1_1Attention, Kolibri1_1MLP **Declarations:** `nvfp4_fake_quantize` (L45), `Kolibri1_1Indexer` (L61), `rotate_half` (L189), `apply_rotary_pos_emb` (L197), `repeat_kv` (L222), `eager_attention_forward` (L234), `Kolibri1_1Attention` (L259), `Kolibri1_1MLP` (L356), `Kolibri1_1RMSNorm` (L373), `Kolibri1_1Experts` (L394), `Kolibri1_1TopKRouter` (L433), `Kolibri1_1SparseMoeBlock` (L463) … 5 more top-level declarations. |
| [`src/transformers/models/kolibri1_1/modular_kolibri1_1.py`#L45](../../../../OSS/transformers/src/transformers/models/kolibri1_1/modular_kolibri1_1.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Kolibri1_1Config` (L45), `nvfp4_fake_quantize` (L173), `Kolibri1_1Indexer` (L189), `Kolibri1_1Attention` (L317), `Kolibri1_1MLP` (L414), `Kolibri1_1RMSNorm` (L418), `Kolibri1_1SparseMoeBlock` (L422), `Kolibri1_1DecoderLayer` (L426), `Kolibri1_1PreTrainedModel` (L478), `Kolibri1_1Model` (L486), `Kolibri1_1ForCausalLM` (L556). |
| [`tests/models/kolibri1_1/__init__.py`](../../../../OSS/transformers/tests/models/kolibri1_1/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/kolibri1_1/test_modeling_kolibri1_1.py`#L33](../../../../OSS/transformers/tests/models/kolibri1_1/test_modeling_kolibri1_1.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kolibri1_1ModelTester` (L33), `Kolibri1_1ModelTest` (L65), `Kolibri1_1IntegrationTest` (L99). |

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

**Coverage note:** these 7 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
