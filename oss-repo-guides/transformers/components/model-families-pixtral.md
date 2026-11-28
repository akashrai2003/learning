# Pixtral model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pixtral.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/pixtral.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Pixtral` (L19), `Notes` (L123), `PixtralVisionConfig` (L134), `MistralCommonBackend` (L138), `PixtralVisionModel` (L142), `PixtralImageProcessor` (L147). |
| [`src/transformers/models/pixtral/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pixtral/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pixtral/configuration_pixtral.py`#L24](../../../../OSS/transformers/src/transformers/models/pixtral/configuration_pixtral.py#L24) | Pixtral model configuration; key declarations: PixtralVisionConfig **Declarations:** `PixtralVisionConfig` (L24). |
| [`src/transformers/models/pixtral/convert_pixtral_weights_to_hf.py`#L86](../../../../OSS/transformers/src/transformers/models/pixtral/convert_pixtral_weights_to_hf.py#L86) | Python implementation/support module; key declarations: convert_mistral_tokenizer, permute_for_rope, convert_dictionary, convert_mistral_model, main **Declarations:** `convert_mistral_tokenizer` (L86), `permute_for_rope` (L100), `convert_dictionary` (L106), `convert_mistral_model` (L144), `main` (L212). |
| [`src/transformers/models/pixtral/image_processing_pil_pixtral.py`#L35](../../../../OSS/transformers/src/transformers/models/pixtral/image_processing_pil_pixtral.py#L35) | Image processor class for Pixtral.; key declarations: PixtralImageProcessorKwargs, _num_image_tokens, get_resize_output_image_size, PixtralImageProcessorPil **Declarations:** `PixtralImageProcessorKwargs` (L35), `_num_image_tokens` (L45), `get_resize_output_image_size` (L66), `PixtralImageProcessorPil` (L107). |
| [`src/transformers/models/pixtral/image_processing_pixtral.py`#L29](../../../../OSS/transformers/src/transformers/models/pixtral/image_processing_pixtral.py#L29) | Image processor class for Pixtral.; key declarations: _num_image_tokens, get_resize_output_image_size, PixtralImageProcessorKwargs, PixtralImageProcessor **Declarations:** `_num_image_tokens` (L29), `get_resize_output_image_size` (L49), `PixtralImageProcessorKwargs` (L89), `PixtralImageProcessor` (L99). |
| [`src/transformers/models/pixtral/modeling_pixtral.py`#L37](../../../../OSS/transformers/src/transformers/models/pixtral/modeling_pixtral.py#L37) | Generated/copy-linked implementation from `transformers.models.llama.modeling_llama.rotate_half`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.llama.modeling_llama.rotate_half`. **Declarations:** `PixtralVisionRotaryEmbedding` (L37), `rotate_half` (L98), `apply_rotary_pos_emb` (L107), `eager_attention_forward` (L133), `PixtralAttention` (L157), `PixtralMLP` (L224), `PixtralRMSNorm` (L241), `PixtralAttentionLayer` (L261), `PixtralTransformer` (L302), `PixtralPreTrainedModel` (L343), `generate_block_attention_mask` (L360), `PixtralVisionModel` (L378). |
| [`src/transformers/models/pixtral/processing_pixtral.py`#L39](../../../../OSS/transformers/src/transformers/models/pixtral/processing_pixtral.py#L39) | Processor class for Pixtral.; key declarations: PixtralProcessor **Declarations:** `PixtralProcessor` (L39). |
| [`tests/models/pixtral/__init__.py`](../../../../OSS/transformers/tests/models/pixtral/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pixtral/test_image_processing_pixtral.py`#L39](../../../../OSS/transformers/tests/models/pixtral/test_image_processing_pixtral.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PixtralImageProcessingTester` (L39), `PixtralImageProcessingTest` (L83). |
| [`tests/models/pixtral/test_modeling_pixtral.py`#L39](../../../../OSS/transformers/tests/models/pixtral/test_modeling_pixtral.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PixtralVisionModelTester` (L39), `PixtralVisionModelModelTest` (L102). |
| [`tests/models/pixtral/test_processing_pixtral.py`#L31](../../../../OSS/transformers/tests/models/pixtral/test_processing_pixtral.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PixtralProcessorTest` (L31). |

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
