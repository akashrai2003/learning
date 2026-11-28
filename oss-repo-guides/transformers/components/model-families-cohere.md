# Cohere model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/cohere.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/cohere.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Cohere` (L24), `format message with the Command-R chat template` (L60), `pip install -U flash-attn --no-build-isolation` (L77), `format message with the Command-R chat template` (L96), `Notes` (L123), `CohereConfig` (L127). |
| [`src/transformers/models/cohere/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/cohere/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/cohere/configuration_cohere.py`#L30](../../../../OSS/transformers/src/transformers/models/cohere/configuration_cohere.py#L30) | Cohere model configuration; key declarations: CohereConfig **Declarations:** `CohereConfig` (L30). |
| [`src/transformers/models/cohere/modeling_cohere.py`#L51](../../../../OSS/transformers/src/transformers/models/cohere/modeling_cohere.py#L51) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: CohereLayerNorm, CohereRotaryEmbedding, CohereMLP, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb, CohereAttention **Declarations:** `CohereLayerNorm` (L51), `CohereRotaryEmbedding` (L68), `CohereMLP` (L114), `repeat_kv` (L130), `eager_attention_forward` (L142), `rotate_half` (L167), `apply_rotary_pos_emb` (L175), `CohereAttention` (L203), `CohereDecoderLayer` (L288), `CoherePreTrainedModel` (L343), `CohereModel` (L361), `CohereForCausalLM` (L436). |
| [`src/transformers/models/cohere/modular_cohere.py`#L53](../../../../OSS/transformers/src/transformers/models/cohere/modular_cohere.py#L53) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `CohereLayerNorm` (L53), `CohereRotaryEmbedding` (L70), `rotate_half` (L81), `apply_rotary_pos_emb` (L89), `CohereMLP` (L117), `CohereAttention` (L126), `CohereDecoderLayer` (L191), `CohereModel` (L245), `CohereForCausalLM` (L254). |
| [`src/transformers/models/cohere/tokenization_cohere.py`#L45](../../../../OSS/transformers/src/transformers/models/cohere/tokenization_cohere.py#L45) | Construct a Cohere tokenizer. Based on byte-level Byte-Pair-Encoding.

This uses notably ByteFallback and NFC normalization.

```python
>>> from transformers import AutoTokenizer

>>> tokenizer = AutoTokenizer.from_pretr; key declarations: CohereTokenizer **Declarations:** `CohereTokenizer` (L45). |
| [`tests/models/cohere/__init__.py`](../../../../OSS/transformers/tests/models/cohere/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/cohere/test_modeling_cohere.py`#L41](../../../../OSS/transformers/tests/models/cohere/test_modeling_cohere.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `transformers.tests.models.llama.LlamaModelTester with Llama->Cohere`. **Declarations:** `CohereModelTester` (L41), `CohereModelTest` (L143), `CohereIntegrationTest` (L174). |
| [`tests/models/cohere/test_tokenization_cohere.py`#L28](../../../../OSS/transformers/tests/models/cohere/test_tokenization_cohere.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CohereTokenizationTest` (L28). |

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
