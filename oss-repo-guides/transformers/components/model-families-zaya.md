# Zaya model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/zaya.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/zaya.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ZAYA` (L18), `Overview` (L20), `Usage examples` (L30), `ZayaConfig` (L51), `ZayaModel` (L55), `ZayaForCausalLM` (L60). |
| [`src/transformers/models/zaya/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/zaya/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/zaya/configuration_zaya.py`#L32](../../../../OSS/transformers/src/transformers/models/zaya/configuration_zaya.py#L32) | lm_head_bias (`bool`, *optional*, defaults to `False`):
    Whether to add a bias to the language modeling head.
router_hidden_size (`int`, *optional*, defaults to 256):
    Hidden size used by the ZAYA router.
cca_time0; key declarations: ZayaConfig **Declarations:** `ZayaConfig` (L32). |
| [`src/transformers/models/zaya/convert_zaya_weights_to_hf.py`#L65](../../../../OSS/transformers/src/transformers/models/zaya/convert_zaya_weights_to_hf.py#L65) | Convert ZAYA `-legacy` alternating-layer checkpoints (e.g. Zyphra/ZAYA1-8B-legacy) to the Transformers-native decoder-layer layout.; key declarations: _rename_common, _expert_target, convert_weight_name, _to_hybrid_layer_type, _convert_layer_types, convert_config, copy_non_weight_files, _build_weight_plan **Declarations:** `_rename_common` (L65), `_expert_target` (L88), `convert_weight_name` (L104), `_to_hybrid_layer_type` (L143), `_convert_layer_types` (L151), `convert_config` (L170), `copy_non_weight_files` (L232), `_build_weight_plan` (L248), `_load_sources` (L276), `convert_safetensors` (L289), `convert_checkpoint` (L351), `main` (L367). |
| [`src/transformers/models/zaya/modeling_zaya.py`#L47](../../../../OSS/transformers/src/transformers/models/zaya/modeling_zaya.py#L47) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: ZayaRotaryEmbedding, ZayaRMSNorm, repeat_kv, ZayaCCAProjection, ZayaQKNorm, rotate_half, eager_attention_forward, apply_rotary_pos_emb **Declarations:** `ZayaRotaryEmbedding` (L47), `ZayaRMSNorm` (L111), `repeat_kv` (L131), `ZayaCCAProjection` (L143), `ZayaQKNorm` (L260), `rotate_half` (L282), `eager_attention_forward` (L289), `apply_rotary_pos_emb` (L315), `ZayaAttention` (L353), `ZayaDecoderLayer` (L430), `ZayaResidualScaling` (L478), `ZayaRouterMLP` (L493) … 6 more top-level declarations. |
| [`src/transformers/models/zaya/modular_zaya.py`#L53](../../../../OSS/transformers/src/transformers/models/zaya/modular_zaya.py#L53) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `ZayaConfig` (L53), `ZayaRotaryEmbedding` (L152), `ZayaRMSNorm` (L156), `ZayaCCAProjection` (L160), `ZayaQKNorm` (L277), `ZayaAttention` (L299), `ZayaDecoderLayer` (L367), `ZayaResidualScaling` (L410), `ZayaRouterMLP` (L425), `ZayaRouter` (L441), `ZayaExperts` (L504), `ZayaSparseMoeBlock` (L508) … 3 more top-level declarations. |
| [`tests/models/zaya/__init__.py`#L1](../../../../OSS/transformers/tests/models/zaya/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/zaya/test_modeling_zaya.py`#L39](../../../../OSS/transformers/tests/models/zaya/test_modeling_zaya.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ZayaModelTester` (L39), `ZayaModelTest` (L53), `ZayaIntegrationTest` (L277). |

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
