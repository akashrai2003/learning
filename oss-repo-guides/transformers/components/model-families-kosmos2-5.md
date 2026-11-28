# Kosmos2 5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/kosmos2_5.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/kosmos2_5.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `KOSMOS-2.5` (L21), `sample image` (L53), `sample image` (L92), `bs = 1` (L96), `bs > 1, batch generation` (L104), `inputs = processor(text=[prompt, prompt], images=[image,image], return_tensors="pt").to(model.device)` (L105). |
| [`src/transformers/models/kosmos2_5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/kosmos2_5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/kosmos2_5/configuration_kosmos2_5.py`#L27](../../../../OSS/transformers/src/transformers/models/kosmos2_5/configuration_kosmos2_5.py#L27) | KOSMOS-2.5 model configuration; key declarations: Kosmos2_5TextConfig, Kosmos2_5VisionConfig, Kosmos2_5Config **Declarations:** `Kosmos2_5TextConfig` (L27), `Kosmos2_5VisionConfig` (L59), `Kosmos2_5Config` (L104). |
| [`src/transformers/models/kosmos2_5/convert_kosmos2_5.py`#L48](../../../../OSS/transformers/src/transformers/models/kosmos2_5/convert_kosmos2_5.py#L48) | Python implementation/support module; key declarations: rename_key, convert_kosmos2_5_checkpoint_to_pytorch **Declarations:** `rename_key` (L48), `convert_kosmos2_5_checkpoint_to_pytorch` (L56). |
| [`src/transformers/models/kosmos2_5/image_processing_kosmos2_5.py`#L28](../../../../OSS/transformers/src/transformers/models/kosmos2_5/image_processing_kosmos2_5.py#L28) | Image processor class for Kosmos2_5.; key declarations: Kosmos2_5ImageProcessorKwargs, torch_extract_patches, Kosmos2_5ImageProcessor **Declarations:** `Kosmos2_5ImageProcessorKwargs` (L28), `torch_extract_patches` (L42), `Kosmos2_5ImageProcessor` (L67). |
| [`src/transformers/models/kosmos2_5/image_processing_pil_kosmos2_5.py`#L33](../../../../OSS/transformers/src/transformers/models/kosmos2_5/image_processing_pil_kosmos2_5.py#L33) | Image processor class for Kosmos2_5.; key declarations: Kosmos2_5ImageProcessorKwargs, torch_extract_patches, Kosmos2_5ImageProcessorPil **Declarations:** `Kosmos2_5ImageProcessorKwargs` (L33), `torch_extract_patches` (L48), `Kosmos2_5ImageProcessorPil` (L74). |
| [`src/transformers/models/kosmos2_5/modeling_kosmos2_5.py`#L65](../../../../OSS/transformers/src/transformers/models/kosmos2_5/modeling_kosmos2_5.py#L65) | Generated/copy-linked implementation from `transformers.models.kosmos2.modeling_kosmos2._expand_mask`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.kosmos2.modeling_kosmos2._expand_mask`. **Declarations:** `Kosmos2_5PreTrainedModel` (L65), `_expand_mask` (L94), `Kosmos2_5BaseModelOutputWithPooling` (L253), `Kosmos2_5ModelOutput` (L267), `Kosmos2_5ForConditionalGenerationModelOutput` (L302), `Kosmos2_5LayerNorm` (L336), `Kosmos2_5VisionEmbeddings` (L363), `Kosmos2_5VisionMlp` (L395), `eager_attention_forward` (L427), `Kosmos2_5VisionAttention` (L451), `Kosmos2_5VisionLayer` (L507), `Kosmos2_5VisionEncoder` (L545) … 11 more top-level declarations. |
| [`src/transformers/models/kosmos2_5/processing_kosmos2_5.py`#L31](../../../../OSS/transformers/src/transformers/models/kosmos2_5/processing_kosmos2_5.py#L31) | Processor class for Kosmos2_5.; key declarations: Kosmos2_5Processor **Declarations:** `Kosmos2_5Processor` (L31). |
| [`tests/models/kosmos2_5/__init__.py`](../../../../OSS/transformers/tests/models/kosmos2_5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/kosmos2_5/test_image_processing_kosmos2_5.py`#L36](../../../../OSS/transformers/tests/models/kosmos2_5/test_image_processing_kosmos2_5.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kosmos2_5ImageProcessingTester` (L36), `Kosmos2_5ImageProcessingTest` (L57), `Kosmos2_5ImageProcessingTestFourChannels` (L294). |
| [`tests/models/kosmos2_5/test_modeling_kosmos2_5.py`#L60](../../../../OSS/transformers/tests/models/kosmos2_5/test_modeling_kosmos2_5.py#L60) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kosmos2_5VisionModelTester` (L60), `Kosmos2_5TextModelTester` (L123), `Kosmos2_5ModelTester` (L195), `Kosmos2_5ModelTest` (L291), `Kosmos2_5ModelIntegrationTest` (L528). |
| [`tests/models/kosmos2_5/test_processing_kosmos2_5.py`#L44](../../../../OSS/transformers/tests/models/kosmos2_5/test_processing_kosmos2_5.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Kosmos2_5ProcessorTest` (L44). |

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
