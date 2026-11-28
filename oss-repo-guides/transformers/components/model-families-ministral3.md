# Ministral3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/ministral3.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/ministral3.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Ministral3` (L20), `Overview` (L22), `Usage examples` (L40), `Ministral3Config` (L86), `Ministral3PreTrainedModel` (L90), `Ministral3Model` (L95). |
| [`src/transformers/models/ministral3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/ministral3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/ministral3/configuration_ministral3.py`#L28](../../../../OSS/transformers/src/transformers/models/ministral3/configuration_ministral3.py#L28) | Ministral model configuration; key declarations: Ministral3Config **Declarations:** `Ministral3Config` (L28). |
| [`src/transformers/models/ministral3/convert_ministral3_weights_to_hf.py`#L38](../../../../OSS/transformers/src/transformers/models/ministral3/convert_ministral3_weights_to_hf.py#L38) | Map of a key of the original state dict to the equivalent key in HF format; key declarations: get_sd_mapping, map_old_key_to_new, read_json, permute_for_rope, convert_state_dict, convert_config, convert_and_write_model, convert_and_write_processor_and_tokenizer **Declarations:** `get_sd_mapping` (L38), `map_old_key_to_new` (L77), `read_json` (L88), `permute_for_rope` (L93), `convert_state_dict` (L101), `convert_config` (L138), `convert_and_write_model` (L228), `convert_and_write_processor_and_tokenizer` (L268), `main` (L310). |
| [`src/transformers/models/ministral3/modeling_ministral3.py`#L35](../../../../OSS/transformers/src/transformers/models/ministral3/modeling_ministral3.py#L35) | Rotates half the hidden dims of the input.; key declarations: rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, get_llama_4_attn_scale, Ministral3Attention, Ministral3MLP, Ministral3RMSNorm **Declarations:** `rotate_half` (L35), `apply_rotary_pos_emb` (L43), `repeat_kv` (L68), `eager_attention_forward` (L80), `get_llama_4_attn_scale` (L105), `Ministral3Attention` (L111), `Ministral3MLP` (L178), `Ministral3RMSNorm` (L195), `Ministral3DecoderLayer` (L215), `Ministral3PreTrainedModel` (L258), `Ministral3RotaryEmbedding` (L275), `Ministral3Model` (L322) … 4 more top-level declarations. |
| [`src/transformers/models/ministral3/modular_ministral3.py`#L30](../../../../OSS/transformers/src/transformers/models/ministral3/modular_ministral3.py#L30) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `get_llama_4_attn_scale` (L30), `Ministral3Attention` (L35), `Ministral3DecoderLayer` (L86), `Ministral3PreTrainedModel` (L91), `Ministral3Model` (L96), `Ministral3ForCausalLM` (L101), `Ministral3ForTokenClassification` (L105), `Ministral3ForSequenceClassification` (L109), `Ministral3ForQuestionAnswering` (L113). |
| [`tests/models/ministral3/__init__.py`](../../../../OSS/transformers/tests/models/ministral3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/ministral3/test_modeling_ministral3.py`#L46](../../../../OSS/transformers/tests/models/ministral3/test_modeling_ministral3.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ministral3ModelTester` (L46), `Ministral3ModelTest` (L52), `Ministral3IntegrationTest` (L78). |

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
