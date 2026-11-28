# Olmo3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/olmo3.md`#L27](../../../../OSS/transformers/docs/source/en/model_doc/olmo3.md#L27) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `OLMo3` (L27), `pip install torchao` (L83), `Notes` (L108), `Olmo3Config` (L118), `Olmo3ForCausalLM` (L122), `Olmo3ForSequenceClassification` (L126). |
| [`src/transformers/models/olmo3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/olmo3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/olmo3/configuration_olmo3.py`#L30](../../../../OSS/transformers/src/transformers/models/olmo3/configuration_olmo3.py#L30) | Example:

```python
>>> from transformers import Olmo3Model, Olmo3Config

>>> # Initializing a Olmo3 7B style configuration
>>> configuration = Olmo3Config()

>>> # Initializing a model from the Olmo3 7B style configurat; key declarations: Olmo3Config **Declarations:** `Olmo3Config` (L30). |
| [`src/transformers/models/olmo3/convert_olmo3_weights_to_hf.py`#L67](../../../../OSS/transformers/src/transformers/models/olmo3/convert_olmo3_weights_to_hf.py#L67) | Narrow the tensor according to ``offsets`` and ``sizes``.; key declarations: compute_intermediate_size, read_json, write_json, normalize_path, generate_uuid, get_bytes_range, _narrow_tensor_by_index, _StorageInfo **Declarations:** `compute_intermediate_size` (L67), `read_json` (L71), `write_json` (L76), `normalize_path` (L81), `generate_uuid` (L85), `get_bytes_range` (L89), `_narrow_tensor_by_index` (L95), `_StorageInfo` (L110), `_StoragePrefix` (L119), `RemoteFileSystemReader` (L123), `load_model` (L248), `write_model` (L288) … 2 more top-level declarations. |
| [`src/transformers/models/olmo3/modeling_olmo3.py`#L44](../../../../OSS/transformers/src/transformers/models/olmo3/modeling_olmo3.py#L44) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: Olmo3RMSNorm, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, rotate_half, Olmo3Attention, Olmo3MLP, Olmo3DecoderLayer **Declarations:** `Olmo3RMSNorm` (L44), `repeat_kv` (L64), `eager_attention_forward` (L76), `apply_rotary_pos_emb` (L102), `rotate_half` (L128), `Olmo3Attention` (L136), `Olmo3MLP` (L213), `Olmo3DecoderLayer` (L229), `Olmo3RotaryEmbedding` (L271), `Olmo3PreTrainedModel` (L334), `Olmo3Model` (L363), `Olmo3ForCausalLM` (L447) … 1 more top-level declarations. |
| [`src/transformers/models/olmo3/modular_olmo3.py`#L48](../../../../OSS/transformers/src/transformers/models/olmo3/modular_olmo3.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Olmo3Config` (L48), `Olmo3RMSNorm` (L125), `Olmo3Attention` (L131), `Olmo3DecoderLayer` (L184), `Olmo3RotaryEmbedding` (L188), `Olmo3PreTrainedModel` (L210), `Olmo3Model` (L226), `Olmo3ForCausalLM` (L298), `Olmo3ForSequenceClassification` (L302). |
| [`tests/models/olmo3/__init__.py`](../../../../OSS/transformers/tests/models/olmo3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/olmo3/test_modeling_olmo3.py`#L49](../../../../OSS/transformers/tests/models/olmo3/test_modeling_olmo3.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Olmo3ModelTester` (L49), `Olmo3ModelTest` (L61), `Olmo3InternalIntegrationTest` (L99), `Olmo3IntegrationTest` (L216). |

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
