# Ovis2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/ovis2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/ovis2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Ovis2` (L18), `Overview` (L20), `Usage example` (L32), `Ovis2Config` (L77), `Ovis2VisionConfig` (L81), `Ovis2Model` (L85). |
| [`src/transformers/models/ovis2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/ovis2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/ovis2/configuration_ovis2.py`#L25](../../../../OSS/transformers/src/transformers/models/ovis2/configuration_ovis2.py#L25) | hidden_stride (`int`, *optional*, defaults to 1):
    The stride of the hidden layer in the Vision Transformer.
num_visual_indicator_tokens (`int`, *optional*, defaults to 5):
    Number of visual indicator tokens.
token; key declarations: Ovis2VisionConfig, Ovis2Config **Declarations:** `Ovis2VisionConfig` (L25), `Ovis2Config` (L59). |
| [`src/transformers/models/ovis2/convert_ovis2_weights_to_hf.py`#L113](../../../../OSS/transformers/src/transformers/models/ovis2/convert_ovis2_weights_to_hf.py#L113) | Create and configure a tokenizer for the Ovis2 model.

Args:
    model_name_or_path: Path to the source model or tokenizer
    save_dir: Directory to save the tokenizer to

Returns:
    The configured tokenizer; key declarations: create_tokenizer, create_image_processor, extract_vision_config_from_original, get_ovis2_config, load_orig_state_dict, convert_orig2hf, convert_model, main **Declarations:** `create_tokenizer` (L113), `create_image_processor` (L134), `extract_vision_config_from_original` (L151), `get_ovis2_config` (L185), `load_orig_state_dict` (L216), `convert_orig2hf` (L235), `convert_model` (L277), `main` (L309). |
| [`src/transformers/models/ovis2/image_processing_ovis2.py`#L37](../../../../OSS/transformers/src/transformers/models/ovis2/image_processing_ovis2.py#L37) | Image processor class for OVIS2.; key declarations: get_all_supported_aspect_ratios, get_optimal_tiled_canvas, compute_patch_covering_area, split_image_into_grid, get_min_tile_covering_grid, Ovis2ImageProcessorKwargs, Ovis2ImageProcessor **Declarations:** `get_all_supported_aspect_ratios` (L37), `get_optimal_tiled_canvas` (L48), `compute_patch_covering_area` (L75), `split_image_into_grid` (L85), `get_min_tile_covering_grid` (L101), `Ovis2ImageProcessorKwargs` (L127), `Ovis2ImageProcessor` (L151). |
| [`src/transformers/models/ovis2/image_processing_pil_ovis2.py`#L37](../../../../OSS/transformers/src/transformers/models/ovis2/image_processing_pil_ovis2.py#L37) | PIL Image processor class for OVIS2.; key declarations: Ovis2ImageProcessorKwargs, get_all_supported_aspect_ratios, compute_patch_covering_area, split_image_into_grid, get_min_tile_covering_grid, get_optimal_tiled_canvas, Ovis2ImageProcessorPil **Declarations:** `Ovis2ImageProcessorKwargs` (L37), `get_all_supported_aspect_ratios` (L62), `compute_patch_covering_area` (L73), `split_image_into_grid` (L84), `get_min_tile_covering_grid` (L101), `get_optimal_tiled_canvas` (L129), `Ovis2ImageProcessorPil` (L157). |
| [`src/transformers/models/ovis2/modeling_ovis2.py`#L55](../../../../OSS/transformers/src/transformers/models/ovis2/modeling_ovis2.py#L55) | visual_indicator_features (`torch.Tensor` of shape `(batch_size, visual_indicator_size)`):
    Visual indicator features extracted from the model, which can be used for auxiliary tasks or further processing.; key declarations: BaseModelOutputWithVisualIndicatorFeatures, Ovis2ModelOutputWithPast, Ovis2CausalLMOutputWithPast, Ovis2RMSNorm, Ovis2VisionMLP, Ovis2VisionEmbeddings, eager_attention_forward, Ovis2VisionAttention **Declarations:** `BaseModelOutputWithVisualIndicatorFeatures` (L55), `Ovis2ModelOutputWithPast` (L66), `Ovis2CausalLMOutputWithPast` (L78), `Ovis2RMSNorm` (L89), `Ovis2VisionMLP` (L109), `Ovis2VisionEmbeddings` (L125), `eager_attention_forward` (L158), `Ovis2VisionAttention` (L181), `Ovis2MLP` (L239), `Ovis2VisionEncoderLayer` (L255), `Ovis2VisionEncoder` (L280), `Ovis2VisionTransformer` (L311) … 6 more top-level declarations. |
| [`src/transformers/models/ovis2/modular_ovis2.py`#L40](../../../../OSS/transformers/src/transformers/models/ovis2/modular_ovis2.py#L40) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `hard_softmax` (L40), `BaseModelOutputWithVisualIndicatorFeatures` (L52), `Ovis2ModelOutputWithPast` (L61), `Ovis2CausalLMOutputWithPast` (L65), `Ovis2RMSNorm` (L69), `Ovis2VisionMLP` (L73), `Ovis2VisionEmbeddings` (L77), `Ovis2VisionAttention` (L96), `Ovis2VisionEncoderLayer` (L100), `Ovis2VisionEncoder` (L106), `Ovis2VisionTransformer` (L126), `Ovis2VisualEmbeddingTable` (L156) … 4 more top-level declarations. |
| [`src/transformers/models/ovis2/processing_ovis2.py`#L22](../../../../OSS/transformers/src/transformers/models/ovis2/processing_ovis2.py#L22) | Python implementation/support module; key declarations: Ovis2Processor **Declarations:** `Ovis2Processor` (L22). |
| [`tests/models/ovis2/__init__.py`](../../../../OSS/transformers/tests/models/ovis2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/ovis2/test_image_processing_ovis2.py`#L23](../../../../OSS/transformers/tests/models/ovis2/test_image_processing_ovis2.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ovis2ImageProcessingTester` (L23), `Ovis2ProcessingTest` (L34). |
| [`tests/models/ovis2/test_modeling_ovis2.py`#L47](../../../../OSS/transformers/tests/models/ovis2/test_modeling_ovis2.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ovis2VisionText2TextModelTester` (L47), `Ovis2ModelTest` (L158), `Ovis2IntegrationTest` (L192). |
| [`tests/models/ovis2/test_processing_ovis2.py`#L31](../../../../OSS/transformers/tests/models/ovis2/test_processing_ovis2.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Ovis2ProcessorTest` (L31). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
