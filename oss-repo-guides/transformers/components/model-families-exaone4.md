# Exaone4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/exaone4.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/exaone4.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `EXAONE 4` (L18), `Overview` (L20), `Model Details` (L36), `Model Specifications` (L38), `Usage tips` (L59), `Non-reasoning mode` (L61). |
| [`src/transformers/models/exaone4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/exaone4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/exaone4/configuration_exaone4.py`#L30](../../../../OSS/transformers/src/transformers/models/exaone4/configuration_exaone4.py#L30) | sliding_window_pattern (`str`, *optional*):
    The pattern to use for sliding window attention. Can be one of:
        - `None`: No sliding window attention is used
        - `int`: Every `sliding_window` layers, use gl; key declarations: Exaone4Config **Declarations:** `Exaone4Config` (L30). |
| [`src/transformers/models/exaone4/modeling_exaone4.py`#L50](../../../../OSS/transformers/src/transformers/models/exaone4/modeling_exaone4.py#L50) | Rotates half the hidden dims of the input.; key declarations: Exaone4RMSNorm, Exaone4RotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Exaone4Attention, Exaone4MLP **Declarations:** `Exaone4RMSNorm` (L50), `Exaone4RotaryEmbedding` (L70), `rotate_half` (L116), `apply_rotary_pos_emb` (L124), `repeat_kv` (L149), `eager_attention_forward` (L161), `Exaone4Attention` (L186), `Exaone4MLP` (L261), `Exaone4DecoderLayer` (L277), `Exaone4PreTrainedModel` (L320), `Exaone4Model` (L338), `Exaone4ForCausalLM` (L423) … 3 more top-level declarations. |
| [`src/transformers/models/exaone4/modular_exaone4.py`#L60](../../../../OSS/transformers/src/transformers/models/exaone4/modular_exaone4.py#L60) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Exaone4Config` (L60), `Exaone4RMSNorm` (L143), `Exaone4RotaryEmbedding` (L147), `Exaone4Attention` (L151), `Exaone4MLP` (L226), `Exaone4DecoderLayer` (L230), `Exaone4PreTrainedModel` (L234), `Exaone4Model` (L239), `Exaone4ForCausalLM` (L317), `Exaone4ForSequenceClassification` (L370), `Exaone4ForTokenClassification` (L374), `Exaone4ForQuestionAnswering` (L378). |
| [`tests/models/exaone4/__init__.py`](../../../../OSS/transformers/tests/models/exaone4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/exaone4/test_modeling_exaone4.py`#L46](../../../../OSS/transformers/tests/models/exaone4/test_modeling_exaone4.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Exaone4ModelTester` (L46), `Exaone4ModelTest` (L59), `Exaone4IntegrationTest` (L69). |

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
