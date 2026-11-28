# Cohere2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/cohere2.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/cohere2.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Cohere 2` (L24), `format message with the Command-R chat template` (L70), `pip install -U flash-attn --no-build-isolation` (L87), `format message with the Command-R chat template` (L111), `Cohere2Config` (L124), `Cohere2Model` (L128). |
| [`src/transformers/models/cohere2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/cohere2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/cohere2/configuration_cohere2.py`#L30](../../../../OSS/transformers/src/transformers/models/cohere2/configuration_cohere2.py#L30) | logit_scale (`float`, *optional*, defaults to 0.0625):
    The scaling factor for the output logits.

```python
>>> from transformers import Cohere2Model, Cohere2Config

>>> # Initializing a Cohere Nextmodel configuratio; key declarations: Cohere2Config **Declarations:** `Cohere2Config` (L30). |
| [`src/transformers/models/cohere2/modeling_cohere2.py`#L42](../../../../OSS/transformers/src/transformers/models/cohere2/modeling_cohere2.py#L42) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: Cohere2RotaryEmbedding, Cohere2LayerNorm, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb, Cohere2Attention, Cohere2MLP **Declarations:** `Cohere2RotaryEmbedding` (L42), `Cohere2LayerNorm` (L88), `repeat_kv` (L105), `eager_attention_forward` (L117), `rotate_half` (L142), `apply_rotary_pos_emb` (L150), `Cohere2Attention` (L178), `Cohere2MLP` (L249), `Cohere2DecoderLayer` (L265), `Cohere2PreTrainedModel` (L317), `Cohere2Model` (L335), `Cohere2ForCausalLM` (L414). |
| [`src/transformers/models/cohere2/modular_cohere2.py`#L50](../../../../OSS/transformers/src/transformers/models/cohere2/modular_cohere2.py#L50) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Cohere2Config` (L50), `Cohere2RotaryEmbedding` (L126), `Cohere2LayerNorm` (L130), `Cohere2Attention` (L134), `Cohere2DecoderLayer` (L205), `Cohere2PreTrainedModel` (L235), `Cohere2Model` (L243), `Cohere2ForCausalLM` (L308). |
| [`tests/models/cohere2/__init__.py`](../../../../OSS/transformers/tests/models/cohere2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/cohere2/test_modeling_cohere2.py`#L54](../../../../OSS/transformers/tests/models/cohere2/test_modeling_cohere2.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Cohere2ModelTester` (L54), `Cohere2ModelTest` (L60), `Cohere2IntegrationTest` (L91). |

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
