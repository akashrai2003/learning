# Gemma model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gemma.md`#L27](../../../../OSS/transformers/docs/source/en/model_doc/gemma.md#L27) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Gemma` (L27), `!pip install bitsandbytes` (L85), `Notes` (L125), `GemmaConfig` (L146), `GemmaTokenizer` (L150), `GemmaModel` (L154). |
| [`src/transformers/models/gemma/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gemma/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gemma/configuration_gemma.py`#L35](../../../../OSS/transformers/src/transformers/models/gemma/configuration_gemma.py#L35) | use_bidirectional_attention (`bool`, *optional*):
    If True, the model will attend to all text tokens instead of using a causal mask.

```python
>>> from transformers import GemmaModel, GemmaConfig
>>> # Initializing a; key declarations: GemmaConfig **Declarations:** `GemmaConfig` (L35). |
| [`src/transformers/models/gemma/convert_gemma_weights_to_hf.py`#L58](../../../../OSS/transformers/src/transformers/models/gemma/convert_gemma_weights_to_hf.py#L58) | Python implementation/support module; key declarations: write_model, write_tokenizer, main **Declarations:** `write_model` (L58), `write_tokenizer` (L118), `main` (L134). |
| [`src/transformers/models/gemma/modeling_gemma.py`#L50](../../../../OSS/transformers/src/transformers/models/gemma/modeling_gemma.py#L50) | This module overrides nn.Embeddings' forward by multiplying with embeddings scale.; key declarations: GemmaTextScaledWordEmbedding, GemmaRMSNorm, GemmaMLP, GemmaRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward **Declarations:** `GemmaTextScaledWordEmbedding` (L50), `GemmaRMSNorm` (L64), `GemmaMLP` (L84), `GemmaRotaryEmbedding` (L100), `rotate_half` (L146), `apply_rotary_pos_emb` (L154), `repeat_kv` (L179), `eager_attention_forward` (L191), `GemmaAttention` (L217), `GemmaDecoderLayer` (L285), `GemmaPreTrainedModel` (L330), `GemmaModel` (L356) … 3 more top-level declarations. |
| [`src/transformers/models/gemma/modular_gemma.py`#L52](../../../../OSS/transformers/src/transformers/models/gemma/modular_gemma.py#L52) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GemmaConfig` (L52), `GemmaTextScaledWordEmbedding` (L116), `GemmaRMSNorm` (L130), `GemmaMLP` (L150), `GemmaRotaryEmbedding` (L158), `GemmaAttention` (L162), `GemmaPreTrainedModel` (L170), `GemmaModel` (L180), `GemmaForCausalLM` (L242), `GemmaForSequenceClassification` (L264), `GemmaForTokenClassification` (L268). |
| [`src/transformers/models/gemma/tokenization_gemma.py`#L26](../../../../OSS/transformers/src/transformers/models/gemma/tokenization_gemma.py#L26) | Construct a fast Gemma tokenizer (backed by HuggingFace's tokenizers library).

This tokenizer uses a BPE model with byte fallback, no prefix space, and a normalizer that replaces
spaces with "▁".

Args:
    tokenizer_fi; key declarations: GemmaTokenizer **Declarations:** `GemmaTokenizer` (L26). |
| [`tests/models/gemma/__init__.py`](../../../../OSS/transformers/tests/models/gemma/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gemma/test_modeling_gemma.py`#L59](../../../../OSS/transformers/tests/models/gemma/test_modeling_gemma.py#L59) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GemmaModelTester` (L59), `GemmaModelTest` (L65), `GemmaIntegrationTest` (L105). |
| [`tests/models/gemma/test_tokenization_gemma.py`#L26](../../../../OSS/transformers/tests/models/gemma/test_tokenization_gemma.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GemmaTokenizationTest` (L26). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
