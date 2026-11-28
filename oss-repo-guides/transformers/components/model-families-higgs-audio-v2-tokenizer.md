# Higgs Audio V2 Tokenizer model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/higgs_audio_v2_tokenizer.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/higgs_audio_v2_tokenizer.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Higgs Audio V2 Tokenizer` (L18), `Overview` (L20), `Usage` (L31), `load model and feature extractor` (L39), `load audio sample` (L44), `encode and decode` (L50). |
| [`src/transformers/models/higgs_audio_v2_tokenizer/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2_tokenizer/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/higgs_audio_v2_tokenizer/configuration_higgs_audio_v2_tokenizer.py`#L34](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2_tokenizer/configuration_higgs_audio_v2_tokenizer.py#L34) | target_bandwidths (`List[float]`, *optional*, defaults to `[0.5, 1, 1.5, 2]`):
    The range of different bandwidths (in kbps) the model can encode audio with.
kernel_size (`int`, *optional*, defaults to 3):
    Kernel s; key declarations: HiggsAudioV2TokenizerConfig **Declarations:** `HiggsAudioV2TokenizerConfig` (L34). |
| [`src/transformers/models/higgs_audio_v2_tokenizer/convert_higgs_audio_v2_tokenizer_to_hf.py`#L73](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2_tokenizer/convert_higgs_audio_v2_tokenizer_to_hf.py#L73) | Combine weight_v and weight_g from weight normalization into a plain weight.; key declarations: convert_key, compute_weight_from_weight_norm, convert_model, create_feature_extractor, main **Declarations:** `convert_key` (L73), `compute_weight_from_weight_norm` (L79), `convert_model` (L86), `create_feature_extractor` (L156), `main` (L168). |
| [`src/transformers/models/higgs_audio_v2_tokenizer/modeling_higgs_audio_v2_tokenizer.py`#L43](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2_tokenizer/modeling_higgs_audio_v2_tokenizer.py#L43) | An abstract class to handle weights initialization and a simple interface for downloading and loading pretrained
models.; key declarations: HiggsAudioV2TokenizerPreTrainedModel, HiggsAudioV2TokenizerEuclideanCodebook, HiggsAudioV2TokenizerVectorQuantization, HiggsAudioV2TokenizerOutput, HiggsAudioV2TokenizerEncoderOutput, HiggsAudioV2TokenizerDecoderOutput, HiggsAudioV2TokenizerResidualUnit, HiggsAudioV2TokenizerSemanticEncoderBlock **Declarations:** `HiggsAudioV2TokenizerPreTrainedModel` (L43), `HiggsAudioV2TokenizerEuclideanCodebook` (L161), `HiggsAudioV2TokenizerVectorQuantization` (L192), `HiggsAudioV2TokenizerOutput` (L213), `HiggsAudioV2TokenizerEncoderOutput` (L227), `HiggsAudioV2TokenizerDecoderOutput` (L238), `HiggsAudioV2TokenizerResidualUnit` (L248), `HiggsAudioV2TokenizerSemanticEncoderBlock` (L275), `SemanticEncoder` (L297), `SemanticDecoderBlock` (L327), `SemanticDecoder` (L361), `HiggsAudioV2TokenizerResidualVectorQuantization` (L401) … 1 more top-level declarations. |
| [`src/transformers/models/higgs_audio_v2_tokenizer/modular_higgs_audio_v2_tokenizer.py`#L32](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2_tokenizer/modular_higgs_audio_v2_tokenizer.py#L32) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HiggsAudioV2TokenizerConfig` (L32), `HiggsAudioV2TokenizerPreTrainedModel` (L106), `HiggsAudioV2TokenizerEuclideanCodebook` (L111), `HiggsAudioV2TokenizerVectorQuantization` (L114), `HiggsAudioV2TokenizerModel` (L136). |
| [`tests/models/higgs_audio_v2_tokenizer/__init__.py`](../../../../OSS/transformers/tests/models/higgs_audio_v2_tokenizer/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/higgs_audio_v2_tokenizer/test_modeling_higgs_audio_v2_tokenizer.py`#L40](../../../../OSS/transformers/tests/models/higgs_audio_v2_tokenizer/test_modeling_higgs_audio_v2_tokenizer.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HiggsAudioV2TokenizerModelTester` (L40), `HiggsAudioV2TokenizerModelTest` (L103). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
