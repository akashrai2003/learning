# Pocket Tts model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pocket_tts.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/pocket_tts.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Pocket TTS` (L18), `Overview` (L20), `Usage tips` (L30), `Usage` (L38), `Voice` (L40), `e.g. a recording encoded once by the processor's audio tokenizer,` (L82). |
| [`src/transformers/models/pocket_tts/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pocket_tts/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pocket_tts/configuration_pocket_tts.py`#L27](../../../../OSS/transformers/src/transformers/models/pocket_tts/configuration_pocket_tts.py#L27) | latent_dim (`int`, *optional*, defaults to 32):
    Dimension of the continuous audio latents the head predicts (the latent dimension of the audio tokenizer).
condition_dim (`int`, *optional*, defaults to 1024):
    Dime; key declarations: PocketTTSFlowHeadConfig, PocketTTSConfig **Declarations:** `PocketTTSFlowHeadConfig` (L27), `PocketTTSConfig` (L75). |
| [`src/transformers/models/pocket_tts/convert_pocket_tts_to_hf.py`#L189](../../../../OSS/transformers/src/transformers/models/pocket_tts/convert_pocket_tts_to_hf.py#L189) | Converts a Pocket TTS checkpoint (`kyutai/pocket-tts`, one language folder) to the transformers format.; key declarations: permute_for_rope, build_audio_tokenizer_config, build_config, convert_state_dict, build_normalizer, convert_tokenizer, convert_voices, load_voice **Declarations:** `permute_for_rope` (L189), `build_audio_tokenizer_config` (L195), `build_config` (L203), `convert_state_dict` (L218), `build_normalizer` (L283), `convert_tokenizer` (L317), `convert_voices` (L359), `load_voice` (L384), `main` (L390). |
| [`src/transformers/models/pocket_tts/feature_extraction_pocket_tts.py`#L29](../../../../OSS/transformers/src/transformers/models/pocket_tts/feature_extraction_pocket_tts.py#L29) | Constructs a Pocket TTS feature extractor, which prepares voice-prompt waveforms for the audio tokenizer's encoder.

Each waveform optionally ends on a short pause (the original's `end_on_pause`: training prompts end ins; key declarations: PocketTTSFeatureExtractor **Declarations:** `PocketTTSFeatureExtractor` (L29). |
| [`src/transformers/models/pocket_tts/generation_pocket_tts.py`#L41](../../../../OSS/transformers/src/transformers/models/pocket_tts/generation_pocket_tts.py#L41) | Outputs of `PocketTTSForConditionalGeneration.generate`.

Args:
    sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):
        The prompt token ids followed by one `audio_latent_token_id` per genera; key declarations: PocketTTSGenerateOutput, PocketTTSEosThresholdCriteria, PocketTTSGenerationMixin **Declarations:** `PocketTTSGenerateOutput` (L41), `PocketTTSEosThresholdCriteria` (L73), `PocketTTSGenerationMixin` (L122). |
| [`src/transformers/models/pocket_tts/modeling_pocket_tts.py`#L48](../../../../OSS/transformers/src/transformers/models/pocket_tts/modeling_pocket_tts.py#L48) | loss (`torch.Tensor` of shape `()`, *optional*, returned when `labels` is passed):
    Training loss: the LSD flow loss of the target latents plus `config.eos_loss_weight` times the end-of-speech loss.
logits (`torch.Ten; key declarations: PocketTTSOutputWithPast, PocketTTSMLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, PocketTTSAttention, PocketTTSDecoderLayer **Declarations:** `PocketTTSOutputWithPast` (L48), `PocketTTSMLP` (L63), `rotate_half` (L78), `apply_rotary_pos_emb` (L86), `repeat_kv` (L111), `eager_attention_forward` (L123), `PocketTTSAttention` (L149), `PocketTTSDecoderLayer` (L217), `PocketTTSTimestepNorm` (L261), `PocketTTSFlowLayerNorm` (L277), `PocketTTSTimestepEmbedding` (L296), `PocketTTSFlowResBlock` (L320) … 7 more top-level declarations. |
| [`src/transformers/models/pocket_tts/modular_pocket_tts.py`#L44](../../../../OSS/transformers/src/transformers/models/pocket_tts/modular_pocket_tts.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PocketTTSOutputWithPast` (L44), `PocketTTSMLP` (L59), `PocketTTSDecoderLayer` (L62), `PocketTTSTimestepNorm` (L65), `PocketTTSFlowLayerNorm` (L81), `PocketTTSTimestepEmbedding` (L100), `PocketTTSFlowResBlock` (L124), `PocketTTSFlowFinalLayer` (L142), `PocketTTSFlowHead` (L158), `PocketTTSFlowLossWeighting` (L192), `PocketTTSPreTrainedModel` (L214), `PocketTTSModel` (L244) … 1 more top-level declarations. |
| [`src/transformers/models/pocket_tts/processing_pocket_tts.py`#L33](../../../../OSS/transformers/src/transformers/models/pocket_tts/processing_pocket_tts.py#L33) | end_on_pause (`bool`, *optional*):
    Whether to end each voice-prompt waveform on a short pause, as the original does before cloning a voice.
    Defaults to the feature extractor's `end_on_pause`.; key declarations: PocketTTSAudioKwargs, PocketTTSProcessorKwargs, PocketTTSProcessor **Declarations:** `PocketTTSAudioKwargs` (L33), `PocketTTSProcessorKwargs` (L43), `PocketTTSProcessor` (L49). |
| [`tests/models/pocket_tts/__init__.py`](../../../../OSS/transformers/tests/models/pocket_tts/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pocket_tts/test_feature_extraction_pocket_tts.py`#L32](../../../../OSS/transformers/tests/models/pocket_tts/test_feature_extraction_pocket_tts.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PocketTTSFeatureExtractionTester` (L32), `PocketTTSFeatureExtractionTest` (L74). |
| [`tests/models/pocket_tts/test_modeling_pocket_tts.py`#L53](../../../../OSS/transformers/tests/models/pocket_tts/test_modeling_pocket_tts.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PocketTTSModelTester` (L53), `PocketTTSModelTest` (L196), `PocketTTSIntegrationTest` (L494). |
| [`tests/models/pocket_tts/test_processing_pocket_tts.py`#L38](../../../../OSS/transformers/tests/models/pocket_tts/test_processing_pocket_tts.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `conversation` (L38), `training_conversation` (L49), `PocketTTSProcessorTest` (L59), `PocketTTSProcessingIntegrationTest` (L344). |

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
