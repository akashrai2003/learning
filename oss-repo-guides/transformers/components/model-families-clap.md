# Clap model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/clap.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/clap.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `CLAP` (L19), `ClapConfig` (L60), `ClapTextConfig` (L64), `ClapAudioConfig` (L68), `ClapFeatureExtractor` (L72), `ClapProcessor` (L76). |
| [`src/transformers/models/clap/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/clap/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/clap/configuration_clap.py`#L27](../../../../OSS/transformers/src/transformers/models/clap/configuration_clap.py#L27) | CLAP model configuration; key declarations: ClapTextConfig, ClapAudioConfig, ClapConfig **Declarations:** `ClapTextConfig` (L27), `ClapAudioConfig` (L68), `ClapConfig` (L145). |
| [`src/transformers/models/clap/convert_clap_original_pytorch_to_hf.py`#L39](../../../../OSS/transformers/src/transformers/models/clap/convert_clap_original_pytorch_to_hf.py#L39) | Python implementation/support module; key declarations: init_clap, get_config_from_original, rename_state_dict, convert_clap_checkpoint **Declarations:** `init_clap` (L39), `get_config_from_original` (L48), `rename_state_dict` (L60), `convert_clap_checkpoint` (L103). |
| [`src/transformers/models/clap/feature_extraction_clap.py`#L36](../../../../OSS/transformers/src/transformers/models/clap/feature_extraction_clap.py#L36) | Feature extractor class for CLAP.; key declarations: ClapFeatureExtractor **Declarations:** `ClapFeatureExtractor` (L36). |
| [`src/transformers/models/clap/modeling_clap.py`#L47](../../../../OSS/transformers/src/transformers/models/clap/modeling_clap.py#L47) | Generated/copy-linked implementation from `transformers.models.clip.modeling_clip.CLIPTextModelOutput with CLIP->Clap`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.clip.modeling_clip.CLIPTextModelOutput with CLIP->Clap`. **Declarations:** `interpolate` (L47), `window_partition` (L64), `window_reverse` (L85), `contrastive_loss` (L106), `ClapTextModelOutput` (L118), `ClapAudioModelOutput` (L136), `ClapOutput` (L151), `ClapAudioAFFBlock` (L184), `ClapAudioPatchEmbed` (L224), `ClapAudioSelfAttention` (L323), `ClapAudioSelfOutput` (L417), `ClapAudioAttention` (L431) … 12 more top-level declarations. |
| [`src/transformers/models/clap/processing_clap.py`#L26](../../../../OSS/transformers/src/transformers/models/clap/processing_clap.py#L26) | Audio/Text processor class for CLAP; key declarations: ClapProcessor **Declarations:** `ClapProcessor` (L26). |
| [`tests/models/clap/__init__.py`](../../../../OSS/transformers/tests/models/clap/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/clap/test_feature_extraction_clap.py`#L38](../../../../OSS/transformers/tests/models/clap/test_feature_extraction_clap.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.whisper.test_feature_extraction_whisper.WhisperFeatureExtractionTester with Whisper->Clap`. **Declarations:** `ClapFeatureExtractionTester` (L38), `ClapFeatureExtractionTest` (L96). |
| [`tests/models/clap/test_modeling_clap.py`#L51](../../../../OSS/transformers/tests/models/clap/test_modeling_clap.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ClapAudioModelTester` (L51), `ClapAudioModelTest` (L142), `ClapTextModelTester` (L249), `ClapTextModelTest` (L338), `ClapModelTester` (L380), `ClapModelTest` (L438), `ClapModelIntegrationTest` (L501). |
| [`tests/models/clap/test_processing_clap.py`#L28](../../../../OSS/transformers/tests/models/clap/test_processing_clap.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ClapProcessorTest` (L28). |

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
