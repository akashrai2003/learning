# Gradium Phonon Tts model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gradium_phonon_tts.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/gradium_phonon_tts.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Gradium Phonon TTS` (L18), `Overview` (L20), `Usage tips` (L40), `Usage` (L49), `Voice` (L51), `Easton (en-us); the checkpoint's own voice: hf_hub_download(model_id, "default-voice.safetensors")` (L72). |
| [`src/transformers/models/gradium_phonon_tts/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gradium_phonon_tts/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gradium_phonon_tts/configuration_gradium_phonon_tts.py`#L33](../../../../OSS/transformers/src/transformers/models/gradium_phonon_tts/configuration_gradium_phonon_tts.py#L33) | latent_dim (`int`, *optional*, defaults to 32):
    Dimension of the continuous audio latents the head predicts (the latent dimension of the audio tokenizer).
condition_dim (`int`, *optional*, defaults to 768):
    Dimen; key declarations: GradiumPhononTTSFlowHeadConfig, GradiumPhononTTSConfig **Declarations:** `GradiumPhononTTSFlowHeadConfig` (L33), `GradiumPhononTTSConfig` (L82). |
| [`src/transformers/models/gradium_phonon_tts/convert_gradium_phonon_tts_to_hf.py`#L127](../../../../OSS/transformers/src/transformers/models/gradium_phonon_tts/convert_gradium_phonon_tts_to_hf.py#L127) | Adds the transformers format to the Gradium Phonon TTS runtime package `kmhf/phonon-40m-en` (config.json,
model.safetensors, tokenizer.json, default-voice.safetensors), next to the runtime's files, and converts its audio; key declarations: build_normalizer, permute_for_rope, build_audio_tokenizer_config, build_conditioner_fields, build_config, merge_configs, convert_audio_tokenizer_state_dict, convert_tokenizer **Declarations:** `build_normalizer` (L127), `permute_for_rope` (L214), `build_audio_tokenizer_config` (L220), `build_conditioner_fields` (L252), `build_config` (L268), `merge_configs` (L320), `convert_audio_tokenizer_state_dict` (L335), `convert_tokenizer` (L359), `load_voice` (L401), `main` (L406). |
| [`src/transformers/models/gradium_phonon_tts/generation_gradium_phonon_tts.py`#L18](../../../../OSS/transformers/src/transformers/models/gradium_phonon_tts/generation_gradium_phonon_tts.py#L18) | Python implementation/support module; key declarations: GradiumPhononTTSGenerationMixin **Declarations:** `GradiumPhononTTSGenerationMixin` (L18). |
| [`src/transformers/models/gradium_phonon_tts/modeling_gradium_phonon_tts.py`#L46](../../../../OSS/transformers/src/transformers/models/gradium_phonon_tts/modeling_gradium_phonon_tts.py#L46) | The normalization closing the time embeddings: the input divided by its standard deviation (unbiased variance, no
centring), scaled by a learnt weight. Neither a LayerNorm (no centring) nor an RMSNorm (variance, not mean; key declarations: GradiumPhononTTSTimestepNorm, GradiumPhononTTSMLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, GradiumPhononTTSAttention, GradiumPhononTTSDecoderLayer **Declarations:** `GradiumPhononTTSTimestepNorm` (L46), `GradiumPhononTTSMLP` (L62), `rotate_half` (L77), `apply_rotary_pos_emb` (L85), `repeat_kv` (L110), `eager_attention_forward` (L122), `GradiumPhononTTSAttention` (L148), `GradiumPhononTTSDecoderLayer` (L216), `GradiumPhononTTSTimestepEmbedding` (L260), `GradiumPhononTTSFlowLossWeighting` (L284), `GradiumPhononTTSPreTrainedModel` (L306), `GradiumPhononTTSRotaryEmbedding` (L341) … 7 more top-level declarations. |
| [`src/transformers/models/gradium_phonon_tts/modular_gradium_phonon_tts.py`#L33](../../../../OSS/transformers/src/transformers/models/gradium_phonon_tts/modular_gradium_phonon_tts.py#L33) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GradiumPhononTTSFlowHeadConfig` (L33), `GradiumPhononTTSConfig` (L63), `GradiumPhononTTSTimestepNorm` (L139), `GradiumPhononTTSPreTrainedModel` (L145), `GradiumPhononTTSModel` (L154), `GradiumPhononTTSForConditionalGeneration` (L191). |
| [`tests/models/gradium_phonon_tts/__init__.py`](../../../../OSS/transformers/tests/models/gradium_phonon_tts/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gradium_phonon_tts/test_modeling_gradium_phonon_tts.py`#L40](../../../../OSS/transformers/tests/models/gradium_phonon_tts/test_modeling_gradium_phonon_tts.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GradiumPhononTTSModelTester` (L40), `GradiumPhononTTSModelTest` (L97), `GradiumPhononTTSIntegrationTest` (L143). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
