# Llava Next model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/llava_next.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/llava_next.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LLaVA-NeXT` (L25), `Notes` (L142), `Load multiple images` (L174), `LlavaNextConfig` (L191), `LlavaNextImageProcessor` (L195), `LlavaNextImageProcessorPil` (L200). |
| [`src/transformers/models/llava_next/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/llava_next/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/llava_next/configuration_llava_next.py`#L26](../../../../OSS/transformers/src/transformers/models/llava_next/configuration_llava_next.py#L26) | Llava-NeXT model configuration; key declarations: LlavaNextConfig **Declarations:** `LlavaNextConfig` (L26). |
| [`src/transformers/models/llava_next/convert_llava_next_weights_to_hf.py`#L63](../../../../OSS/transformers/src/transformers/models/llava_next/convert_llava_next_weights_to_hf.py#L63) | Convert LLaVa-NeXT (LLaVa-1.6) checkpoints from the original repository.

URL: https://github.com/haotian-liu/LLaVA/tree/main.


The command used to obtain original logits is the following:
python llava/eval/run_llava.py; key declarations: load_original_state_dict, convert_state_dict_to_hf, load_image, convert_llava_to_hf **Declarations:** `load_original_state_dict` (L63), `convert_state_dict_to_hf` (L76), `load_image` (L89), `convert_llava_to_hf` (L96). |
| [`src/transformers/models/llava_next/image_processing_llava_next.py`#L41](../../../../OSS/transformers/src/transformers/models/llava_next/image_processing_llava_next.py#L41) | Image processor class for LLaVa-NeXT.; key declarations: LlavaNextImageProcessorKwargs, LlavaNextImageProcessor **Declarations:** `LlavaNextImageProcessorKwargs` (L41), `LlavaNextImageProcessor` (L53). |
| [`src/transformers/models/llava_next/image_processing_pil_llava_next.py`#L38](../../../../OSS/transformers/src/transformers/models/llava_next/image_processing_pil_llava_next.py#L38) | Image processor class for LLaVa-NeXT.; key declarations: LlavaNextImageProcessorKwargs, LlavaNextImageProcessorPil **Declarations:** `LlavaNextImageProcessorKwargs` (L38), `LlavaNextImageProcessorPil` (L50). |
| [`src/transformers/models/llava_next/modeling_llava_next.py`#L47](../../../../OSS/transformers/src/transformers/models/llava_next/modeling_llava_next.py#L47) | PyTorch Llava-NeXT model.; key declarations: get_anyres_image_grid_shape, image_size_to_num_patches, unpad_image, LlavaNextModelOutputWithPast, LlavaNextCausalLMOutputWithPast, LlavaNextMultiModalProjector, LlavaNextPreTrainedModel, LlavaNextModel **Declarations:** `get_anyres_image_grid_shape` (L47), `image_size_to_num_patches` (L78), `unpad_image` (L115), `LlavaNextModelOutputWithPast` (L156), `LlavaNextCausalLMOutputWithPast` (L168), `LlavaNextMultiModalProjector` (L179), `LlavaNextPreTrainedModel` (L202), `LlavaNextModel` (L227), `LlavaNextForConditionalGeneration` (L476). |
| [`src/transformers/models/llava_next/processing_llava_next.py`#L32](../../../../OSS/transformers/src/transformers/models/llava_next/processing_llava_next.py#L32) | Processor class for LLaVa-NeXT.; key declarations: LlavaNextProcessor **Declarations:** `LlavaNextProcessor` (L32). |
| [`tests/models/llava_next/__init__.py`](../../../../OSS/transformers/tests/models/llava_next/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/llava_next/test_image_processing_llava_next.py`#L33](../../../../OSS/transformers/tests/models/llava_next/test_image_processing_llava_next.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaNextImageProcessingTester` (L33), `LlavaNextImageProcessingTest` (L44). |
| [`tests/models/llava_next/test_modeling_llava_next.py`#L48](../../../../OSS/transformers/tests/models/llava_next/test_modeling_llava_next.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaNextVisionText2TextModelTester` (L48), `LlavaNextForConditionalGenerationModelTest` (L97), `LlavaNextForConditionalGenerationIntegrationTest` (L125). |
| [`tests/models/llava_next/test_processing_llava_next.py`#L29](../../../../OSS/transformers/tests/models/llava_next/test_processing_llava_next.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `LlavaNextProcessorTest` (L29). |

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
