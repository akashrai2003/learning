# Got Ocr2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/got_ocr2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/got_ocr2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GOT-OCR2` (L18), `Overview` (L21), `Usage example` (L45), `Plain text inference` (L47), `Plain text inference batched` (L71), `Formatted text inference` (L97). |
| [`src/transformers/models/got_ocr2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/got_ocr2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/got_ocr2/configuration_got_ocr2.py`#L31](../../../../OSS/transformers/src/transformers/models/got_ocr2/configuration_got_ocr2.py#L31) | output_channels (`int`, *optional*, defaults to 256):
    Dimensionality of the output channels in the Patch Encoder.
use_abs_pos (`bool`, *optional*, defaults to `True`):
    Whether to use absolute position embedding.
; key declarations: GotOcr2VisionConfig, GotOcr2Config **Declarations:** `GotOcr2VisionConfig` (L31), `GotOcr2Config` (L71). |
| [`src/transformers/models/got_ocr2/convert_got_ocr2_weights_to_hf.py`#L63](../../../../OSS/transformers/src/transformers/models/got_ocr2/convert_got_ocr2_weights_to_hf.py#L63) | This function should be applied only once, on the concatenated keys to efficiently rename using
the key mappings.; key declarations: convert_old_keys_to_new_keys, load_original_state_dict, get_got_ocr2_config, write_model, GotOcr2Converter, write_tokenizer, write_image_processor, main **Declarations:** `convert_old_keys_to_new_keys` (L63), `load_original_state_dict` (L78), `get_got_ocr2_config` (L91), `write_model` (L97), `GotOcr2Converter` (L159), `write_tokenizer` (L182), `write_image_processor` (L222), `main` (L238). |
| [`src/transformers/models/got_ocr2/image_processing_got_ocr2.py`#L32](../../../../OSS/transformers/src/transformers/models/got_ocr2/image_processing_got_ocr2.py#L32) | Image processor class for Got-OCR-2.; key declarations: GotOcr2ImageProcessorKwargs, get_all_supported_aspect_ratios, get_optimal_tiled_canvas, GotOcr2ImageProcessor **Declarations:** `GotOcr2ImageProcessorKwargs` (L32), `get_all_supported_aspect_ratios` (L51), `get_optimal_tiled_canvas` (L86), `GotOcr2ImageProcessor` (L125). |
| [`src/transformers/models/got_ocr2/image_processing_pil_got_ocr2.py`#L40](../../../../OSS/transformers/src/transformers/models/got_ocr2/image_processing_pil_got_ocr2.py#L40) | Image processor class for Got-OCR-2.; key declarations: GotOcr2ImageProcessorKwargs, get_all_supported_aspect_ratios, get_optimal_tiled_canvas, GotOcr2ImageProcessorPil **Declarations:** `GotOcr2ImageProcessorKwargs` (L40), `get_all_supported_aspect_ratios` (L60), `get_optimal_tiled_canvas` (L96), `GotOcr2ImageProcessorPil` (L135). |
| [`src/transformers/models/got_ocr2/modeling_got_ocr2.py`#L59](../../../../OSS/transformers/src/transformers/models/got_ocr2/modeling_got_ocr2.py#L59) | image_embeds (`torch.Tensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized with `with_projection=True`):
    The image embeddings obtained by applying the projection layer to the poole; key declarations: GotOcr2VisionEncoderOutput, GotOcr2MLPBlock, GotOcr2VisionAttention, GotOcr2VisionLayer, GotOcr2PreTrainedModel, GotOcr2PatchEmbeddings, GotOcr2LayerNorm, GotOcr2VisionNeck **Declarations:** `GotOcr2VisionEncoderOutput` (L59), `GotOcr2MLPBlock` (L68), `GotOcr2VisionAttention` (L82), `GotOcr2VisionLayer` (L215), `GotOcr2PreTrainedModel` (L300), `GotOcr2PatchEmbeddings` (L323), `GotOcr2LayerNorm` (L358), `GotOcr2VisionNeck` (L384), `GotOcr2VisionEncoder` (L404), `GotOcr2MultiModalProjector` (L462), `GotOcr2CausalLMOutputWithPast` (L485), `GotOcr2ModelOutputWithPast` (L497) … 2 more top-level declarations. |
| [`src/transformers/models/got_ocr2/modular_got_ocr2.py`#L52](../../../../OSS/transformers/src/transformers/models/got_ocr2/modular_got_ocr2.py#L52) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GotOcr2VisionConfig` (L52), `GotOcr2Config` (L92), `GotOcr2VisionEncoderOutput` (L153), `GotOcr2MLPBlock` (L162), `GotOcr2VisionAttention` (L166), `GotOcr2VisionLayer` (L170), `GotOcr2PreTrainedModel` (L180), `GotOcr2VisionEncoder` (L184), `GotOcr2MultiModalProjector` (L189), `GotOcr2CausalLMOutputWithPast` (L210), `GotOcr2ModelOutputWithPast` (L214), `GotOcr2PreTrainedModel` (L218) … 2 more top-level declarations. |
| [`src/transformers/models/got_ocr2/processing_got_ocr2.py`#L30](../../../../OSS/transformers/src/transformers/models/got_ocr2/processing_got_ocr2.py#L30) | format (`bool`, *optional*):
    Deprecated, use [`GotOcr2ProcessorKwargs.format`] instead.
    Whether to request formatted output from the OCR model. When enabled, the model is instructed to return
    structured and f; key declarations: DeprecatedGotOcr2TextKwargs, DeprecatedGotOcr2ImagesKwargs, GotOcr2ProcessorKwargs, preprocess_box_annotation, GotOcr2Processor **Declarations:** `DeprecatedGotOcr2TextKwargs` (L30), `DeprecatedGotOcr2ImagesKwargs` (L41), `GotOcr2ProcessorKwargs` (L81), `preprocess_box_annotation` (L107), `GotOcr2Processor` (L124). |
| [`tests/models/got_ocr2/__init__.py`](../../../../OSS/transformers/tests/models/got_ocr2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/got_ocr2/test_image_processing_got_ocr2.py`#L29](../../../../OSS/transformers/tests/models/got_ocr2/test_image_processing_got_ocr2.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GotOcr2ImageProcessingTester` (L29), `GotOcr2ProcessingTest` (L39). |
| [`tests/models/got_ocr2/test_modeling_got_ocr2.py`#L46](../../../../OSS/transformers/tests/models/got_ocr2/test_modeling_got_ocr2.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GotOcr2VisionText2TextModelTester` (L46), `GotOcr2ModelTest` (L139), `GotOcr2IntegrationTest` (L168). |
| [`tests/models/got_ocr2/test_processing_got_ocr2.py`#L30](../../../../OSS/transformers/tests/models/got_ocr2/test_processing_got_ocr2.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GotOcr2ProcessorTest` (L30). |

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
