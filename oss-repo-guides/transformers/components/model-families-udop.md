# Udop model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/udop.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/udop.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `UDOP` (L14), `Overview` (L17), `Usage tips` (L31), `Document can be a png, jpg, etc. PDFs must be converted to images.` (L56), `Resources` (L72), `UdopConfig` (L82). |
| [`src/transformers/models/udop/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/udop/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/udop/configuration_udop.py`#L24](../../../../OSS/transformers/src/transformers/models/udop/configuration_udop.py#L24) | UDOP model configuration; key declarations: UdopConfig **Declarations:** `UdopConfig` (L24). |
| [`src/transformers/models/udop/convert_udop_to_hf.py`#L33](../../../../OSS/transformers/src/transformers/models/udop/convert_udop_to_hf.py#L33) | Convert UDOP checkpoints from the original repository. URL: https://github.com/microsoft/i-Code/tree/main/i-Code-Doc; key declarations: original_transform, get_image, prepare_dummy_inputs, convert_udop_checkpoint **Declarations:** `original_transform` (L33), `get_image` (L46), `prepare_dummy_inputs` (L55), `convert_udop_checkpoint` (L90). |
| [`src/transformers/models/udop/modeling_udop.py`#L59](../../../../OSS/transformers/src/transformers/models/udop/modeling_udop.py#L59) | Generated/copy-linked implementation from `transformers.models.t5.modeling_t5.eager_attention_forward`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.t5.modeling_t5.eager_attention_forward`. **Declarations:** `eager_attention_forward` (L59), `BaseModelOutputWithAttentionMask` (L98), `get_visual_bbox` (L136), `pad_sequence` (L159), `combine_image_text_embeddings` (L172), `UdopPatchEmbeddings` (L256), `UdopLayerNorm` (L286), `UdopDenseActDense` (L312), `UdopDenseGatedActDense` (L335), `UdopLayerFF` (L365), `UdopAttention` (L384), `UdopLayerSelfAttention` (L582) … 12 more top-level declarations. |
| [`src/transformers/models/udop/processing_udop.py`#L31](../../../../OSS/transformers/src/transformers/models/udop/processing_udop.py#L31) | Processor class for UDOP.; key declarations: DeprecatedUdopTextKwargs, DeprecatedUdopProcessorKwargs, UdopProcessor **Declarations:** `DeprecatedUdopTextKwargs` (L31), `DeprecatedUdopProcessorKwargs` (L45), `UdopProcessor` (L50). |
| [`src/transformers/models/udop/tokenization_udop.py`#L139](../../../../OSS/transformers/src/transformers/models/udop/tokenization_udop.py#L139) | Tokenization classes for UDOP model.; key declarations: UdopTokenizer **Declarations:** `UdopTokenizer` (L139). |
| [`tests/models/udop/__init__.py`](../../../../OSS/transformers/tests/models/udop/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/udop/test_modeling_udop.py`#L46](../../../../OSS/transformers/tests/models/udop/test_modeling_udop.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UdopModelTester` (L46), `UdopModelTest` (L262), `UdopEncoderOnlyModelTester` (L417), `UdopEncoderOnlyModelTest` (L553), `UdopModelIntegrationTests` (L618). |
| [`tests/models/udop/test_processing_udop.py`#L46](../../../../OSS/transformers/tests/models/udop/test_processing_udop.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UdopProcessorTest` (L46), `UdopProcessorIntegrationTests` (L134). |
| [`tests/models/udop/test_tokenization_udop.py`#L52](../../../../OSS/transformers/tests/models/udop/test_tokenization_udop.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UdopTokenizationTest` (L52). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
