# Musicflamingo model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/musicflamingo.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/musicflamingo.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Music Flamingo` (L18), `Overview` (L25), `Paper` (L41), `Usage` (L48), `Audio Instruct Mode` (L50), `NOTE: the revision must be used until the chat template marking the assistant turn (for training) is merged` (L193). |
| [`src/transformers/models/musicflamingo/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/musicflamingo/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/musicflamingo/configuration_musicflamingo.py`#L31](../../../../OSS/transformers/src/transformers/models/musicflamingo/configuration_musicflamingo.py#L31) | audio_bos_token_id (`int`, *optional*, defaults to 151670):
    The beginning-of-audio token index used to mark the start of audio spans.
audio_eos_token_id (`int`, *optional*, defaults to 151671):
    The end-of-audio t; key declarations: MusicFlamingoConfig **Declarations:** `MusicFlamingoConfig` (L31). |
| [`src/transformers/models/musicflamingo/convert_audioflamingonext_to_hf.py`#L45](../../../../OSS/transformers/src/transformers/models/musicflamingo/convert_audioflamingonext_to_hf.py#L45) | Convert AudioFlamingoNext checkpoints into the MusicFlamingo Hugging Face layout.; key declarations: _load_json, write_processor, _resolve_component_dir, merge_and_shard_weights, main **Declarations:** `_load_json` (L45), `write_processor` (L52), `_resolve_component_dir` (L126), `merge_and_shard_weights` (L143), `main` (L267). |
| [`src/transformers/models/musicflamingo/convert_musicflamingo_to_hf.py`#L45](../../../../OSS/transformers/src/transformers/models/musicflamingo/convert_musicflamingo_to_hf.py#L45) | Convert MusicFlamingo checkpoints into a Hugging Face repository layout.; key declarations: _load_json, write_processor, _resolve_component_dir, merge_and_shard_weights, main **Declarations:** `_load_json` (L45), `write_processor` (L52), `_resolve_component_dir` (L127), `merge_and_shard_weights` (L144), `main` (L277). |
| [`src/transformers/models/musicflamingo/modeling_musicflamingo.py`#L47](../../../../OSS/transformers/src/transformers/models/musicflamingo/modeling_musicflamingo.py#L47) | Rotary time embedding module used by MusicFlamingo checkpoints.

This is a checkpoint-faithful integration, not a direct implementation of the RoTE formulation described in
(Goel et al., 2024): https://arxiv.org/abs/2410; key declarations: MusicFlamingoRotaryEmbedding, MusicFlamingoPreTrainedModel, MusicFlamingoModelOutputWithPast, MusicFlamingoMultiModalProjector, rotate_half, apply_rotary_time_emb, MusicFlamingoModel, MusicFlamingoCausalLMOutputWithPast **Declarations:** `MusicFlamingoRotaryEmbedding` (L47), `MusicFlamingoPreTrainedModel` (L126), `MusicFlamingoModelOutputWithPast` (L144), `MusicFlamingoMultiModalProjector` (L153), `rotate_half` (L176), `apply_rotary_time_emb` (L183), `MusicFlamingoModel` (L203), `MusicFlamingoCausalLMOutputWithPast` (L377), `MusicFlamingoForConditionalGeneration` (L402). |
| [`src/transformers/models/musicflamingo/modular_musicflamingo.py`#L60](../../../../OSS/transformers/src/transformers/models/musicflamingo/modular_musicflamingo.py#L60) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MusicFlamingoConfig` (L60), `MusicFlamingoProcessor` (L113), `rotate_half` (L175), `apply_rotary_time_emb` (L182), `MusicFlamingoRotaryEmbedding` (L196), `MusicFlamingoPreTrainedModel` (L238), `MusicFlamingoModelOutputWithPast` (L249), `MusicFlamingoModel` (L253), `MusicFlamingoForConditionalGeneration` (L394). |
| [`src/transformers/models/musicflamingo/processing_musicflamingo.py`#L42](../../../../OSS/transformers/src/transformers/models/musicflamingo/processing_musicflamingo.py#L42) | Python implementation/support module; key declarations: MusicFlamingoProcessor **Declarations:** `MusicFlamingoProcessor` (L42). |
| [`tests/models/musicflamingo/__init__.py`](../../../../OSS/transformers/tests/models/musicflamingo/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/musicflamingo/test_modeling_musicflamingo.py`#L46](../../../../OSS/transformers/tests/models/musicflamingo/test_modeling_musicflamingo.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MusicFlamingoModelTester` (L46), `MusicFlamingoForConditionalGenerationModelTest` (L87), `MusicFlamingoForConditionalGenerationIntegrationTest` (L163). |
| [`tests/models/musicflamingo/test_processing_musicflamingo.py`#L32](../../../../OSS/transformers/tests/models/musicflamingo/test_processing_musicflamingo.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MusicFlamingoProcessorTest` (L32). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
