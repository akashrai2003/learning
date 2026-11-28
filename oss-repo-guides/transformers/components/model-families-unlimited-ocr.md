# Unlimited Ocr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/unlimited_ocr.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/unlimited_ocr.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `UnlimitedOcr` (L22), `Overview` (L24), `image [383, 87, 497, 171]\ntext [333, 201, 558, 230]R&D QUALITY IMPROVEMENT\nSUGGESTION/SOLUTION FORM...` (L75), `All bounding boxes are in (x1, y1, x2, y2) format with coordinates normalized to [0, 999]` (L77), `Batch processing` (L80), `image [383, 87, 497, 171]\ntext [333, 201, 558, 230]R&D QUALITY IMPROVEMENT\nSUGGESTION/SOLUTION FORM...` (L112). |
| [`src/transformers/models/unlimited_ocr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/unlimited_ocr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/unlimited_ocr/configuration_unlimited_ocr.py`#L29](../../../../OSS/transformers/src/transformers/models/unlimited_ocr/configuration_unlimited_ocr.py#L29) | output_channels (`int`, *optional*, defaults to 256):
    Dimensionality of the output channels in the Patch Encoder.
use_abs_pos (`bool`, *optional*, defaults to `True`):
    Whether to use absolute position embedding.
; key declarations: UnlimitedOcrSamVisionConfig, UnlimitedOcrVisionEncoderConfig, UnlimitedOcrVisionConfig, UnlimitedOcrTextConfig, UnlimitedOcrConfig **Declarations:** `UnlimitedOcrSamVisionConfig` (L29), `UnlimitedOcrVisionEncoderConfig` (L74), `UnlimitedOcrVisionConfig` (L112), `UnlimitedOcrTextConfig` (L141), `UnlimitedOcrConfig` (L258). |
| [`src/transformers/models/unlimited_ocr/generation_unlimited_ocr.py`#L29](../../../../OSS/transformers/src/transformers/models/unlimited_ocr/generation_unlimited_ocr.py#L29) | Identical to [`NoRepeatNGramLogitsProcessor`] but blocks n-gram repetitions only within the last
`window_size` generated tokens, rather than the full sequence.

Args:
    ngram_size (`int`):
        All ngrams of size `n; key declarations: UnlimitedOcrSlidingWindowNoRepeatNgramLogitsProcessor, UnlimitedOcrGenerationMixin **Declarations:** `UnlimitedOcrSlidingWindowNoRepeatNgramLogitsProcessor` (L29), `UnlimitedOcrGenerationMixin` (L52). |
| [`src/transformers/models/unlimited_ocr/image_processing_unlimited_ocr.py`#L34](../../../../OSS/transformers/src/transformers/models/unlimited_ocr/image_processing_unlimited_ocr.py#L34) | crop_to_patches (`bool`, *optional*, defaults to `True`):
    Whether to crop the image to patches. Can be overridden by the `crop_to_patches` parameter in the
    `preprocess` method.
min_patches (`int`, *optional*, def; key declarations: UnlimitedOcrImageProcessorKwargs, get_all_supported_aspect_ratios, get_optimal_tiled_canvas, UnlimitedOcrImageProcessor **Declarations:** `UnlimitedOcrImageProcessorKwargs` (L34), `get_all_supported_aspect_ratios` (L67), `get_optimal_tiled_canvas` (L102), `UnlimitedOcrImageProcessor` (L141). |
| [`src/transformers/models/unlimited_ocr/modeling_unlimited_ocr.py`#L80](../../../../OSS/transformers/src/transformers/models/unlimited_ocr/modeling_unlimited_ocr.py#L80) | local_last_hidden_state (`torch.Tensor` of shape `(total_local_patches, sequence_length, hidden_size)`, *optional*):
    Last hidden state from the vision encoder for local (cropped) patches.
local_hidden_states (`torch.; key declarations: UnlimitedOcrModelOutputWithPooling, UnlimitedOcrModelOutputWithPast, UnlimitedOcrCausalLMOutputWithPast, UnlimitedOcrSamVisionAttention, UnlimitedOcrPreTrainedModel, UnlimitedOcrSamMLPBlock, UnlimitedOcrSamVisionSdpaAttention, UnlimitedOcrSamVisionLayer **Declarations:** `UnlimitedOcrModelOutputWithPooling` (L80), `UnlimitedOcrModelOutputWithPast` (L101), `UnlimitedOcrCausalLMOutputWithPast` (L113), `UnlimitedOcrSamVisionAttention` (L123), `UnlimitedOcrPreTrainedModel` (L257), `UnlimitedOcrSamMLPBlock` (L298), `UnlimitedOcrSamVisionSdpaAttention` (L312), `UnlimitedOcrSamVisionLayer` (L369), `UnlimitedOcrSamLayerNorm` (L453), `UnlimitedOcrSamVisionNeck` (L479), `UnlimitedOcrSamPatchEmbeddings` (L499), `UnlimitedOcrSamVisionProj` (L525) … 12 more top-level declarations. |
| [`src/transformers/models/unlimited_ocr/modular_unlimited_ocr.py`#L90](../../../../OSS/transformers/src/transformers/models/unlimited_ocr/modular_unlimited_ocr.py#L90) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `UnlimitedOcrImageProcessorKwargs` (L90), `UnlimitedOcrImageProcessor` (L115), `UnlimitedOcrProcessor` (L215), `UnlimitedOcrSamVisionConfig` (L353), `UnlimitedOcrVisionEncoderConfig` (L379), `UnlimitedOcrVisionConfig` (L403), `UnlimitedOcrTextConfig` (L430), `UnlimitedOcrConfig` (L494), `UnlimitedOcrModelOutputWithPooling` (L525), `UnlimitedOcrModelOutputWithPast` (L535), `UnlimitedOcrCausalLMOutputWithPast` (L539), `UnlimitedOcrPreTrainedModel` (L543) … 12 more top-level declarations. |
| [`src/transformers/models/unlimited_ocr/processing_unlimited_ocr.py`#L31](../../../../OSS/transformers/src/transformers/models/unlimited_ocr/processing_unlimited_ocr.py#L31) | Given a minimum and maximum number of tiles, find the canvas with the closest aspect ratio to the
original image aspect ratio.
In case of tie-breaking condition when two canvases have the same aspect ratio difference, we; key declarations: get_optimal_tiled_canvas, get_all_supported_aspect_ratios, UnlimitedOcrProcessor **Declarations:** `get_optimal_tiled_canvas` (L31), `get_all_supported_aspect_ratios` (L70), `UnlimitedOcrProcessor` (L105). |
| [`tests/models/unlimited_ocr/__init__.py`](../../../../OSS/transformers/tests/models/unlimited_ocr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/unlimited_ocr/test_image_processing_unlimited_ocr.py`#L22](../../../../OSS/transformers/tests/models/unlimited_ocr/test_image_processing_unlimited_ocr.py#L22) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UnlimitedOcrImageProcessingTester` (L22), `UnlimitedOcrImageProcessingTest` (L39). |
| [`tests/models/unlimited_ocr/test_modeling_unlimited_ocr.py`#L55](../../../../OSS/transformers/tests/models/unlimited_ocr/test_modeling_unlimited_ocr.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UnlimitedOcrVisionText2TextModelTester` (L55), `UnlimitedOcrModelTest` (L100), `UnlimitedOcrIntegrationTest` (L259). |
| [`tests/models/unlimited_ocr/test_processing_unlimited_ocr.py`#L29](../../../../OSS/transformers/tests/models/unlimited_ocr/test_processing_unlimited_ocr.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UnlimitedOcrProcessorTest` (L29). |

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
