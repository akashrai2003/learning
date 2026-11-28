# Olmo2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/olmo2.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/olmo2.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `OLMo2` (L25), `pip install torchao` (L83), `Notes` (L108), `Olmo2Config` (L120), `Olmo2Model` (L124), `Olmo2ForCausalLM` (L129). |
| [`src/transformers/models/olmo2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/olmo2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/olmo2/configuration_olmo2.py`#L35](../../../../OSS/transformers/src/transformers/models/olmo2/configuration_olmo2.py#L35) | Example:

```python
>>> from transformers import Olmo2Model, Olmo2Config

>>> # Initializing a Olmo2 7B style configuration
>>> configuration = Olmo2Config()

>>> # Initializing a model from the Olmo2 7B style configurat; key declarations: Olmo2Config **Declarations:** `Olmo2Config` (L35). |
| [`src/transformers/models/olmo2/convert_olmo2_weights_to_hf.py`#L54](../../../../OSS/transformers/src/transformers/models/olmo2/convert_olmo2_weights_to_hf.py#L54) | Python implementation/support module; key declarations: compute_intermediate_size, read_json, write_json, write_model, _write_tokenizer, main **Declarations:** `compute_intermediate_size` (L54), `read_json` (L58), `write_json` (L63), `write_model` (L68), `_write_tokenizer` (L218), `main` (L250). |
| [`src/transformers/models/olmo2/modeling_olmo2.py`#L50](../../../../OSS/transformers/src/transformers/models/olmo2/modeling_olmo2.py#L50) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: Olmo2RMSNorm, Olmo2RotaryEmbedding, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, rotate_half, Olmo2Attention, Olmo2MLP **Declarations:** `Olmo2RMSNorm` (L50), `Olmo2RotaryEmbedding` (L70), `repeat_kv` (L115), `eager_attention_forward` (L127), `apply_rotary_pos_emb` (L153), `rotate_half` (L179), `Olmo2Attention` (L187), `Olmo2MLP` (L261), `Olmo2DecoderLayer` (L277), `Olmo2PreTrainedModel` (L320), `Olmo2Model` (L338), `Olmo2ForCausalLM` (L413) … 1 more top-level declarations. |
| [`src/transformers/models/olmo2/modular_olmo2.py`#L52](../../../../OSS/transformers/src/transformers/models/olmo2/modular_olmo2.py#L52) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Olmo2Config` (L52), `Olmo2RMSNorm` (L91), `Olmo2RotaryEmbedding` (L100), `rotate_half` (L104), `Olmo2Attention` (L114), `Olmo2DecoderLayer` (L169), `Olmo2PreTrainedModel` (L209), `Olmo2Model` (L215), `Olmo2ForCausalLM` (L225), `Olmo2ForSequenceClassification` (L229). |
| [`tests/models/olmo2/__init__.py`](../../../../OSS/transformers/tests/models/olmo2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/olmo2/test_modeling_olmo2.py`#L49](../../../../OSS/transformers/tests/models/olmo2/test_modeling_olmo2.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Olmo2ModelTester` (L49), `Olmo2ModelTest` (L147), `Olmo2IntegrationTest` (L180). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
