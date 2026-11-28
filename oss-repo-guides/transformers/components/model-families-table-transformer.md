# Table Transformer model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/table-transformer.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/table-transformer.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Table Transformer` (L18), `Overview` (L21), `Resources` (L53), `TableTransformerConfig` (L60), `TableTransformerModel` (L64), `TableTransformerForObjectDetection` (L69). |
| [`src/transformers/models/table_transformer/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/table_transformer/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/table_transformer/configuration_table_transformer.py`#L25](../../../../OSS/transformers/src/transformers/models/table_transformer/configuration_table_transformer.py#L25) | Table Transformer model configuration; key declarations: TableTransformerConfig **Declarations:** `TableTransformerConfig` (L25). |
| [`src/transformers/models/table_transformer/convert_table_transformer_to_hf.py`#L113](../../../../OSS/transformers/src/transformers/models/table_transformer/convert_table_transformer_to_hf.py#L113) | Convert Table Transformer checkpoints with timm-backbone.

URL: https://github.com/microsoft/table-transformer; key declarations: rename_key, rename_backbone_keys, read_in_q_k_v, resize, normalize, convert_table_transformer_checkpoint **Declarations:** `rename_key` (L113), `rename_backbone_keys` (L118), `read_in_q_k_v` (L130), `resize` (L171), `normalize` (L181), `convert_table_transformer_checkpoint` (L188). |
| [`src/transformers/models/table_transformer/convert_table_transformer_to_hf_no_timm.py`#L35](../../../../OSS/transformers/src/transformers/models/table_transformer/convert_table_transformer_to_hf_no_timm.py#L35) | Convert Table Transformer checkpoints with native (Transformers) backbone.

URL: https://github.com/microsoft/table-transformer; key declarations: create_rename_keys, rename_key, read_in_q_k_v, resize, normalize, convert_table_transformer_checkpoint **Declarations:** `create_rename_keys` (L35), `rename_key` (L236), `read_in_q_k_v` (L241), `resize` (L284), `normalize` (L294), `convert_table_transformer_checkpoint` (L301). |
| [`src/transformers/models/table_transformer/modeling_table_transformer.py`#L49](../../../../OSS/transformers/src/transformers/models/table_transformer/modeling_table_transformer.py#L49) | Generated/copy-linked implementation from `transformers.models.detr.modeling_detr.DetrDecoderOutput with DETR->TABLE_TRANSFORMER,Detr->TableTransformer`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.detr.modeling_detr.DetrDecoderOutput with DETR->TABLE_TRANSFORMER,Detr->TableTransformer`. **Declarations:** `TableTransformerDecoderOutput` (L49), `TableTransformerModelOutput` (L68), `TableTransformerObjectDetectionOutput` (L85), `TableTransformerFrozenBatchNorm2d` (L123), `replace_batch_norm` (L163), `TableTransformerConvEncoder` (L188), `TableTransformerConvModel` (L241), `TableTransformerSinePositionEmbedding` (L263), `TableTransformerLearnedPositionEmbedding` (L301), `build_position_encoding` (L325), `TableTransformerAttention` (L339), `TableTransformerEncoderLayer` (L472) … 7 more top-level declarations. |
| [`tests/models/table_transformer/__init__.py`](../../../../OSS/transformers/tests/models/table_transformer/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/table_transformer/test_modeling_table_transformer.py`#L43](../../../../OSS/transformers/tests/models/table_transformer/test_modeling_table_transformer.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TableTransformerModelTester` (L43), `TableTransformerModelTest` (L191), `prepare_img` (L523), `TableTransformerModelIntegrationTests` (L531). |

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
