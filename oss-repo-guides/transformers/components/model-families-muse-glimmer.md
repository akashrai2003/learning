# Muse Glimmer model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/muse_glimmer.md`#L28](../../../../OSS/transformers/docs/source/en/model_doc/muse_glimmer.md#L28) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `MuseGlimmer` (L28), `Notes` (L99), `MuseGlimmerConfig` (L119), `MuseGlimmerTextConfig` (L123), `MuseGlimmerVisionConfig` (L127), `MuseGlimmerImageProcessor` (L131). |
| [`src/transformers/models/muse_glimmer/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/muse_glimmer/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/muse_glimmer/configuration_muse_glimmer.py`#L29](../../../../OSS/transformers/src/transformers/models/muse_glimmer/configuration_muse_glimmer.py#L29) | pos_emb_height (`int`, *optional*):
    Initial position embedding height.
pos_emb_width (`int`, *optional*):
    Initial position embedding width.
patch_temporal (`int`, *optional*):
    The temporal patch size used to ; key declarations: MuseGlimmerVisionConfig, MuseGlimmerTextConfig, MuseGlimmerConfig **Declarations:** `MuseGlimmerVisionConfig` (L29), `MuseGlimmerTextConfig` (L80), `MuseGlimmerConfig` (L173). |
| [`src/transformers/models/muse_glimmer/convert_muse_glimmer_weights_to_hf.py`#L78](../../../../OSS/transformers/src/transformers/models/muse_glimmer/convert_muse_glimmer_weights_to_hf.py#L78) | Convert an MuseGlimmer checkpoint to a Hugging Face transformers checkpoint.

Usage:
    python src/transformers/models/muse_glimmer/convert_muse_glimmer_weights_to_hf.py \
        --checkpoint_path        pytorch_weight; key declarations: _ordered_special_tokens, build_config, convert_text_state_dict, _permute_for_rope, convert_vision_state_dict, MuseGlimmerTokenizerConverter, convert_tokenizer, write_generation_config **Declarations:** `_ordered_special_tokens` (L78), `build_config` (L83), `convert_text_state_dict` (L147), `_permute_for_rope` (L222), `convert_vision_state_dict` (L232), `MuseGlimmerTokenizerConverter` (L318), `convert_tokenizer` (L346), `write_generation_config` (L366), `main` (L385). |
| [`src/transformers/models/muse_glimmer/image_processing_muse_glimmer.py`#L36](../../../../OSS/transformers/src/transformers/models/muse_glimmer/image_processing_muse_glimmer.py#L36) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: MuseGlimmerImageProcessorKwargs, smart_resize, MuseGlimmerImageProcessor **Declarations:** `MuseGlimmerImageProcessorKwargs` (L36), `smart_resize` (L55), `MuseGlimmerImageProcessor` (L91). |
| [`src/transformers/models/muse_glimmer/modeling_muse_glimmer.py`#L66](../../../../OSS/transformers/src/transformers/models/muse_glimmer/modeling_muse_glimmer.py#L66) | Rotates half the hidden dims of the input.; key declarations: MuseGlimmerModelOutputWithPast, MuseGlimmerCausalLMOutputWithPast, MuseGlimmerRMSNorm, MuseGlimmerTextCenteredRMSNorm, MuseGlimmerTextMLP, MuseGlimmerTextRotaryEmbedding, rotate_half, apply_rotary_pos_emb **Declarations:** `MuseGlimmerModelOutputWithPast` (L66), `MuseGlimmerCausalLMOutputWithPast` (L78), `MuseGlimmerRMSNorm` (L88), `MuseGlimmerTextCenteredRMSNorm` (L109), `MuseGlimmerTextMLP` (L129), `MuseGlimmerTextRotaryEmbedding` (L145), `rotate_half` (L191), `apply_rotary_pos_emb` (L199), `repeat_kv` (L224), `eager_attention_forward` (L236), `MuseGlimmerTextAttention` (L262), `MuseGlimmerTextDecoderLayer` (L350) … 12 more top-level declarations. |
| [`src/transformers/models/muse_glimmer/modular_muse_glimmer.py`#L79](../../../../OSS/transformers/src/transformers/models/muse_glimmer/modular_muse_glimmer.py#L79) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `smart_resize` (L79), `MuseGlimmerImageProcessorKwargs` (L114), `MuseGlimmerImageProcessor` (L129), `MuseGlimmerVideoProcessorInitKwargs` (L291), `MuseGlimmerVideoProcessor` (L313), `MuseGlimmerModelOutputWithPast` (L512), `MuseGlimmerCausalLMOutputWithPast` (L516), `MuseGlimmerVisionConfig` (L522), `MuseGlimmerTextConfig` (L570), `MuseGlimmerConfig` (L648), `MuseGlimmerRMSNorm` (L690), `MuseGlimmerTextCenteredRMSNorm` (L695) … 12 more top-level declarations. |
| [`src/transformers/models/muse_glimmer/processing_muse_glimmer.py`#L22](../../../../OSS/transformers/src/transformers/models/muse_glimmer/processing_muse_glimmer.py#L22) | Python implementation/support module; key declarations: MuseGlimmerProcessor **Declarations:** `MuseGlimmerProcessor` (L22). |
| [`src/transformers/models/muse_glimmer/video_processing_muse_glimmer.py`#L39](../../../../OSS/transformers/src/transformers/models/muse_glimmer/video_processing_muse_glimmer.py#L39) | patch_size (`int`, *optional*):
    The spatial patch size of the vision encoder, in pixels.
temporal_patch_size (`int`, *optional*):
    The temporal patch size of the vision encoder, in frames.
max_video_frame_tokens (; key declarations: MuseGlimmerVideoProcessorInitKwargs, smart_resize, MuseGlimmerVideoProcessor **Declarations:** `MuseGlimmerVideoProcessorInitKwargs` (L39), `smart_resize` (L60), `MuseGlimmerVideoProcessor` (L96). |
| [`tests/models/muse_glimmer/__init__.py`](../../../../OSS/transformers/tests/models/muse_glimmer/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/muse_glimmer/test_image_processing_muse_glimmer.py`#L36](../../../../OSS/transformers/tests/models/muse_glimmer/test_image_processing_muse_glimmer.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseGlimmerImageProcessingTester` (L36), `MuseGlimmerImageProcessingTest` (L101). |
| [`tests/models/muse_glimmer/test_modeling_muse_glimmer.py`#L43](../../../../OSS/transformers/tests/models/muse_glimmer/test_modeling_muse_glimmer.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseGlimmerVision2TextModelTester` (L43), `MuseGlimmerVision2TextModelTest` (L88), `MuseGlimmerIntegrationTest` (L104). |
| [`tests/models/muse_glimmer/test_processing_muse_glimmer.py`#L46](../../../../OSS/transformers/tests/models/muse_glimmer/test_processing_muse_glimmer.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseGlimmerProcessorTest` (L46). |
| [`tests/models/muse_glimmer/test_video_processing_muse_glimmer.py`#L37](../../../../OSS/transformers/tests/models/muse_glimmer/test_video_processing_muse_glimmer.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseGlimmerVideoProcessingTester` (L37), `MuseGlimmerVideoProcessingTest` (L123). |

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

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
