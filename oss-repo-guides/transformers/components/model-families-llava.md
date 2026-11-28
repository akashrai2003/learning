# Llava model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/llava.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/llava.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LLaVa` (L18), `Overview` (L25), `Usage tips` (L46), `Formatting Prompts with Chat Templates` (L57), `Note that the template simply formats your prompt, you still have to tokenize it and obtain pixel values for your images` (L99), `Usage examples` (L132). |
| [`src/transformers/models/llava/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/llava/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/llava/configuration_llava.py`#L26](../../../../OSS/transformers/src/transformers/models/llava/configuration_llava.py#L26) | Llava model configuration; key declarations: LlavaConfig **Declarations:** `LlavaConfig` (L26). |
| [`src/transformers/models/llava/convert_llava_weights_to_hf.py`#L65](../../../../OSS/transformers/src/transformers/models/llava/convert_llava_weights_to_hf.py#L65) | Python implementation/support module; key declarations: load_original_state_dict, convert_state_dict_to_hf, convert_llava_llama_to_hf, main **Declarations:** `load_original_state_dict` (L65), `convert_state_dict_to_hf` (L87), `convert_llava_llama_to_hf` (L100), `main` (L176). |
| [`src/transformers/models/llava/image_processing_llava.py`#L38](../../../../OSS/transformers/src/transformers/models/llava/image_processing_llava.py#L38) | Image processor class for LLaVa.; key declarations: LlavaImageProcessor **Declarations:** `LlavaImageProcessor` (L38). |
| [`src/transformers/models/llava/image_processing_pil_llava.py`#L31](../../../../OSS/transformers/src/transformers/models/llava/image_processing_pil_llava.py#L31) | Image processor class for LLaVa.; key declarations: LlavaImageProcessorPil **Declarations:** `LlavaImageProcessorPil` (L31). |
| [`src/transformers/models/llava/modeling_llava.py`#L44](../../../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L44) | PyTorch Llava model.; key declarations: LlavaModelOutputWithPast, LlavaCausalLMOutputWithPast, LlavaMultiModalProjector, LlavaPreTrainedModel, LlavaModel, LlavaForConditionalGeneration **Declarations:** `LlavaModelOutputWithPast` (L44), `LlavaCausalLMOutputWithPast` (L56), `LlavaMultiModalProjector` (L66), `LlavaPreTrainedModel` (L89), `LlavaModel` (L108), `LlavaForConditionalGeneration` (L254). |
| [`src/transformers/models/llava/processing_llava.py`#L32](../../../../OSS/transformers/src/transformers/models/llava/processing_llava.py#L32) | Processor class for Llava.; key declarations: LlavaProcessor **Declarations:** `LlavaProcessor` (L32). |
| [`tests/models/llava/__init__.py`](../../../../OSS/transformers/tests/models/llava/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/llava/test_configuration_llava.py`#L7](../../../../OSS/transformers/tests/models/llava/test_configuration_llava.py#L7) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaConfigTest` (L7). |
| [`tests/models/llava/test_image_processing_llava.py`#L33](../../../../OSS/transformers/tests/models/llava/test_image_processing_llava.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaImageProcessingTester` (L33), `LlavaImageProcessingTest` (L45). |
| [`tests/models/llava/test_modeling_llava.py`#L54](../../../../OSS/transformers/tests/models/llava/test_modeling_llava.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaVisionText2TextModelTester` (L54), `LlavaForConditionalGenerationModelTest` (L170), `LlavaForConditionalGenerationIntegrationTest` (L287). |
| [`tests/models/llava/test_processing_llava.py`#L24](../../../../OSS/transformers/tests/models/llava/test_processing_llava.py#L24) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlavaProcessorTest` (L24). |

## Walk text and image features into one sequence

Llava's config composes a vision config and a text config. [`LlavaConfig`](../../../../OSS/transformers/src/transformers/models/llava/configuration_llava.py#L26) sets defaults through `SubConfigSpec` and keeps image-token compatibility in `attribute_map`; projector width depends on the selected vision feature layers and the text model hidden size. Treat the two sub-configs as independent architecture inputs that meet at the projector.

1. [`LlavaProcessor`](../../../../OSS/transformers/src/transformers/models/llava/processing_llava.py#L32) composes an image processor and tokenizer. `replace_image_token` computes the number of placeholders from processed image dimensions, patch size, and feature-selection strategy. Follow the shared processor call path to see how image outputs and text are batched, and inspect the checkpoint's chat template and image token ID.
2. [`LlavaModel.__init__`](../../../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L108) builds a vision tower and text model with `AutoModel.from_config`, with a [`LlavaMultiModalProjector`](../../../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L66) between their hidden sizes. This composes existing families; it does not redefine their attention blocks.
3. [`get_image_features`](../../../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L123) runs the vision tower, selects one hidden layer or concatenates multiple selected layers, optionally removes the CLS token for the `default` strategy, projects features into the language hidden width, and groups features by image when image sizes are supplied. Trace feature shape from `[batch, patches, vision_hidden]` through projector width to the visual token sequence.
4. [`get_placeholder_mask`](../../../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L169) finds image placeholder positions from token IDs or input embeddings and checks that placeholder embedding capacity matches image-feature values. The mismatch check prevents silently scattering image vectors into the wrong token slots.
5. In [`LlavaModel.forward`](../../../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L196), text embeddings are created, image features are obtained or reused from `mm_encoder_outputs`, cast to the text device/dtype, and scattered into placeholder positions. The combined embeddings, attention mask, positions, and cache then go to the language model. The result preserves image-side outputs alongside language outputs.
6. [`LlavaForConditionalGeneration.forward`](../../../../OSS/transformers/src/transformers/models/llava/modeling_llava.py#L285) wraps this multimodal base model, applies `lm_head` to language hidden states, computes optional causal loss, and returns logits/cache plus image outputs. Its `GenerationMixin` connects that forward contract to text generation; image encoding can be passed through the multimodal encoder outputs when the generation path reuses it.

The two modality paths have separate failure modes: image preprocessing/padding and patch count, placeholder expansion/truncation, selected vision layers, projector shape, cross-device feature placement, and language-model cache/position handling. Read [`test_mismatching_num_image_tokens`](../../../../OSS/transformers/tests/models/llava/test_modeling_llava.py#L208), feature-layer tests (L246), and processor token-count/truncation tests in [`test_processing_llava.py`](../../../../OSS/transformers/tests/models/llava/test_processing_llava.py#L38) as distinct protections.

### Llava study drills

- For a fixed image processor size and patch size, compute image patches and expected placeholder count. Explain how CLS/feature selection changes that count.
- Trace one `<image>` placeholder from prompt tokenization through processor expansion, `get_placeholder_mask`, `masked_scatter`, and the text model's input embedding sequence.
- Compare one selected vision layer with a list of selected layers. Track the concatenated width and the corresponding first projector layer input dimension.
- Follow `pixel_values` through vision encoder output to `mm_encoder_outputs`, then record how cached generation avoids repeating image encoding when the path permits.
- Compare a processor test that saves/reloads chat templates with a modeling test that checks image-token mismatch. State exactly which layer owns each behavior.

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

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 27 — Multimodal Models and Processors](../../../originals/pytorch-systems-and-deployment-curriculum/modules/27-multimodal-models-and-processors.md)

### Combined weekly plans
- [Week 32: Architecture breadth and one focused model port](../../../weeks/week-32.md)
