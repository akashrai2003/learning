# Deepseek Ocr2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deepseek_ocr2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/deepseek_ocr2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DeepSeek-OCR-2` (L18), `Overview` (L21), `Usage example` (L34), `Plain OCR` (L36), `"R&D QUALITY IMPROVEMENT\nSUGGESTION/SOLUTION FORM\nName/Phone Ext. : (...)"` (L51), `Grounding with markdown conversion` (L54). |
| [`src/transformers/models/deepseek_ocr2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deepseek_ocr2/configuration_deepseek_ocr2.py`#L30](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/configuration_deepseek_ocr2.py#L30) | output_channels (`int`, *optional*, defaults to 256):
    The number of output channels in the SAM neck.
window_size (`int`, *optional*, defaults to 14):
    Window size for windowed attention layers.
global_attn_indexes; key declarations: DeepseekOcr2SamVisionConfig, DeepseekOcr2VisionEncoderConfig, DeepseekOcr2VisionConfig, DeepseekOcr2TextConfig, DeepseekOcr2Config **Declarations:** `DeepseekOcr2SamVisionConfig` (L30), `DeepseekOcr2VisionEncoderConfig` (L78), `DeepseekOcr2VisionConfig` (L149), `DeepseekOcr2TextConfig` (L169), `DeepseekOcr2Config` (L259). |
| [`src/transformers/models/deepseek_ocr2/convert_deepseek_ocr2_weights_to_hf.py`#L33](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/convert_deepseek_ocr2_weights_to_hf.py#L33) | Convert DeepSeek-OCR-2 weights from HF Hub custom-code format to native transformers format.; key declarations: convert_config, convert_weights, test, main **Declarations:** `convert_config` (L33), `convert_weights` (L128), `test` (L171), `main` (L215). |
| [`src/transformers/models/deepseek_ocr2/image_processing_deepseek_ocr2.py`#L34](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/image_processing_deepseek_ocr2.py#L34) | crop_to_patches (`bool`, *optional*, defaults to `self.crop_to_patches`):
    Whether to crop the image to patches. Can be overridden by the `crop_to_patches` parameter in the
    `preprocess` method.
min_patches (`int`,; key declarations: DeepseekOcr2ImageProcessorKwargs, get_all_supported_aspect_ratios, get_optimal_tiled_canvas, DeepseekOcr2ImageProcessor **Declarations:** `DeepseekOcr2ImageProcessorKwargs` (L34), `get_all_supported_aspect_ratios` (L60), `get_optimal_tiled_canvas` (L95), `DeepseekOcr2ImageProcessor` (L134). |
| [`src/transformers/models/deepseek_ocr2/image_processing_pil_deepseek_ocr2.py`#L42](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/image_processing_pil_deepseek_ocr2.py#L42) | crop_to_patches (`bool`, *optional*, defaults to `self.crop_to_patches`):
    Whether to crop the image to patches. Can be overridden by the `crop_to_patches` parameter in the
    `preprocess` method.
min_patches (`int`,; key declarations: DeepseekOcr2ImageProcessorKwargs, get_all_supported_aspect_ratios, get_optimal_tiled_canvas, DeepseekOcr2ImageProcessorPil **Declarations:** `DeepseekOcr2ImageProcessorKwargs` (L42), `get_all_supported_aspect_ratios` (L68), `get_optimal_tiled_canvas` (L103), `DeepseekOcr2ImageProcessorPil` (L142). |
| [`src/transformers/models/deepseek_ocr2/modeling_deepseek_ocr2.py`#L67](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/modeling_deepseek_ocr2.py#L67) | local_last_hidden_state (`torch.Tensor` of shape `(total_local_patches, sequence_length, hidden_size)`, *optional*):
    Last hidden state from the vision encoder for local (cropped) patches.
local_hidden_states (`torch.; key declarations: DeepseekOcr2ModelOutputWithPooling, DeepseekOcr2ModelOutputWithPast, DeepseekOcr2CausalLMOutputWithPast, DeepseekOcr2PreTrainedModel, DeepseekOcr2SamVisionAttention, DeepseekOcr2SamMLPBlock, DeepseekOcr2SamVisionSdpaAttention, DeepseekOcr2SamVisionLayer **Declarations:** `DeepseekOcr2ModelOutputWithPooling` (L67), `DeepseekOcr2ModelOutputWithPast` (L84), `DeepseekOcr2CausalLMOutputWithPast` (L96), `DeepseekOcr2PreTrainedModel` (L107), `DeepseekOcr2SamVisionAttention` (L140), `DeepseekOcr2SamMLPBlock` (L273), `DeepseekOcr2SamVisionSdpaAttention` (L287), `DeepseekOcr2SamVisionLayer` (L344), `DeepseekOcr2SamLayerNorm` (L428), `DeepseekOcr2SamVisionNeck` (L454), `DeepseekOcr2SamPatchEmbeddings` (L474), `DeepseekOcr2SamVisionProj` (L500) … 12 more top-level declarations. |
| [`src/transformers/models/deepseek_ocr2/modular_deepseek_ocr2.py`#L89](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/modular_deepseek_ocr2.py#L89) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DeepseekOcr2ImageProcessorKwargs` (L89), `DeepseekOcr2ImageProcessor` (L111), `DeepseekOcr2ImageProcessorPil` (L320), `DeepseekOcr2SamVisionConfig` (L511), `DeepseekOcr2VisionEncoderConfig` (L540), `DeepseekOcr2VisionConfig` (L556), `DeepseekOcr2TextConfig` (L576), `DeepseekOcr2Config` (L621), `DeepseekOcr2ModelOutputWithPooling` (L641), `DeepseekOcr2ModelOutputWithPast` (L656), `DeepseekOcr2CausalLMOutputWithPast` (L659), `DeepseekOcr2PreTrainedModel` (L662) … 12 more top-level declarations. |
| [`src/transformers/models/deepseek_ocr2/processing_deepseek_ocr2.py`#L31](../../../../OSS/transformers/src/transformers/models/deepseek_ocr2/processing_deepseek_ocr2.py#L31) | Processor class for DeepSeek-OCR-2.; key declarations: DeepseekOcr2Processor **Declarations:** `DeepseekOcr2Processor` (L31). |
| [`tests/models/deepseek_ocr2/__init__.py`](../../../../OSS/transformers/tests/models/deepseek_ocr2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deepseek_ocr2/test_image_processing_deepseek_ocr2.py`#L27](../../../../OSS/transformers/tests/models/deepseek_ocr2/test_image_processing_deepseek_ocr2.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekOcr2ImageProcessingTester` (L27), `DeepseekOcr2ImageProcessingTest` (L42). |
| [`tests/models/deepseek_ocr2/test_modeling_deepseek_ocr2.py`#L42](../../../../OSS/transformers/tests/models/deepseek_ocr2/test_modeling_deepseek_ocr2.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekOcr2VisionText2TextModelTester` (L42), `DeepseekOcr2ModelTest` (L83), `DeepseekOcr2IntegrationTest` (L119). |
| [`tests/models/deepseek_ocr2/test_processing_deepseek_ocr2.py`#L26](../../../../OSS/transformers/tests/models/deepseek_ocr2/test_processing_deepseek_ocr2.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekOcr2ProcessorTest` (L26). |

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
