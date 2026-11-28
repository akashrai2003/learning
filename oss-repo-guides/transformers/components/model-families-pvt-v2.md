# Pvt V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pvt_v2.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/pvt_v2.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Pyramid Vision Transformer V2 (PVTv2)` (L14), `Overview` (L17), `Abstract from the paper` (L32), `Usage tips` (L38), `PvtV2Config` (L101), `PvtForImageClassification` (L105). |
| [`src/transformers/models/pvt_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pvt_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pvt_v2/configuration_pvt_v2.py`#L27](../../../../OSS/transformers/src/transformers/models/pvt_v2/configuration_pvt_v2.py#L27) | Pvt V2 model configuration; key declarations: PvtV2Config **Declarations:** `PvtV2Config` (L27). |
| [`src/transformers/models/pvt_v2/convert_pvt_v2_to_pytorch.py`#L35](../../../../OSS/transformers/src/transformers/models/pvt_v2/convert_pvt_v2_to_pytorch.py#L35) | Convert PvtV2 checkpoints from the original library.; key declarations: create_rename_keys, read_in_k_v, rename_key, prepare_img, convert_pvt_v2_checkpoint **Declarations:** `create_rename_keys` (L35), `read_in_k_v` (L150), `rename_key` (L171), `prepare_img` (L177), `convert_pvt_v2_checkpoint` (L185). |
| [`src/transformers/models/pvt_v2/modeling_pvt_v2.py`#L37](../../../../OSS/transformers/src/transformers/models/pvt_v2/modeling_pvt_v2.py#L37) | PyTorch PVTv2 model.; key declarations: PvtV2OverlapPatchEmbeddings, PvtV2DepthWiseConv, PvtV2SelfAttention, PvtV2ConvFeedForwardNetwork, PvtV2DropPath, PvtV2BlockLayer, PvtV2EncoderLayer, PvtV2Encoder **Declarations:** `PvtV2OverlapPatchEmbeddings` (L37), `PvtV2DepthWiseConv` (L65), `PvtV2SelfAttention` (L85), `PvtV2ConvFeedForwardNetwork` (L174), `PvtV2DropPath` (L206), `PvtV2BlockLayer` (L230), `PvtV2EncoderLayer` (L272), `PvtV2Encoder` (L317), `PvtV2PreTrainedModel` (L358), `PvtV2Model` (L381), `PvtV2ForImageClassification` (L431), `PvtV2Backbone` (L499). |
| [`tests/models/pvt_v2/__init__.py`](../../../../OSS/transformers/tests/models/pvt_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pvt_v2/test_modeling_pvt_v2.py`#L51](../../../../OSS/transformers/tests/models/pvt_v2/test_modeling_pvt_v2.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PvtV2ConfigTester` (L51), `PvtV2ModelTester` (L58), `prepare_img` (L127), `PvtV2ModelTest` (L133), `PvtV2ModelIntegrationTest` (L245), `PvtV2BackboneTest` (L317). |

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
