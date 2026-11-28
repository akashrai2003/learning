# Seggpt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/seggpt.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/seggpt.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SegGPT` (L18), `Overview` (L21), `Number of labels in FoodSeg103 (not including background)` (L51), `SegGptConfig` (L77), `SegGptImageProcessor` (L81), `SegGptImageProcessorPil` (L87). |
| [`src/transformers/models/seggpt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/seggpt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/seggpt/configuration_seggpt.py`#L24](../../../../OSS/transformers/src/transformers/models/seggpt/configuration_seggpt.py#L24) | SegGpt model configuration; key declarations: SegGptConfig **Declarations:** `SegGptConfig` (L24). |
| [`src/transformers/models/seggpt/convert_seggpt_to_hf.py`#L35](../../../../OSS/transformers/src/transformers/models/seggpt/convert_seggpt_to_hf.py#L35) | Convert SegGPT checkpoints from the original repository.

URL: https://github.com/baaivision/Painter/tree/main/SegGPT; key declarations: create_rename_keys, rename_key, prepare_input, convert_seggpt_checkpoint **Declarations:** `create_rename_keys` (L35), `rename_key` (L86), `prepare_input` (L92), `convert_seggpt_checkpoint` (L114). |
| [`src/transformers/models/seggpt/image_processing_pil_seggpt.py`#L39](../../../../OSS/transformers/src/transformers/models/seggpt/image_processing_pil_seggpt.py#L39) | Image processor class for SegGPT.; key declarations: SegGptImageProcessorKwargs, build_palette, SegGptImageProcessorPil **Declarations:** `SegGptImageProcessorKwargs` (L39), `build_palette` (L54), `SegGptImageProcessorPil` (L75). |
| [`src/transformers/models/seggpt/image_processing_seggpt.py`#L41](../../../../OSS/transformers/src/transformers/models/seggpt/image_processing_seggpt.py#L41) | Image processor class for SegGPT.; key declarations: build_palette, SegGptImageProcessorKwargs, SegGptImageProcessor **Declarations:** `build_palette` (L41), `SegGptImageProcessorKwargs` (L61), `SegGptImageProcessor` (L74). |
| [`src/transformers/models/seggpt/modeling_seggpt.py`#L40](../../../../OSS/transformers/src/transformers/models/seggpt/modeling_seggpt.py#L40) | Generated/copy-linked implementation from `transformers.models.sam.modeling_sam.SamPatchEmbeddings with Sam->SegGpt`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.sam.modeling_sam.SamPatchEmbeddings with Sam->SegGpt`. **Declarations:** `SegGptEncoderOutput` (L40), `SegGptImageSegmentationOutput` (L68), `SegGptPatchEmbeddings` (L89), `SegGptEmbeddings` (L124), `SegGptAttention` (L209), `SegGptMlp` (L352), `SegGptDropPath` (L367), `SegGptLayer` (L391), `SegGptEncoder` (L438), `SegGptLayerNorm` (L499), `SegGptDecoderHead` (L525), `SegGptDecoder` (L549) … 6 more top-level declarations. |
| [`tests/models/seggpt/__init__.py`](../../../../OSS/transformers/tests/models/seggpt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/seggpt/test_image_processing_seggpt.py`#L40](../../../../OSS/transformers/tests/models/seggpt/test_image_processing_seggpt.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SegGptImageProcessingTester` (L40), `prepare_mask` (L75), `prepare_img` (L80), `SegGptImageProcessingTest` (L89). |
| [`tests/models/seggpt/test_modeling_seggpt.py`#L50](../../../../OSS/transformers/tests/models/seggpt/test_modeling_seggpt.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SegGptModelTester` (L50), `SegGptModelTest` (L163), `prepare_img` (L323), `prepare_bool_masked_pos` (L330), `SegGptModelIntegrationTest` (L346). |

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
