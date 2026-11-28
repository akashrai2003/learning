# Olmo Hybrid model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/olmo_hybrid.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/olmo_hybrid.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `OLMo Hybrid` (L22), `Notes` (L76), `OlmoHybridConfig` (L87), `OlmoHybridModel` (L91), `OlmoHybridForCausalLM` (L96). |
| [`src/transformers/models/olmo_hybrid/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/olmo_hybrid/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/olmo_hybrid/configuration_olmo_hybrid.py`#L31](../../../../OSS/transformers/src/transformers/models/olmo_hybrid/configuration_olmo_hybrid.py#L31) | linear_num_key_heads (`int`, *optional*):
    Number of key heads for the linear attention layers. Defaults to `num_attention_heads`.
linear_num_value_heads (`int`, *optional*):
    Number of value heads for the linear a; key declarations: OlmoHybridConfig **Declarations:** `OlmoHybridConfig` (L31). |
| [`src/transformers/models/olmo_hybrid/convert_olmo_hybrid_weights_to_hf.py`#L78](../../../../OSS/transformers/src/transformers/models/olmo_hybrid/convert_olmo_hybrid_weights_to_hf.py#L78) | Convert OLMo Hybrid model checkpoints (with FLA layers) to HuggingFace format.

This script handles OLMo Hybrid models that mix standard attention layers with
linear attention (GatedDeltaNet) layers.

UPDATED: Now aligne; key declarations: strtobool, read_json, write_json, normalize_path, generate_uuid, get_bytes_range, _narrow_tensor_by_index, _StorageInfo **Declarations:** `strtobool` (L78), `read_json` (L97), `write_json` (L102), `normalize_path` (L107), `generate_uuid` (L111), `get_bytes_range` (L115), `_narrow_tensor_by_index` (L121), `_StorageInfo` (L133), `_StoragePrefix` (L142), `RemoteFileSystemReader` (L146), `_RestrictedUnpickler` (L266), `restricted_loads` (L282) … 8 more top-level declarations. |
| [`src/transformers/models/olmo_hybrid/modeling_olmo_hybrid.py`#L51](../../../../OSS/transformers/src/transformers/models/olmo_hybrid/modeling_olmo_hybrid.py#L51) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: OlmoHybridRMSNormGated, OlmoHybridRMSNorm, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, rotate_half, OlmoHybridAttention, OlmoHybridRotaryEmbedding **Declarations:** `OlmoHybridRMSNormGated` (L51), `OlmoHybridRMSNorm` (L70), `repeat_kv` (L90), `eager_attention_forward` (L102), `apply_rotary_pos_emb` (L128), `rotate_half` (L154), `OlmoHybridAttention` (L162), `OlmoHybridRotaryEmbedding` (L245), `apply_mask_to_padding_states` (L296), `l2norm` (L310), `torch_chunk_gated_delta_rule` (L317), `torch_recurrent_gated_delta_rule` (L459) … 10 more top-level declarations. |
| [`src/transformers/models/olmo_hybrid/modular_olmo_hybrid.py`#L65](../../../../OSS/transformers/src/transformers/models/olmo_hybrid/modular_olmo_hybrid.py#L65) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `OlmoHybridConfig` (L65), `OlmoHybridRMSNormGated` (L178), `OlmoHybridRMSNorm` (L182), `OlmoHybridAttention` (L186), `OlmoHybridRotaryEmbedding` (L250), `OlmoHybridGatedDeltaNet` (L274), `OlmoHybridMLP` (L480), `OlmoHybridAttentionDecoderLayer` (L484), `OlmoHybridLinearAttentionDecoderLayer` (L490), `OlmoHybridPreTrainedModel` (L530), `OlmoHybridModel` (L554), `OlmoHybridForCausalLM` (L641). |
| [`tests/models/olmo_hybrid/__init__.py`#L1](../../../../OSS/transformers/tests/models/olmo_hybrid/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/olmo_hybrid/test_modeling_olmo_hybrid.py`#L39](../../../../OSS/transformers/tests/models/olmo_hybrid/test_modeling_olmo_hybrid.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OlmoHybridModelTester` (L39), `OlmoHybridModelTest` (L58), `OlmoHybridIntegrationTest` (L159). |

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
