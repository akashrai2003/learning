# Mistral4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mistral4.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/mistral4.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Mistral4` (L20), `Overview` (L22), `Usage examples` (L46), `Setting `skip_special_tokens=False` to visualize reasoning trace between [THINK] [/THINK] tags.` (L82), `Mistral4Config` (L87), `Mistral4PreTrainedModel` (L91). |
| [`src/transformers/models/mistral4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mistral4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mistral4/configuration_mistral4.py`#L25](../../../../OSS/transformers/src/transformers/models/mistral4/configuration_mistral4.py#L25) | Mistral4 model configuration; key declarations: Mistral4Config **Declarations:** `Mistral4Config` (L25). |
| [`src/transformers/models/mistral4/convert_mistral4_weight_to_hf.py`#L53](../../../../OSS/transformers/src/transformers/models/mistral4/convert_mistral4_weight_to_hf.py#L53) | FP8-aware gate+up expert fusion with per-expert scale rescaling.

Takes per-expert gate (w1) and up (w3) weight tensors together with their
FP8 `weight_scale_inv` values, rescales both to a common scale per expert
(the m; key declarations: FP8RescaleMergeAndConcatenate, _get_text_renamings, _get_vision_renamings, _is_vision_key, _rename_key, _rescale_fp8, _descale_fp8_to_bf16, _permute_for_rope **Declarations:** `FP8RescaleMergeAndConcatenate` (L53), `_get_text_renamings` (L95), `_get_vision_renamings` (L120), `_is_vision_key` (L141), `_rename_key` (L146), `_rescale_fp8` (L158), `_descale_fp8_to_bf16` (L168), `_permute_for_rope` (L173), `_maybe_permute_vision_rope` (L181), `_fuse_experts_for_layer` (L200), `fuse_experts` (L279), `convert_state_dict` (L321) … 5 more top-level declarations. |
| [`src/transformers/models/mistral4/modeling_mistral4.py`#L50](../../../../OSS/transformers/src/transformers/models/mistral4/modeling_mistral4.py#L50) | Collection of expert weights stored as 3D tensors.; key declarations: Mistral4RMSNorm, Mistral4RotaryEmbedding, Mistral4MLP, Mistral4TopkRouter, Mistral4Experts, Mistral4MoE, repeat_kv, eager_attention_forward **Declarations:** `Mistral4RMSNorm` (L50), `Mistral4RotaryEmbedding` (L70), `Mistral4MLP` (L116), `Mistral4TopkRouter` (L132), `Mistral4Experts` (L170), `Mistral4MoE` (L209), `repeat_kv` (L233), `eager_attention_forward` (L245), `rotate_half` (L270), `apply_rotary_pos_emb` (L278), `apply_rotary_pos_emb_interleave` (L303), `get_llama_4_attn_scale` (L342) … 7 more top-level declarations. |
| [`src/transformers/models/mistral4/modular_mistral4.py`#L53](../../../../OSS/transformers/src/transformers/models/mistral4/modular_mistral4.py#L53) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Mistral4RMSNorm` (L53), `Mistral4RotaryEmbedding` (L57), `Mistral4MLP` (L61), `Mistral4TopkRouter` (L65), `Mistral4Experts` (L98), `Mistral4MoE` (L102), `Mistral4Attention` (L106), `Mistral4DecoderLayer` (L174), `Mistral4PreTrainedModel` (L190), `Mistral4Model` (L218), `Mistral4ForCausalLM` (L222), `Mistral4ForSequenceClassification` (L226) … 1 more top-level declarations. |
| [`tests/models/mistral4/__init__.py`#L1](../../../../OSS/transformers/tests/models/mistral4/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mistral4/test_modeling_mistral4.py`#L46](../../../../OSS/transformers/tests/models/mistral4/test_modeling_mistral4.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Mistral4ModelTester` (L46), `Mistral4ModelTest` (L53), `Mistral4IntegrationTest` (L79). |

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
