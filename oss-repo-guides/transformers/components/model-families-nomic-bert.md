# Nomic Bert model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nomic_bert.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/nomic_bert.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `NomicBERT` (L22), `Overview` (L24), `Usage examples` (L40), `Extending the base context length` (L174), `dynamic RoPE for increased context` (L184), `Notes` (L189). |
| [`src/transformers/models/nomic_bert/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nomic_bert/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nomic_bert/configuration_nomic_bert.py`#L31](../../../../OSS/transformers/src/transformers/models/nomic_bert/configuration_nomic_bert.py#L31) | Examples:

```python
>>> from transformers import NomicBertConfig, NomicBertModel

>>> # Initializing a Nomic BERT nomic-ai/nomic-embed-text-v1.5 style configuration
>>> configuration = NomicBertConfig()

>>> # Initializ; key declarations: NomicBertConfig **Declarations:** `NomicBertConfig` (L31). |
| [`src/transformers/models/nomic_bert/modeling_nomic_bert.py`#L49](../../../../OSS/transformers/src/transformers/models/nomic_bert/modeling_nomic_bert.py#L49) | Construct the embeddings from word, position and token_type embeddings.; key declarations: NomicBertEmbeddings, NomicBertRotaryEmbedding, rotate_half, apply_rotary_pos_emb, eager_attention_forward, NomicBertAttention, NomicBertMLP, NomicBertLayer **Declarations:** `NomicBertEmbeddings` (L49), `NomicBertRotaryEmbedding` (L89), `rotate_half` (L135), `apply_rotary_pos_emb` (L143), `eager_attention_forward` (L168), `NomicBertAttention` (L197), `NomicBertMLP` (L249), `NomicBertLayer` (L265), `NomicBertLMPredictionHead` (L300), `NomicBertPreTrainedModel` (L317), `NomicBertPooler` (L344), `NomicBertModel` (L360) … 5 more top-level declarations. |
| [`src/transformers/models/nomic_bert/modular_nomic_bert.py`#L54](../../../../OSS/transformers/src/transformers/models/nomic_bert/modular_nomic_bert.py#L54) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `NomicBertConfig` (L54), `NomicBertEmbeddings` (L103), `NomicBertRotaryEmbedding` (L107), `NomicBertAttention` (L111), `NomicBertMLP` (L120), `NomicBertLayer` (L124), `NomicBertPreTrainedModel` (L128), `NomicBertModel` (L142), `NomicBertPredictionHeadTransform` (L209), `NomicBertOnlyMLMHead` (L223), `NomicBertForMaskedLM` (L228), `NomicBertForSequenceClassification` (L276) … 1 more top-level declarations. |
| [`tests/models/nomic_bert/__init__.py`](../../../../OSS/transformers/tests/models/nomic_bert/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nomic_bert/test_modeling_nomic_bert.py`#L41](../../../../OSS/transformers/tests/models/nomic_bert/test_modeling_nomic_bert.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NomicBertModelTester` (L41), `NomicBertModelTest` (L229), `NomicBertModelIntegrationTest` (L284). |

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
