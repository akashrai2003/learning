# Longt5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 6

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/longt5.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/longt5.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LongT5` (L18), `Overview` (L21), `Usage tips` (L43), `Resources` (L95), `LongT5Config` (L100), `LongT5Model` (L104). |
| [`src/transformers/models/longt5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/longt5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/longt5/configuration_longt5.py`#L24](../../../../OSS/transformers/src/transformers/models/longt5/configuration_longt5.py#L24) | LongT5 model configuration; key declarations: LongT5Config **Declarations:** `LongT5Config` (L24). |
| [`src/transformers/models/longt5/modeling_longt5.py`#L55](../../../../OSS/transformers/src/transformers/models/longt5/modeling_longt5.py#L55) | Generated/copy-linked implementation from `transformers.models.t5.modeling_t5.eager_attention_forward`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.t5.modeling_t5.eager_attention_forward`. **Declarations:** `eager_attention_forward` (L55), `_pad_to_multiple` (L90), `_split_into_blocks` (L106), `_concatenate_3_blocks` (L121), `_make_3block_relative_position_ids` (L146), `_mask_local_attention_mask` (L155), `_get_local_attention_mask` (L164), `_make_global_fixed_block_ids` (L180), `_make_side_relative_position_ids` (L229), `_create_global_aggregates` (L238), `LongT5LayerNorm` (L251), `LongT5DenseActDense` (L277) … 12 more top-level declarations. |
| [`tests/models/longt5/__init__.py`](../../../../OSS/transformers/tests/models/longt5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/longt5/test_modeling_longt5.py`#L43](../../../../OSS/transformers/tests/models/longt5/test_modeling_longt5.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LongT5ModelTester` (L43), `LongT5ModelTest` (L403), `LongT5TGlobalModelTester` (L676), `LongT5TGlobalModelTest` (L686), `LongT5EncoderOnlyModelTester` (L826), `LongT5EncoderOnlyModelTest` (L932), `LongT5EncoderOnlyTGlobalModelTester` (L1021), `LongT5EncoderOnlyTGlobalModelTest` (L1030), `use_task_specific_params` (L1105), `LongT5ModelIntegrationTests` (L1112). |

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

**Coverage note:** these 6 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
