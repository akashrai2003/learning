# Donut model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/donut.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/donut.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the **Headings:** `Donut` (L18), `pip install datasets` (L35), `pip install datasets` (L54), `pip install datasets torchao` (L86), `Notes` (L111), `DonutSwinConfig` (L196). |
| [`src/transformers/models/donut/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/donut/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/donut/configuration_donut_swin.py`#L24](../../../../OSS/transformers/src/transformers/models/donut/configuration_donut_swin.py#L24) | Donut Swin Transformer model configuration; key declarations: DonutSwinConfig **Declarations:** `DonutSwinConfig` (L24). |
| [`src/transformers/models/donut/convert_donut_to_pytorch.py`#L34](../../../../OSS/transformers/src/transformers/models/donut/convert_donut_to_pytorch.py#L34) | Convert Donut checkpoints using the original `donut-python` library. URL: https://github.com/clovaai/donut; key declarations: get_configs, rename_key, convert_state_dict, convert_donut_checkpoint **Declarations:** `get_configs` (L34), `rename_key` (L61), `convert_state_dict` (L94), `convert_donut_checkpoint` (L134). |
| [`src/transformers/models/donut/image_processing_donut.py`#L33](../../../../OSS/transformers/src/transformers/models/donut/image_processing_donut.py#L33) | Image processor class for Donut.; key declarations: DonutImageProcessorKwargs, DonutImageProcessor **Declarations:** `DonutImageProcessorKwargs` (L33), `DonutImageProcessor` (L46). |
| [`src/transformers/models/donut/image_processing_pil_donut.py`#L33](../../../../OSS/transformers/src/transformers/models/donut/image_processing_pil_donut.py#L33) | Image processor class for Donut.; key declarations: DonutImageProcessorKwargs, DonutImageProcessorPil **Declarations:** `DonutImageProcessorKwargs` (L33), `DonutImageProcessorPil` (L46). |
| [`src/transformers/models/donut/modeling_donut_swin.py`#L44](../../../../OSS/transformers/src/transformers/models/donut/modeling_donut_swin.py#L44) | Generated/copy-linked implementation from `transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->DonutSwin`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->DonutSwin`. **Declarations:** `DonutSwinEncoderOutput` (L44), `DonutSwinModelOutput` (L67), `DonutSwinImageClassifierOutput` (L93), `window_partition` (L115), `window_reverse` (L128), `DonutSwinEmbeddings` (L139), `DonutSwinPatchEmbeddings` (L232), `DonutSwinPatchMerging` (L275), `DonutSwinSelfAttention` (L316), `DonutSwinSelfOutput` (L410), `DonutSwinAttention` (L424), `DonutSwinIntermediate` (L443) … 8 more top-level declarations. |
| [`src/transformers/models/donut/processing_donut.py`#L31](../../../../OSS/transformers/src/transformers/models/donut/processing_donut.py#L31) | Processor class for Donut.; key declarations: DonutProcessor **Declarations:** `DonutProcessor` (L31). |
| [`tests/models/donut/__init__.py`](../../../../OSS/transformers/tests/models/donut/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/donut/test_image_processing_donut.py`#L34](../../../../OSS/transformers/tests/models/donut/test_image_processing_donut.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DonutImageProcessingTester` (L34), `DonutImageProcessingTest` (L44), `DonutImageProcessingAlignAxisTest` (L171). |
| [`tests/models/donut/test_modeling_donut_swin.py`#L35](../../../../OSS/transformers/tests/models/donut/test_modeling_donut_swin.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DonutSwinModelTester` (L35), `DonutSwinModelTest` (L162). |
| [`tests/models/donut/test_processing_donut.py`#L23](../../../../OSS/transformers/tests/models/donut/test_processing_donut.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DonutProcessorTest` (L23). |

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

**Coverage note:** these 12 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
