# Exaone4 5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/exaone4_5.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/exaone4_5.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `EXAONE 4.5` (L18), `Overview` (L20), `Usage tips` (L33), `Exaone4_5_Config` (L95), `Exaone4_5_VisionConfig` (L99), `Exaone4_5_Processor` (L103). |
| [`src/transformers/models/exaone4_5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/exaone4_5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/exaone4_5/configuration_exaone4_5.py`#L30](../../../../OSS/transformers/src/transformers/models/exaone4_5/configuration_exaone4_5.py#L30) | window_size (`int`, *optional*, defaults to 11):
    Size of windows.
out_hidden_size (`int`, *optional*, defaults to 3584):
    The output hidden size of the vision model.
fullatt_block_indexes (`int`, *optional*, defau; key declarations: Exaone4_5_VisionConfig, Exaone4_5_Config **Declarations:** `Exaone4_5_VisionConfig` (L30), `Exaone4_5_Config` (L64). |
| [`src/transformers/models/exaone4_5/modeling_exaone4_5.py`#L53](../../../../OSS/transformers/src/transformers/models/exaone4_5/modeling_exaone4_5.py#L53) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: Exaone4_5_PatchEmbed, Exaone4_5_VisionRotaryEmbedding, Exaone4_5_RMSNorm, Exaone4_5_PatchMerger, rotate_half, apply_rotary_pos_emb_vision, repeat_kv, eager_attention_forward **Declarations:** `Exaone4_5_PatchEmbed` (L53), `Exaone4_5_VisionRotaryEmbedding` (L79), `Exaone4_5_RMSNorm` (L140), `Exaone4_5_PatchMerger` (L160), `rotate_half` (L176), `apply_rotary_pos_emb_vision` (L183), `repeat_kv` (L197), `eager_attention_forward` (L209), `Exaone4_5_VisionAttention` (L234), `Exaone4_5_MLP` (L323), `Exaone4_5_VisionBlock` (L337), `apply_rotary_pos_emb` (L368) … 6 more top-level declarations. |
| [`src/transformers/models/exaone4_5/modular_exaone4_5.py`#L58](../../../../OSS/transformers/src/transformers/models/exaone4_5/modular_exaone4_5.py#L58) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Exaone4_5_VisionConfig` (L58), `Exaone4_5_Config` (L76), `Exaone4_5_PatchEmbed` (L97), `Exaone4_5_VisionRotaryEmbedding` (L101), `Exaone4_5_PatchMerger` (L105), `Exaone4_5_VisionAttention` (L109), `Exaone4_5_MLP` (L191), `Exaone4_5_VisionBlock` (L195), `Exaone4_5_PreTrainedModel` (L199), `Exaone4_5_VisionModel` (L205), `Exaone4_5_Model` (L227), `Exaone4_5_ForConditionalGeneration` (L322) … 1 more top-level declarations. |
| [`src/transformers/models/exaone4_5/processing_exaone4_5.py`#L27](../../../../OSS/transformers/src/transformers/models/exaone4_5/processing_exaone4_5.py#L27) | Python implementation/support module; key declarations: Exaone4_5_Processor **Declarations:** `Exaone4_5_Processor` (L27). |
| [`tests/models/exaone4_5/__init__.py`](../../../../OSS/transformers/tests/models/exaone4_5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/exaone4_5/test_modeling_exaone4_5.py`#L45](../../../../OSS/transformers/tests/models/exaone4_5/test_modeling_exaone4_5.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Exaone4_5_ModelTester` (L45), `Exaone4_5_ModelTest` (L101), `Exaone4_5_IntegrationTest` (L114). |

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
