# Poolformer model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/poolformer.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/poolformer.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PoolFormer` (L18), `Overview` (L21), `Usage tips` (L35), `Resources` (L49), `PoolFormerConfig` (L60), `PoolFormerImageProcessor` (L64). |
| [`src/transformers/models/poolformer/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/poolformer/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/poolformer/configuration_poolformer.py`#L24](../../../../OSS/transformers/src/transformers/models/poolformer/configuration_poolformer.py#L24) | PoolFormer model configuration; key declarations: PoolFormerConfig **Declarations:** `PoolFormerConfig` (L24). |
| [`src/transformers/models/poolformer/convert_poolformer_original_to_pytorch.py`#L35](../../../../OSS/transformers/src/transformers/models/poolformer/convert_poolformer_original_to_pytorch.py#L35) | Convert PoolFormer checkpoints from the original repository. URL: https://github.com/sail-sg/poolformer; key declarations: replace_key_with_offset, rename_keys, prepare_img, convert_poolformer_checkpoint **Declarations:** `replace_key_with_offset` (L35), `rename_keys` (L49), `prepare_img` (L85), `convert_poolformer_checkpoint` (L93). |
| [`src/transformers/models/poolformer/image_processing_pil_poolformer.py`#L33](../../../../OSS/transformers/src/transformers/models/poolformer/image_processing_pil_poolformer.py#L33) | Image processor class for PoolFormer.; key declarations: PoolFormerImageProcessorKwargs, PoolFormerImageProcessorPil **Declarations:** `PoolFormerImageProcessorKwargs` (L33), `PoolFormerImageProcessorPil` (L43). |
| [`src/transformers/models/poolformer/image_processing_poolformer.py`#L33](../../../../OSS/transformers/src/transformers/models/poolformer/image_processing_poolformer.py#L33) | Image processor class for PoolFormer.; key declarations: PoolFormerImageProcessorKwargs, PoolFormerImageProcessor **Declarations:** `PoolFormerImageProcessorKwargs` (L33), `PoolFormerImageProcessor` (L43). |
| [`src/transformers/models/poolformer/modeling_poolformer.py`#L32](../../../../OSS/transformers/src/transformers/models/poolformer/modeling_poolformer.py#L32) | Generated/copy-linked implementation from `transformers.models.swin.modular_swin.SwinDropPath with SwinDropPath->PoolFormerDropPath`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.swin.modular_swin.SwinDropPath with SwinDropPath->PoolFormerDropPath`. **Declarations:** `PoolFormerEmbeddings` (L32), `PoolFormerGroupNorm` (L52), `PoolFormerPooling` (L61), `PoolFormerDropPath` (L71), `PoolFormerOutput` (L95), `PoolFormerLayer` (L116), `PoolFormerEncoder` (L167), `PoolFormerPreTrainedModel` (L234), `PoolFormerModel` (L251), `PoolFormerFinalPooler` (L300), `PoolFormerForImageClassification` (L315). |
| [`tests/models/poolformer/__init__.py`](../../../../OSS/transformers/tests/models/poolformer/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/poolformer/test_image_processing_poolformer.py`#L22](../../../../OSS/transformers/tests/models/poolformer/test_image_processing_poolformer.py#L22) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PoolFormerImageProcessingTester` (L22), `PoolFormerImageProcessingTest` (L33), `PoolFormerImageProcessingNoCropPctTest` (L41). |
| [`tests/models/poolformer/test_modeling_poolformer.py`#L40](../../../../OSS/transformers/tests/models/poolformer/test_modeling_poolformer.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PoolFormerConfigTester` (L40), `PoolFormerModelTester` (L47), `PoolFormerModelTest` (L111), `prepare_img` (L207), `PoolFormerModelIntegrationTest` (L213). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
