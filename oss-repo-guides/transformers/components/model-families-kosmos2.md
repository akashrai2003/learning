# Kosmos2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/kosmos-2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/kosmos-2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `KOSMOS-2` (L18), `Overview` (L21), `Example` (L40), `Kosmos2Config` (L83), `Kosmos2TextConfig` (L87), `Kosmos2VisionConfig` (L90). |
| [`src/transformers/models/kosmos2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/kosmos2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/kosmos2/configuration_kosmos2.py`#L27](../../../../OSS/transformers/src/transformers/models/kosmos2/configuration_kosmos2.py#L27) | KOSMOS-2 model configuration; key declarations: Kosmos2TextConfig, Kosmos2VisionConfig, Kosmos2Config **Declarations:** `Kosmos2TextConfig` (L27), `Kosmos2VisionConfig` (L60), `Kosmos2Config` (L80). |
| [`src/transformers/models/kosmos2/convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py`#L35](../../../../OSS/transformers/src/transformers/models/kosmos2/convert_kosmos2_original_pytorch_checkpoint_to_pytorch.py#L35) | Python implementation/support module; key declarations: rename_key, convert_kosmos2_checkpoint_to_pytorch **Declarations:** `rename_key` (L35), `convert_kosmos2_checkpoint_to_pytorch` (L43). |
| [`src/transformers/models/kosmos2/modeling_kosmos2.py`#L58](../../../../OSS/transformers/src/transformers/models/kosmos2/modeling_kosmos2.py#L58) | PyTorch KOSMOS-2 model.; key declarations: Kosmos2PreTrainedModel, _expand_mask, _make_causal_mask, BaseModelOutputWithProjectionAttentions, Kosmos2ModelOutput, Kosmos2ForConditionalGenerationModelOutput, Kosmos2VisionEmbeddings, eager_attention_forward **Declarations:** `Kosmos2PreTrainedModel` (L58), `_expand_mask` (L117), `_make_causal_mask` (L131), `BaseModelOutputWithProjectionAttentions` (L148), `Kosmos2ModelOutput` (L163), `Kosmos2ForConditionalGenerationModelOutput` (L188), `Kosmos2VisionEmbeddings` (L212), `eager_attention_forward` (L296), `Kosmos2VisionAttention` (L318), `Kosmos2VisionMLP` (L382), `Kosmos2VisionEncoderLayer` (L398), `Kosmos2VisionEncoder` (L431) … 12 more top-level declarations. |
| [`src/transformers/models/kosmos2/processing_kosmos2.py`#L43](../../../../OSS/transformers/src/transformers/models/kosmos2/processing_kosmos2.py#L43) | Processor class for KOSMOS-2.; key declarations: DeprecatedKosmos2ImagesKwargs, DeprecatedKosmos2TextKwargs, Kosmos2ProcessorKwargs, Kosmos2Processor, coordinate_to_patch_index, patch_index_to_coordinate, extract_entities_with_patch_indices, adjust_entity_positions **Declarations:** `DeprecatedKosmos2ImagesKwargs` (L43), `DeprecatedKosmos2TextKwargs` (L63), `Kosmos2ProcessorKwargs` (L73), `Kosmos2Processor` (L94), `coordinate_to_patch_index` (L521), `patch_index_to_coordinate` (L552), `extract_entities_with_patch_indices` (L597), `adjust_entity_positions` (L655), `_cleanup_spaces` (L665), `clean_text_and_extract_entities_with_bboxes` (L686). |
| [`tests/models/kosmos2/__init__.py`](../../../../OSS/transformers/tests/models/kosmos2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/kosmos2/test_modeling_kosmos2.py`#L64](../../../../OSS/transformers/tests/models/kosmos2/test_modeling_kosmos2.py#L64) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kosmos2VisionModelTester` (L64), `Kosmos2TextModelTester` (L128), `Kosmos2ModelTester` (L200), `Kosmos2ModelTest` (L262), `prepare_img` (L491), `Kosmos2ModelIntegrationTest` (L500). |
| [`tests/models/kosmos2/test_processing_kosmos2.py`#L54](../../../../OSS/transformers/tests/models/kosmos2/test_processing_kosmos2.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kosmos2ProcessorTest` (L54). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
