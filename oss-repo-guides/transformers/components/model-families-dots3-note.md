# Dots3 Note model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/dots3_note.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/dots3_note.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Dots 3 Note Preview` (L18), `Usage` (L33), `Text` (L67), `Audio: replace the path with a local recording.` (L70), `Video frames. Pass audio separately to include the soundtrack.` (L76), `Dots3NoteConfig` (L86). |
| [`src/transformers/models/dots3_note/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/dots3_note/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/dots3_note/configuration_dots3_note.py`#L28](../../../../OSS/transformers/src/transformers/models/dots3_note/configuration_dots3_note.py#L28) | mlp_layer_types (`list[str]`, *optional*):
    Dense or sparse MLP for each layer. Expert counts are specified through `per_layer_config`.
router_scaling_factor (`float`, *optional*, defaults to 1.0):
    Scale applied t; key declarations: Dots3NoteVisionConfig, Dots3NoteAudioConfig, Dots3NoteTextConfig, Dots3NoteConfig **Declarations:** `Dots3NoteVisionConfig` (L28), `Dots3NoteAudioConfig` (L111), `Dots3NoteTextConfig` (L186), `Dots3NoteConfig` (L382). |
| [`src/transformers/models/dots3_note/feature_extraction_dots3_note.py`#L36](../../../../OSS/transformers/src/transformers/models/dots3_note/feature_extraction_dots3_note.py#L36) | Convert 16 kHz mono waveforms into Dots 3 Note Preview log-mel chunks.; key declarations: Dots3NoteFeatureExtractor **Declarations:** `Dots3NoteFeatureExtractor` (L36). |
| [`src/transformers/models/dots3_note/modeling_dots3_note.py`#L60](../../../../OSS/transformers/src/transformers/models/dots3_note/modeling_dots3_note.py#L60) | Applies interleaved Rotary Position Embedding to the query and key tensors.

DeepSeek lays the rotary dimensions out in interleaved pairs `(x0, x1), (x2, x3), ...`, each rotated by a
single frequency. We compute that rot; key declarations: Dots3NoteRMSNorm, Dots3NoteTextRotaryEmbedding, apply_rotary_pos_emb_interleave, Dots3NoteTextIndexer, Dots3NoteTextMLP, Dots3NoteTextTopkRouter, Dots3NoteExperts, Dots3NoteTextMoE **Declarations:** `Dots3NoteRMSNorm` (L60), `Dots3NoteTextRotaryEmbedding` (L80), `apply_rotary_pos_emb_interleave` (L153), `Dots3NoteTextIndexer` (L192), `Dots3NoteTextMLP` (L285), `Dots3NoteTextTopkRouter` (L301), `Dots3NoteExperts` (L343), `Dots3NoteTextMoE` (L382), `repeat_kv` (L406), `eager_attention_forward` (L418), `Dots3NoteTextAttention` (L443), `Dots3NoteTextDecoderLayer` (L617) … 12 more top-level declarations. |
| [`src/transformers/models/dots3_note/modular_dots3_note.py`#L100](../../../../OSS/transformers/src/transformers/models/dots3_note/modular_dots3_note.py#L100) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Dots3NoteVisionConfig` (L100), `Dots3NoteAudioConfig` (L178), `Dots3NoteTextConfig` (L245), `Dots3NoteConfig` (L406), `Dots3NoteRMSNorm` (L437), `Dots3NoteTextRotaryEmbedding` (L441), `Dots3NoteTextIndexer` (L445), `Dots3NoteTextMLP` (L449), `Dots3NoteTextTopkRouter` (L453), `Dots3NoteExperts` (L457), `Dots3NoteTextMoE` (L461), `Dots3NoteTextAttention` (L470) … 12 more top-level declarations. |
| [`src/transformers/models/dots3_note/processing_dots3_note.py`#L25](../../../../OSS/transformers/src/transformers/models/dots3_note/processing_dots3_note.py#L25) | Python implementation/support module; key declarations: Dots3NoteProcessor **Declarations:** `Dots3NoteProcessor` (L25). |
| [`tests/models/dots3_note/__init__.py`#L1](../../../../OSS/transformers/tests/models/dots3_note/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/dots3_note/test_feature_extraction_dots3_note.py`#L25](../../../../OSS/transformers/tests/models/dots3_note/test_feature_extraction_dots3_note.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Dots3NoteFeatureExtractorTest` (L25). |
| [`tests/models/dots3_note/test_modeling_dots3_note.py`#L49](../../../../OSS/transformers/tests/models/dots3_note/test_modeling_dots3_note.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Dots3NoteTextModelTester` (L49), `Dots3NoteTextModelTest` (L83), `Dots3NoteVision2TextModelTester` (L106), `Dots3NoteAudio2TextModelTester` (L177), `Dots3NoteVision2TextModelTest` (L246), `Dots3NoteAudio2TextModelTest` (L278), `Dots3NoteHubIntegrationTest` (L305). |
| [`tests/models/dots3_note/test_processing_dots3_note.py`#L31](../../../../OSS/transformers/tests/models/dots3_note/test_processing_dots3_note.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Dots3NoteProcessorTest` (L31). |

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
