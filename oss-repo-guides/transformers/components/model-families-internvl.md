# Internvl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/internvl.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/internvl.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `InternVL` (L25), `Usage example` (L47), `Inference with Pipeline` (L49), `Inference on a single image` (L76), `Text-only generation` (L111), `Batched image and text inputs` (L142). |
| [`src/transformers/models/internvl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/internvl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/internvl/configuration_internvl.py`#L25](../../../../OSS/transformers/src/transformers/models/internvl/configuration_internvl.py#L25) | projection_dropout (`float`, *optional*, defaults to 0.0):
    Dropout probability for the projection layer.
norm_type (`str`, *optional*, defaults to `"layer_norm"`):
    The type of normalization to use in the encoder.; key declarations: InternVLVisionConfig, InternVLConfig **Declarations:** `InternVLVisionConfig` (L25), `InternVLConfig` (L88). |
| [`src/transformers/models/internvl/convert_internvl_weights_to_hf.py`#L126](../../../../OSS/transformers/src/transformers/models/internvl/convert_internvl_weights_to_hf.py#L126) | Determine the type of language model (either 'qwen2' or 'llama') based on a given model path.; key declarations: get_lm_type, convert_old_keys_to_new_keys, load_original_state_dict, get_internvl_config, write_model, write_tokenizer, write_image_processor, main **Declarations:** `get_lm_type` (L126), `convert_old_keys_to_new_keys` (L149), `load_original_state_dict` (L185), `get_internvl_config` (L196), `write_model` (L234), `write_tokenizer` (L346), `write_image_processor` (L400), `main` (L418). |
| [`src/transformers/models/internvl/modeling_internvl.py`#L55](../../../../OSS/transformers/src/transformers/models/internvl/modeling_internvl.py#L55) | Attention Class for InternVL Vision Encoder; key declarations: InternVLVisionRMSNorm, eager_attention_forward, InternVLVisionAttention, InternVLVisionModelOutputWithPooling, InternVLVisionPatchEmbeddings, InternVLVisionEmbeddings, InternVLVisionMLP, InternVLVisionLayer **Declarations:** `InternVLVisionRMSNorm` (L55), `eager_attention_forward` (L75), `InternVLVisionAttention` (L101), `InternVLVisionModelOutputWithPooling` (L180), `InternVLVisionPatchEmbeddings` (L189), `InternVLVisionEmbeddings` (L226), `InternVLVisionMLP` (L320), `InternVLVisionLayer` (L338), `InternVLVisionEncoder` (L384), `InternVLVisionPreTrainedModel` (L404), `InternVLVisionModel` (L436), `InternVLPreTrainedModel` (L478) … 5 more top-level declarations. |
| [`src/transformers/models/internvl/modular_internvl.py`#L47](../../../../OSS/transformers/src/transformers/models/internvl/modular_internvl.py#L47) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `eager_attention_forward` (L47), `InternVLVisionRMSNorm` (L73), `InternVLVisionAttention` (L77), `InternVLVisionModelOutputWithPooling` (L137), `InternVLVisionPatchEmbeddings` (L146), `InternVLVisionEmbeddings` (L183), `InternVLVisionMLP` (L277), `InternVLVisionLayer` (L284), `InternVLVisionEncoder` (L330), `InternVLVisionPreTrainedModel` (L350), `InternVLVisionModel` (L382), `InternVLPreTrainedModel` (L423) … 5 more top-level declarations. |
| [`src/transformers/models/internvl/processing_internvl.py`#L29](../../../../OSS/transformers/src/transformers/models/internvl/processing_internvl.py#L29) | Python implementation/support module; key declarations: InternVLProcessor **Declarations:** `InternVLProcessor` (L29). |
| [`src/transformers/models/internvl/video_processing_internvl.py`#L27](../../../../OSS/transformers/src/transformers/models/internvl/video_processing_internvl.py#L27) | Fast Video processor class for InternVL.; key declarations: InternVLVideoProcessorInitKwargs, InternVLVideoProcessor **Declarations:** `InternVLVideoProcessorInitKwargs` (L27), `InternVLVideoProcessor` (L38). |
| [`tests/models/internvl/__init__.py`](../../../../OSS/transformers/tests/models/internvl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/internvl/test_modeling_internvl.py`#L59](../../../../OSS/transformers/tests/models/internvl/test_modeling_internvl.py#L59) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InternVLVisionText2TextModelTester` (L59), `InternVLModelTest` (L184), `InternVLQwen2IntegrationTest` (L222), `InternVLLlamaIntegrationTest` (L639). |
| [`tests/models/internvl/test_processing_internvl.py`#L31](../../../../OSS/transformers/tests/models/internvl/test_processing_internvl.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `InternVLProcessorTest` (L31). |
| [`tests/models/internvl/test_video_processing_internvl.py`#L29](../../../../OSS/transformers/tests/models/internvl/test_video_processing_internvl.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InternVLVideoProcessingTester` (L29), `InternVLVideoProcessingTest` (L87). |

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
