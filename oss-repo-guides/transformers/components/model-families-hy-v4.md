# Hy V4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/hy_v4.md`#L28](../../../../OSS/transformers/docs/source/en/model_doc/hy_v4.md#L28) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Hy4-Preview` (L28), `Overview` (L30), `Usage example` (L52), `Tensor parallel: launch with `torchrun --nproc-per-node <world_size>`.` (L77), `Expert parallel: routed experts are split along the expert axis.` (L82), `HYV4Config` (L92). |
| [`src/transformers/models/hy_v4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/hy_v4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/hy_v4/configuration_hy_v4.py`#L29](../../../../OSS/transformers/src/transformers/models/hy_v4/configuration_hy_v4.py#L29) | n_group (`int`, *optional*, defaults to 1):
    Number of expert groups for routing. HYV4 selects experts globally, so this is 1 (one group holding every expert).
topk_group (`int`, *optional*, defaults to 1):
    Number; key declarations: HYV4Config **Declarations:** `HYV4Config` (L29). |
| [`src/transformers/models/hy_v4/modeling_hy_v4.py`#L47](../../../../OSS/transformers/src/transformers/models/hy_v4/modeling_hy_v4.py#L47) | Rotates half the hidden dims of the input.; key declarations: HYV4RMSNorm, HYV4UnweightedRMSNorm, HYV4RotaryEmbedding, rotate_half, apply_rotary_pos_emb, HYV4Indexer, repeat_kv, eager_attention_forward **Declarations:** `HYV4RMSNorm` (L47), `HYV4UnweightedRMSNorm` (L67), `HYV4RotaryEmbedding` (L77), `rotate_half` (L123), `apply_rotary_pos_emb` (L131), `HYV4Indexer` (L156), `repeat_kv` (L262), `eager_attention_forward` (L274), `HYV4Attention` (L305), `HYV4MLP` (L470), `HYV4TopkRouter` (L486), `HYV4Experts` (L528) … 7 more top-level declarations. |
| [`src/transformers/models/hy_v4/modular_hy_v4.py`#L59](../../../../OSS/transformers/src/transformers/models/hy_v4/modular_hy_v4.py#L59) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HYV4Config` (L59), `HYV4RMSNorm` (L187), `HYV4UnweightedRMSNorm` (L191), `HYV4RotaryEmbedding` (L197), `HYV4Indexer` (L201), `HYV4Attention` (L260), `HYV4MLP` (L357), `HYV4TopkRouter` (L361), `HYV4Experts` (L365), `HYV4MoE` (L369), `HYV4HyperConnection` (L373), `HYV4HyperHead` (L413) … 4 more top-level declarations. |
| [`tests/models/hy_v4/__init__.py`](../../../../OSS/transformers/tests/models/hy_v4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/hy_v4/test_modeling_hy_v4.py`#L30](../../../../OSS/transformers/tests/models/hy_v4/test_modeling_hy_v4.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HYV4ModelTester` (L30), `HYV4ModelTest` (L55). |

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
