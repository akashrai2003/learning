# M2M 100 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/m2m_100.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/m2m_100.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `M2M100` (L18), `Overview` (L25), `Usage tips and examples` (L46), `translate Hindi to French` (L90), `translate Chinese to English` (L97), `Resources` (L105). |
| [`src/transformers/models/m2m_100/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/m2m_100/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/m2m_100/configuration_m2m_100.py`#L24](../../../../OSS/transformers/src/transformers/models/m2m_100/configuration_m2m_100.py#L24) | M2M100 model configuration; key declarations: M2M100Config **Declarations:** `M2M100Config` (L24). |
| [`src/transformers/models/m2m_100/convert_m2m100_original_checkpoint_to_pytorch.py`#L23](../../../../OSS/transformers/src/transformers/models/m2m_100/convert_m2m100_original_checkpoint_to_pytorch.py#L23) | Python implementation/support module; key declarations: remove_ignore_keys_, make_linear_from_emb, convert_fairseq_m2m100_checkpoint_from_disk **Declarations:** `remove_ignore_keys_` (L23), `make_linear_from_emb` (L38), `convert_fairseq_m2m100_checkpoint_from_disk` (L45). |
| [`src/transformers/models/m2m_100/modeling_m2m_100.py`#L51](../../../../OSS/transformers/src/transformers/models/m2m_100/modeling_m2m_100.py#L51) | Generated/copy-linked implementation from `transformers.models.bart.modeling_bart.shift_tokens_right`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.bart.modeling_bart.shift_tokens_right`. **Declarations:** `shift_tokens_right` (L51), `M2M100ScaledWordEmbedding` (L68), `M2M100SinusoidalPositionalEmbedding` (L81), `eager_attention_forward` (L185), `M2M100Attention` (L214), `M2M100EncoderLayer` (L333), `M2M100DecoderLayer` (L390), `M2M100PreTrainedModel` (L485), `M2M100Encoder` (L504), `M2M100Decoder` (L596), `M2M100Model` (L716), `M2M100ForConditionalGeneration` (L819). |
| [`src/transformers/models/m2m_100/tokenization_m2m_100.py`#L49](../../../../OSS/transformers/src/transformers/models/m2m_100/tokenization_m2m_100.py#L49) | Tokenization classes for M2M100.; key declarations: M2M100Tokenizer, load_spm, load_json, save_json **Declarations:** `M2M100Tokenizer` (L49), `load_spm` (L369), `load_json` (L375), `save_json` (L380). |
| [`tests/models/m2m_100/__init__.py`](../../../../OSS/transformers/tests/models/m2m_100/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/m2m_100/test_modeling_m2m_100.py`#L49](../../../../OSS/transformers/tests/models/m2m_100/test_modeling_m2m_100.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_m2m_100_inputs_dict` (L49), `M2M100ModelTester` (L68), `M2M100ModelTest` (L205), `_long_tensor` (L297), `M2M100ModelIntegrationTests` (L308). |
| [`tests/models/m2m_100/test_tokenization_m2m_100.py`#L51](../../../../OSS/transformers/tests/models/m2m_100/test_tokenization_m2m_100.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `M2M100TokenizationTest` (L51), `M2M100TokenizerIntegrationTest` (L139). |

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
