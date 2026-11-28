# Swin2Sr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/swin2sr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/swin2sr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Swin2SR` (L18), `Overview` (L21), `Resources` (L40), `Swin2SRImageProcessor` (L46), `Swin2SRImageProcessorPil` (L51), `Swin2SRConfig` (L56). |
| [`src/transformers/models/swin2sr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/swin2sr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/swin2sr/configuration_swin2sr.py`#L24](../../../../OSS/transformers/src/transformers/models/swin2sr/configuration_swin2sr.py#L24) | Swin2SR Transformer model configuration; key declarations: Swin2SRConfig **Declarations:** `Swin2SRConfig` (L24). |
| [`src/transformers/models/swin2sr/convert_swin2sr_original_to_pytorch.py`#L27](../../../../OSS/transformers/src/transformers/models/swin2sr/convert_swin2sr_original_to_pytorch.py#L27) | Convert Swin2SR checkpoints from the original repository. URL: https://github.com/mv-lab/swin2sr; key declarations: get_config, rename_key, convert_state_dict, convert_swin2sr_checkpoint **Declarations:** `get_config` (L27), `rename_key` (L55), `convert_state_dict` (L126), `convert_swin2sr_checkpoint` (L162). |
| [`src/transformers/models/swin2sr/image_processing_pil_swin2sr.py`#L32](../../../../OSS/transformers/src/transformers/models/swin2sr/image_processing_pil_swin2sr.py#L32) | Image processor class for Swin2SR.; key declarations: Swin2SRImageProcessorKwargs, Swin2SRImageProcessorPil **Declarations:** `Swin2SRImageProcessorKwargs` (L32), `Swin2SRImageProcessorPil` (L42). |
| [`src/transformers/models/swin2sr/image_processing_swin2sr.py`#L31](../../../../OSS/transformers/src/transformers/models/swin2sr/image_processing_swin2sr.py#L31) | Image processor class for Swin2SR.; key declarations: Swin2SRImageProcessorKwargs, Swin2SRImageProcessor **Declarations:** `Swin2SRImageProcessorKwargs` (L31), `Swin2SRImageProcessor` (L41). |
| [`src/transformers/models/swin2sr/modeling_swin2sr.py`#L41](../../../../OSS/transformers/src/transformers/models/swin2sr/modeling_swin2sr.py#L41) | Generated/copy-linked implementation from `transformers.models.swin.modeling_swin.window_partition`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.swin.modeling_swin.window_partition`. **Declarations:** `Swin2SREncoderOutput` (L41), `window_partition` (L48), `window_reverse` (L61), `Swin2SREmbeddings` (L71), `Swin2SRPatchEmbeddings` (L101), `Swin2SRPatchUnEmbeddings` (L128), `Swin2SRPatchMerging` (L143), `Swin2SRSelfAttention` (L198), `Swin2SRSelfOutput` (L335), `Swin2SRAttention` (L349), `Swin2SRIntermediate` (L376), `Swin2SROutput` (L392) … 12 more top-level declarations. |
| [`tests/models/swin2sr/__init__.py`](../../../../OSS/transformers/tests/models/swin2sr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/swin2sr/test_image_processing_swin2sr.py`#L35](../../../../OSS/transformers/tests/models/swin2sr/test_image_processing_swin2sr.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Swin2SRImageProcessingTester` (L35), `Swin2SRImageProcessingTest` (L60). |
| [`tests/models/swin2sr/test_modeling_swin2sr.py`#L40](../../../../OSS/transformers/tests/models/swin2sr/test_modeling_swin2sr.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Swin2SRModelTester` (L40), `Swin2SRModelTest` (L146), `Swin2SRModelIntegrationTest` (L269). |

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
