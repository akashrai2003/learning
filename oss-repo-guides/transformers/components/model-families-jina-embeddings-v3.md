# Jina Embeddings V3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/jina_embeddings_v3.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/jina_embeddings_v3.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `JinaEmbeddingsV3` (L22), `Returns a list of lists containing the embeddings for each token` (L46), `Task-Specific LoRA Adapters` (L78), `Set up the adapter mask for your specific task` (L123), `Output: torch.Size([2, 1024])` (L137), `JinaEmbeddingsV3Config` (L141). |
| [`src/transformers/models/jina_embeddings_v3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/jina_embeddings_v3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/jina_embeddings_v3/configuration_jina_embeddings_v3.py`#L31](../../../../OSS/transformers/src/transformers/models/jina_embeddings_v3/configuration_jina_embeddings_v3.py#L31) | Examples:

```python
>>> from transformers import JinaEmbeddingsV3Config, JinaEmbeddingsV3Model

>>> # Initializing a Jina-Embeddings-V3 jinaai/jina-embeddings-v3-hf style configuration
>>> configuration = JinaEmbeddings; key declarations: JinaEmbeddingsV3Config **Declarations:** `JinaEmbeddingsV3Config` (L31). |
| [`src/transformers/models/jina_embeddings_v3/modeling_jina_embeddings_v3.py`#L50](../../../../OSS/transformers/src/transformers/models/jina_embeddings_v3/modeling_jina_embeddings_v3.py#L50) | Construct the embeddings from word, position and token_type embeddings.; key declarations: JinaEmbeddingsV3Embeddings, JinaEmbeddingsV3RotaryEmbedding, rotate_half, apply_rotary_pos_emb, eager_attention_forward, JinaEmbeddingsV3Attention, JinaEmbeddingsV3MLP, JinaEmbeddingsV3Layer **Declarations:** `JinaEmbeddingsV3Embeddings` (L50), `JinaEmbeddingsV3RotaryEmbedding` (L90), `rotate_half` (L136), `apply_rotary_pos_emb` (L144), `eager_attention_forward` (L169), `JinaEmbeddingsV3Attention` (L198), `JinaEmbeddingsV3MLP` (L251), `JinaEmbeddingsV3Layer` (L266), `JinaEmbeddingsV3Pooler` (L301), `JinaEmbeddingsV3PreTrainedModel` (L317), `JinaEmbeddingsV3Model` (L341), `JinaEmbeddingsV3LMHead` (L426) … 5 more top-level declarations. |
| [`src/transformers/models/jina_embeddings_v3/modular_jina_embeddings_v3.py`#L58](../../../../OSS/transformers/src/transformers/models/jina_embeddings_v3/modular_jina_embeddings_v3.py#L58) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `JinaEmbeddingsV3Config` (L58), `JinaEmbeddingsV3Embeddings` (L92), `JinaEmbeddingsV3RotaryEmbedding` (L131), `JinaEmbeddingsV3Attention` (L136), `JinaEmbeddingsV3MLP` (L186), `JinaEmbeddingsV3Layer` (L190), `JinaEmbeddingsV3Pooler` (L227), `JinaEmbeddingsV3PreTrainedModel` (L231), `JinaEmbeddingsV3Model` (L239), `JinaEmbeddingsV3LMHead` (L310), `JinaEmbeddingsV3ForMaskedLM` (L314), `JinaEmbeddingsV3ForSequenceClassification` (L375) … 2 more top-level declarations. |
| [`tests/models/jina_embeddings_v3/__init__.py`](../../../../OSS/transformers/tests/models/jina_embeddings_v3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/jina_embeddings_v3/test_modeling_jina_embeddings_v3.py`#L45](../../../../OSS/transformers/tests/models/jina_embeddings_v3/test_modeling_jina_embeddings_v3.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `JinaEmbeddingsV3ModelTester` (L45), `JinaEmbeddingsV3ModelTest` (L210), `JinaEmbeddingsV3ModelIntegrationTest` (L274). |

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
