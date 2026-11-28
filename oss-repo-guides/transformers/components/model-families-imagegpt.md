# Imagegpt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/imagegpt.md`#L17](../../../../OSS/transformers/docs/source/en/model_doc/imagegpt.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the **Headings:** `ImageGPT` (L17), `Overview` (L20), `Usage tips` (L45), `Resources` (L78), `ImageGPTConfig` (L90), `ImageGPTImageProcessor` (L94). |
| [`src/transformers/models/imagegpt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/imagegpt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/imagegpt/configuration_imagegpt.py`#L24](../../../../OSS/transformers/src/transformers/models/imagegpt/configuration_imagegpt.py#L24) | OpenAI ImageGPT configuration; key declarations: ImageGPTConfig **Declarations:** `ImageGPTConfig` (L24). |
| [`src/transformers/models/imagegpt/convert_imagegpt_original_tf2_to_pytorch.py`#L29](../../../../OSS/transformers/src/transformers/models/imagegpt/convert_imagegpt_original_tf2_to_pytorch.py#L29) | Convert OpenAI Image GPT checkpoints.; key declarations: load_tf_weights_in_imagegpt, convert_imagegpt_checkpoint_to_pytorch **Declarations:** `load_tf_weights_in_imagegpt` (L29), `convert_imagegpt_checkpoint_to_pytorch` (L140). |
| [`src/transformers/models/imagegpt/image_processing_imagegpt.py`#L33](../../../../OSS/transformers/src/transformers/models/imagegpt/image_processing_imagegpt.py#L33) | Image processor class for ImageGPT.; key declarations: ImageGPTImageProcessorKwargs, squared_euclidean_distance_torch, color_quantize_torch, ImageGPTImageProcessor **Declarations:** `ImageGPTImageProcessorKwargs` (L33), `squared_euclidean_distance_torch` (L47), `color_quantize_torch` (L66), `ImageGPTImageProcessor` (L82). |
| [`src/transformers/models/imagegpt/image_processing_pil_imagegpt.py`#L38](../../../../OSS/transformers/src/transformers/models/imagegpt/image_processing_pil_imagegpt.py#L38) | Image processor class for ImageGPT.; key declarations: squared_euclidean_distance, color_quantize, ImageGPTImageProcessorKwargs, ImageGPTImageProcessorPil **Declarations:** `squared_euclidean_distance` (L38), `color_quantize` (L47), `ImageGPTImageProcessorKwargs` (L54), `ImageGPTImageProcessorPil` (L69). |
| [`src/transformers/models/imagegpt/modeling_imagegpt.py`#L49](../../../../OSS/transformers/src/transformers/models/imagegpt/modeling_imagegpt.py#L49) | PyTorch OpenAI ImageGPT model.; key declarations: ImageGPTLayerNorm, ImageGPTAttention, ImageGPTMLP, ImageGPTBlock, ImageGPTPreTrainedModel, ImageGPTModel, ImageGPTForCausalImageModeling, ImageGPTForImageClassification **Declarations:** `ImageGPTLayerNorm` (L49), `ImageGPTAttention` (L62), `ImageGPTMLP` (L269), `ImageGPTBlock` (L286), `ImageGPTPreTrainedModel` (L359), `ImageGPTModel` (L393), `ImageGPTForCausalImageModeling` (L595), `ImageGPTForImageClassification` (L725). |
| [`tests/models/imagegpt/__init__.py`](../../../../OSS/transformers/tests/models/imagegpt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/imagegpt/test_image_processing_imagegpt.py`#L50](../../../../OSS/transformers/tests/models/imagegpt/test_image_processing_imagegpt.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ImageGPTImageProcessingTester` (L50), `ImageGPTImageProcessingTest` (L72), `prepare_images` (L300), `ImageGPTImageProcessorIntegrationTest` (L321). |
| [`tests/models/imagegpt/test_modeling_imagegpt.py`#L46](../../../../OSS/transformers/tests/models/imagegpt/test_modeling_imagegpt.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ImageGPTModelTester` (L46), `ImageGPTModelTest` (L203), `prepare_img` (L285), `ImageGPTModelIntegrationTest` (L292). |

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
