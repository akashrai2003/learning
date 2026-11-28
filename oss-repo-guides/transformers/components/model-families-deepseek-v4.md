# Deepseek V4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deepseek_v4.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/deepseek_v4.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DeepSeek-V4` (L18), `Architecture (paper §2)` (L32), `Hybrid attention (§2.3)` (L34), `Manifold-Constrained Hyper-Connections (§2.2)` (L64), `MoE schedule (§2.1)` (L73), `Attention mask layout` (L92). |
| [`src/transformers/models/deepseek_v4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deepseek_v4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deepseek_v4/configuration_deepseek_v4.py`#L40](../../../../OSS/transformers/src/transformers/models/deepseek_v4/configuration_deepseek_v4.py#L40) | scoring_func (`str`):
    Router activation — `sqrtsoftplus`, `softmax`, or `sigmoid`.
rope_theta (`float`):
    RoPE base for the main self-attention rotary.
layer_types (`list[str]`):
    Per-layer attention schedule w; key declarations: DeepseekV4Config **Declarations:** `DeepseekV4Config` (L40). |
| [`src/transformers/models/deepseek_v4/modeling_deepseek_v4.py`#L45](../../../../OSS/transformers/src/transformers/models/deepseek_v4/modeling_deepseek_v4.py#L45) | Multi-layer-type rotary embedding (Laguna pattern: partial rotary on top of
Gemma3's per-layer-type buffers), specialised for V4's *interleaved* RoPE.
Interleaved RoPE: one `θ_i` per pair (`rope_head_dim // 2` entries),
; key declarations: DeepseekV4RMSNorm, DeepseekV4UnweightedRMSNorm, DeepseekV4RotaryEmbedding, DeepseekV4HCACache, DeepseekV4CSACache, DeepseekV4GroupedLinear, rotate_half, apply_rotary_pos_emb **Declarations:** `DeepseekV4RMSNorm` (L45), `DeepseekV4UnweightedRMSNorm` (L65), `DeepseekV4RotaryEmbedding` (L74), `DeepseekV4HCACache` (L154), `DeepseekV4CSACache` (L253), `DeepseekV4GroupedLinear` (L313), `rotate_half` (L345), `apply_rotary_pos_emb` (L352), `DeepseekV4HCACompressor` (L372), `DeepseekV4IndexerScorer` (L457), `DeepseekV4Indexer` (L473), `DeepseekV4CSACompressor` (L599) … 12 more top-level declarations. |
| [`src/transformers/models/deepseek_v4/modular_deepseek_v4.py`#L47](../../../../OSS/transformers/src/transformers/models/deepseek_v4/modular_deepseek_v4.py#L47) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `apply_rotary_pos_emb` (L47), `DeepseekV4RMSNorm` (L67), `DeepseekV4UnweightedRMSNorm` (L71), `DeepseekV4RotaryEmbedding` (L80), `DeepseekV4HCACache` (L131), `DeepseekV4CSACache` (L230), `DeepseekV4GroupedLinear` (L290), `DeepseekV4HCACompressor` (L322), `DeepseekV4IndexerScorer` (L407), `DeepseekV4Indexer` (L423), `DeepseekV4CSACompressor` (L549), `DeepseekV4Attention` (L671) … 11 more top-level declarations. |
| [`tests/models/deepseek_v4/__init__.py`](../../../../OSS/transformers/tests/models/deepseek_v4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deepseek_v4/test_modeling_deepseek_v4.py`#L50](../../../../OSS/transformers/tests/models/deepseek_v4/test_modeling_deepseek_v4.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_v4_chat` (L50), `DeepseekV4ModelTester` (L58), `DeepseekV4ModelTest` (L104), `DeepseekV4IntegrationTest` (L256), `_run_distributed_compile_worker` (L605), `_run_distributed_worker` (L633), `DeepseekV4FlashIntegrationTest` (L674), `DeepseekV4FlashBaseIntegrationTest` (L780). |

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
