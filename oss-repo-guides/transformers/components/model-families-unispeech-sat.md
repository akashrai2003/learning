# Unispeech Sat model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/unispeech-sat.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/unispeech-sat.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `UniSpeech-SAT` (L18), `Overview` (L25), `Usage tips` (L49), `Resources` (L57), `UniSpeechSatConfig` (L62), `UniSpeechSat specific outputs` (L66). |
| [`src/transformers/models/unispeech_sat/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/unispeech_sat/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/unispeech_sat/configuration_unispeech_sat.py`#L27](../../../../OSS/transformers/src/transformers/models/unispeech_sat/configuration_unispeech_sat.py#L27) | UniSpeechSat model configuration; key declarations: UniSpeechSatConfig **Declarations:** `UniSpeechSatConfig` (L27). |
| [`src/transformers/models/unispeech_sat/convert_unispeech_original_s3prl_checkpoint_to_pytorch.py`#L34](../../../../OSS/transformers/src/transformers/models/unispeech_sat/convert_unispeech_original_s3prl_checkpoint_to_pytorch.py#L34) | Convert Hubert checkpoint.; key declarations: convert_classification, convert_diarization, convert_xvector, convert_s3prl_checkpoint **Declarations:** `convert_classification` (L34), `convert_diarization` (L43), `convert_xvector` (L50), `convert_s3prl_checkpoint` (L69). |
| [`src/transformers/models/unispeech_sat/convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py`#L62](../../../../OSS/transformers/src/transformers/models/unispeech_sat/convert_unispeech_sat_original_pytorch_checkpoint_to_pytorch.py#L62) | Convert UniSpeechSat checkpoint.; key declarations: set_recursively, recursively_load_weights, load_conv_layer, convert_unispeech_sat_checkpoint **Declarations:** `set_recursively` (L62), `recursively_load_weights` (L91), `load_conv_layer` (L138), `convert_unispeech_sat_checkpoint` (L183). |
| [`src/transformers/models/unispeech_sat/modeling_unispeech_sat.py`#L66](../../../../OSS/transformers/src/transformers/models/unispeech_sat/modeling_unispeech_sat.py#L66) | loss (*optional*, returned when model is in train mode, `torch.Tensor` of shape `(1,)`):
    Total loss as the sum of the contrastive loss (L_m) and the diversity loss (L_d) as stated in the [official
    paper](https://; key declarations: UniSpeechSatForPreTrainingOutput, UniSpeechSatSamePadLayer, UniSpeechSatPositionalConvEmbedding, UniSpeechSatNoLayerNormConvLayer, UniSpeechSatLayerNormConvLayer, UniSpeechSatGroupNormConvLayer, UniSpeechSatFeatureEncoder, UniSpeechSatFeatureProjection **Declarations:** `UniSpeechSatForPreTrainingOutput` (L66), `UniSpeechSatSamePadLayer` (L92), `UniSpeechSatPositionalConvEmbedding` (L103), `UniSpeechSatNoLayerNormConvLayer` (L148), `UniSpeechSatLayerNormConvLayer` (L169), `UniSpeechSatGroupNormConvLayer` (L196), `UniSpeechSatFeatureEncoder` (L220), `UniSpeechSatFeatureProjection` (L261), `eager_attention_forward` (L276), `UniSpeechSatAttention` (L304), `UniSpeechSatFeedForward` (L389), `UniSpeechSatEncoderLayer` (L413) … 12 more top-level declarations. |
| [`src/transformers/models/unispeech_sat/modular_unispeech_sat.py`#L57](../../../../OSS/transformers/src/transformers/models/unispeech_sat/modular_unispeech_sat.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `UniSpeechSatForPreTrainingOutput` (L57), `UniSpeechSatPositionalConvEmbedding` (L83), `UniSpeechSatFeatureEncoder` (L87), `UniSpeechSatFeatureProjection` (L91), `UniSpeechSatEncoder` (L95), `UniSpeechSatEncoderStableLayerNorm` (L99), `UniSpeechSatGumbelVectorQuantizer` (L103), `UniSpeechSatPreTrainedModel` (L153), `UniSpeechSatModel` (L233), `UniSpeechSatForPreTraining` (L299), `UniSpeechSatForCTC` (L400), `UniSpeechSatForSequenceClassification` (L404) … 2 more top-level declarations. |
| [`tests/models/unispeech_sat/__init__.py`](../../../../OSS/transformers/tests/models/unispeech_sat/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/unispeech_sat/test_modeling_unispeech_sat.py`#L51](../../../../OSS/transformers/tests/models/unispeech_sat/test_modeling_unispeech_sat.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `UniSpeechSatModelTester` (L51), `UniSpeechSatModelTest` (L343), `UniSpeechSatRobustModelTest` (L532), `UniSpeechSatModelIntegrationTest` (L737). |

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
