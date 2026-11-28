# Gemma4 Unified model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 16

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gemma4_unified.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/gemma4_unified.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Gemma4 Unified` (L22), `Overview` (L24), `Encoder-Free Vision Pipeline` (L35), `Encoder-Free Audio Pipeline` (L63), `Usage examples` (L72), `Image` (L127). |
| [`src/transformers/models/gemma4_unified/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gemma4_unified/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gemma4_unified/configuration_gemma4_unified.py`#L36](../../../../OSS/transformers/src/transformers/models/gemma4_unified/configuration_gemma4_unified.py#L36) | audio_embed_dim (`int`, defaults to 640):
    Dimension of audio features input to the multimodal embedder. Each audio soft
    token is a raw waveform frame of `audio_samples_per_token` samples, so
    `audio_embed_dim ; key declarations: Gemma4UnifiedAudioConfig, Gemma4UnifiedTextConfig, Gemma4UnifiedVisionConfig, Gemma4UnifiedConfig **Declarations:** `Gemma4UnifiedAudioConfig` (L36), `Gemma4UnifiedTextConfig` (L88), `Gemma4UnifiedVisionConfig` (L237), `Gemma4UnifiedConfig` (L282). |
| [`src/transformers/models/gemma4_unified/convert_gemma4_unified_weights.py`#L259](../../../../OSS/transformers/src/transformers/models/gemma4_unified/convert_gemma4_unified_weights.py#L259) | Utility to convert Gemma4 Unified models from Orbax to HF Transformers checkpoint.

This script handles the unified architecture which has NO vision tower and NO
audio tower. Instead, vision inputs use a direct patch emb; key declarations: convert_embedder_weights, convert_transformer_weights, _restore_checkpoint, convert, main **Declarations:** `convert_embedder_weights` (L259), `convert_transformer_weights` (L322), `_restore_checkpoint` (L510), `convert` (L545), `main` (L712). |
| [`src/transformers/models/gemma4_unified/feature_extraction_gemma4_unified.py`#L30](../../../../OSS/transformers/src/transformers/models/gemma4_unified/feature_extraction_gemma4_unified.py#L30) | Encoder-free audio feature extractor that chunks raw waveform into frames.

Unlike the standard Gemma4 audio feature extractor which computes mel spectrograms,
this unified version simply chunks raw 16 kHz audio into fix; key declarations: Gemma4UnifiedAudioFeatureExtractor **Declarations:** `Gemma4UnifiedAudioFeatureExtractor` (L30). |
| [`src/transformers/models/gemma4_unified/image_processing_gemma4_unified.py`#L35](../../../../OSS/transformers/src/transformers/models/gemma4_unified/image_processing_gemma4_unified.py#L35) | patch_size (`int`, *optional*):
    Size of each teacher image patch in pixels (before merging).
max_soft_tokens (`int`, *optional*):
    Maximum number of soft (vision) tokens per image after patch merging.
    Must be ; key declarations: Gemma4UnifiedImageProcessorKwargs, get_aspect_ratio_preserving_size, convert_image_to_patches, pad_along_first_dim, patches_merge, Gemma4UnifiedImageProcessor **Declarations:** `Gemma4UnifiedImageProcessorKwargs` (L35), `get_aspect_ratio_preserving_size` (L54), `convert_image_to_patches` (L108), `pad_along_first_dim` (L123), `patches_merge` (L139), `Gemma4UnifiedImageProcessor` (L214). |
| [`src/transformers/models/gemma4_unified/modeling_gemma4_unified.py`#L76](../../../../OSS/transformers/src/transformers/models/gemma4_unified/modeling_gemma4_unified.py#L76) | pooler_output (`torch.Tensor` of shape `(batch_size, ..., hidden_size)`):
    Last hidden state that went through the audio specific multimodal projectors.
attention_mask (`torch.BoolTensor`, *optional*):
    A torch.Boo; key declarations: Gemma4UnifiedAudioModelOutput, Gemma4UnifiedTextModelOutputWithPast, Gemma4UnifiedCausalLMOutputWithPast, Gemma4UnifiedModelOutputWithPast, Gemma4UnifiedRMSNorm, Gemma4UnifiedTextRotaryEmbedding, rotate_half, apply_rotary_pos_emb **Declarations:** `Gemma4UnifiedAudioModelOutput` (L76), `Gemma4UnifiedTextModelOutputWithPast` (L90), `Gemma4UnifiedCausalLMOutputWithPast` (L102), `Gemma4UnifiedModelOutputWithPast` (L130), `Gemma4UnifiedRMSNorm` (L156), `Gemma4UnifiedTextRotaryEmbedding` (L177), `rotate_half` (L248), `apply_rotary_pos_emb` (L255), `repeat_kv` (L277), `eager_attention_forward` (L289), `Gemma4UnifiedTextAttention` (L323), `Gemma4UnifiedTextMLP` (L436) … 11 more top-level declarations. |
| [`src/transformers/models/gemma4_unified/modular_gemma4_unified.py`#L70](../../../../OSS/transformers/src/transformers/models/gemma4_unified/modular_gemma4_unified.py#L70) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Gemma4UnifiedImageProcessorKwargs` (L70), `patches_merge` (L82), `Gemma4UnifiedImageProcessor` (L157), `Gemma4UnifiedVideoProcessorKwargs` (L245), `Gemma4UnifiedVideoProcessor` (L249), `Gemma4UnifiedProcessor` (L338), `Gemma4UnifiedAudioConfig` (L375), `Gemma4UnifiedTextConfig` (L427), `Gemma4UnifiedVisionConfig` (L472), `Gemma4UnifiedConfig` (L517), `Gemma4UnifiedAudioModelOutput` (L523), `Gemma4UnifiedTextModelOutputWithPast` (L535) … 12 more top-level declarations. |
| [`src/transformers/models/gemma4_unified/processing_gemma4_unified.py`#L39](../../../../OSS/transformers/src/transformers/models/gemma4_unified/processing_gemma4_unified.py#L39) | Image is resized to preserve aspect ratio so it fits within the patch budget.
Target dimensions are the largest that:
1) Produce at most `max_patches` patches when patchified with `patch_size`
2) Have height and width di; key declarations: get_aspect_ratio_preserving_size, Gemma4UnifiedProcessor **Declarations:** `get_aspect_ratio_preserving_size` (L39), `Gemma4UnifiedProcessor` (L94). |
| [`src/transformers/models/gemma4_unified/video_processing_gemma4_unified.py`#L36](../../../../OSS/transformers/src/transformers/models/gemma4_unified/video_processing_gemma4_unified.py#L36) | patch_size (`int`, *optional*):
    Size of each image patch in pixels.
max_soft_tokens (`int`, *optional*):
    Maximum number of soft (vision) tokens per video frame.
    Must be one of {70, 140, 280, 560, 1120}.
pooli; key declarations: Gemma4UnifiedVideoProcessorKwargs, get_aspect_ratio_preserving_size, convert_video_to_patches, pad_to_max_patches, patches_merge, Gemma4UnifiedVideoProcessor **Declarations:** `Gemma4UnifiedVideoProcessorKwargs` (L36), `get_aspect_ratio_preserving_size` (L55), `convert_video_to_patches` (L109), `pad_to_max_patches` (L125), `patches_merge` (L141), `Gemma4UnifiedVideoProcessor` (L216). |
| [`tests/models/gemma4_unified/__init__.py`](../../../../OSS/transformers/tests/models/gemma4_unified/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gemma4_unified/test_feature_extraction_gemma4_unified.py`#L32](../../../../OSS/transformers/tests/models/gemma4_unified/test_feature_extraction_gemma4_unified.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester.prepare_inputs_for_common`. **Declarations:** `Gemma4UnifiedAudioFeatureExtractionTester` (L32), `Gemma4UnifiedAudioFeatureExtractionTest` (L81). |
| [`tests/models/gemma4_unified/test_image_processing_gemma4_unified.py`#L37](../../../../OSS/transformers/tests/models/gemma4_unified/test_image_processing_gemma4_unified.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma4UnifiedImageProcessingTester` (L37), `Gemma4UnifiedImageProcessingTest` (L55). |
| [`tests/models/gemma4_unified/test_modeling_gemma4_unified.py`#L61](../../../../OSS/transformers/tests/models/gemma4_unified/test_modeling_gemma4_unified.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_normalize_text` (L61), `Gemma4UnifiedTextModelTester` (L68), `Gemma4UnifiedTextModelTest` (L99), `Gemma4UnifiedAudio2TextModelTester` (L142), `Gemma4UnifiedAudio2TextModelTest` (L224), `Gemma4UnifiedVision2TextModelTester` (L273), `Gemma4UnifiedVision2TextModelTest` (L379), `Gemma4UnifiedIntegrationTest` (L454). |
| [`tests/models/gemma4_unified/test_processing_gemma4_unified.py`#L30](../../../../OSS/transformers/tests/models/gemma4_unified/test_processing_gemma4_unified.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `Gemma4UnifiedProcessorTest` (L30). |
| [`tests/models/gemma4_unified/test_video_processing_gemma4_unified.py`#L32](../../../../OSS/transformers/tests/models/gemma4_unified/test_video_processing_gemma4_unified.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava_onevision.test_video_processing_llava_onevision.LlavaOnevisionVideoProcessingTester.prepare_video_inputs`. **Declarations:** `Gemma4UnifiedVideoProcessingTester` (L32), `Gemma4UnifiedVideoProcessingTest` (L102). |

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

**Coverage note:** these 16 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
