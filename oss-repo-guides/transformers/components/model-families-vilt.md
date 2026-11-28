# Vilt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vilt.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/vilt.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ViLT` (L18), `Overview` (L21), `Usage tips` (L46), `ViltConfig` (L58), `ViltImageProcessor` (L62), `ViltImageProcessorPil` (L67). |
| [`src/transformers/models/vilt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vilt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vilt/configuration_vilt.py`#L24](../../../../OSS/transformers/src/transformers/models/vilt/configuration_vilt.py#L24) | VilT model configuration; key declarations: ViltConfig **Declarations:** `ViltConfig` (L24). |
| [`src/transformers/models/vilt/convert_vilt_original_to_pytorch.py`#L44](../../../../OSS/transformers/src/transformers/models/vilt/convert_vilt_original_to_pytorch.py#L44) | Convert ViLT checkpoints from the original Github repository.; key declarations: create_rename_keys, read_in_q_k_v, remove_classification_head_, rename_key, convert_vilt_checkpoint **Declarations:** `create_rename_keys` (L44), `read_in_q_k_v` (L133), `remove_classification_head_` (L156), `rename_key` (L162), `convert_vilt_checkpoint` (L168). |
| [`src/transformers/models/vilt/image_processing_pil_vilt.py`#L45](../../../../OSS/transformers/src/transformers/models/vilt/image_processing_pil_vilt.py#L45) | Image processor class for Vilt.; key declarations: max_across_indices, make_pixel_mask, get_resize_output_image_size, ViltImageProcessorKwargs, ViltImageProcessorPil **Declarations:** `max_across_indices` (L45), `make_pixel_mask` (L52), `get_resize_output_image_size` (L70), `ViltImageProcessorKwargs` (L102), `ViltImageProcessorPil` (L113). |
| [`src/transformers/models/vilt/image_processing_vilt.py`#L41](../../../../OSS/transformers/src/transformers/models/vilt/image_processing_vilt.py#L41) | Image processor class for Vilt.; key declarations: ViltImageProcessorKwargs, ViltImageProcessor **Declarations:** `ViltImageProcessorKwargs` (L41), `ViltImageProcessor` (L52). |
| [`src/transformers/models/vilt/modeling_vilt.py`#L50](../../../../OSS/transformers/src/transformers/models/vilt/modeling_vilt.py#L50) | PyTorch ViLT model.; key declarations: ViltForImagesAndTextClassificationOutput, ViltEmbeddings, TextEmbeddings, ViltPatchEmbeddings, ViltSelfAttention, ViltSelfOutput, ViltAttention, ViltIntermediate **Declarations:** `ViltForImagesAndTextClassificationOutput` (L50), `ViltEmbeddings` (L68), `TextEmbeddings` (L222), `ViltPatchEmbeddings` (L272), `ViltSelfAttention` (L303), `ViltSelfOutput` (L355), `ViltAttention` (L372), `ViltIntermediate` (L388), `ViltOutput` (L404), `ViltLayer` (L417), `ViltEncoder` (L454), `ViltPreTrainedModel` (L496) … 9 more top-level declarations. |
| [`src/transformers/models/vilt/processing_vilt.py`#L24](../../../../OSS/transformers/src/transformers/models/vilt/processing_vilt.py#L24) | Processor class for ViLT.; key declarations: ViltProcessor **Declarations:** `ViltProcessor` (L24). |
| [`tests/models/vilt/__init__.py`](../../../../OSS/transformers/tests/models/vilt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vilt/test_image_processing_vilt.py`#L30](../../../../OSS/transformers/tests/models/vilt/test_image_processing_vilt.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ViltImageProcessingTester` (L30), `ViltImageProcessingTest` (L87). |
| [`tests/models/vilt/test_modeling_vilt.py`#L50](../../../../OSS/transformers/tests/models/vilt/test_modeling_vilt.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ViltModelTester` (L50), `ViltModelTest` (L215), `ViltForImagesAndTextClassificationModelTest` (L526), `prepare_img` (L543), `ViltModelIntegrationTest` (L550). |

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
