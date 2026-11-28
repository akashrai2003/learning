# Wavlm model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/wavlm.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/wavlm.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `WavLM` (L18), `Overview` (L21), `Usage tips` (L45), `Resources` (L53), `WavLMConfig` (L58), `WavLMModel` (L62). |
| [`src/transformers/models/wavlm/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/wavlm/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/wavlm/configuration_wavlm.py`#L27](../../../../OSS/transformers/src/transformers/models/wavlm/configuration_wavlm.py#L27) | WavLM model configuration; key declarations: WavLMConfig **Declarations:** `WavLMConfig` (L27). |
| [`src/transformers/models/wavlm/convert_wavlm_original_pytorch_checkpoint_to_pytorch.py`#L66](../../../../OSS/transformers/src/transformers/models/wavlm/convert_wavlm_original_pytorch_checkpoint_to_pytorch.py#L66) | Convert WavLM checkpoint.; key declarations: set_recursively, recursively_load_weights, load_conv_layer, convert_wavlm_checkpoint **Declarations:** `set_recursively` (L66), `recursively_load_weights` (L94), `load_conv_layer` (L138), `convert_wavlm_checkpoint` (L179). |
| [`src/transformers/models/wavlm/convert_wavlm_original_s3prl_checkpoint_to_pytorch.py`#L34](../../../../OSS/transformers/src/transformers/models/wavlm/convert_wavlm_original_s3prl_checkpoint_to_pytorch.py#L34) | Convert Hubert checkpoint.; key declarations: convert_classification, convert_diarization, convert_xvector, convert_s3prl_checkpoint **Declarations:** `convert_classification` (L34), `convert_diarization` (L43), `convert_xvector` (L50), `convert_s3prl_checkpoint` (L69). |
| [`src/transformers/models/wavlm/modeling_wavlm.py`#L42](../../../../OSS/transformers/src/transformers/models/wavlm/modeling_wavlm.py#L42) | Multi-headed attention from 'Attention Is All You Need' paper; key declarations: WavLMSamePadLayer, WavLMPositionalConvEmbedding, WavLMFeatureProjection, WavLMAttention, WavLMFeedForward, WavLMEncoderLayer, WavLMEncoderLayerStableLayerNorm, WavLMEncoder **Declarations:** `WavLMSamePadLayer` (L42), `WavLMPositionalConvEmbedding` (L53), `WavLMFeatureProjection` (L98), `WavLMAttention` (L113), `WavLMFeedForward` (L278), `WavLMEncoderLayer` (L302), `WavLMEncoderLayerStableLayerNorm` (L345), `WavLMEncoder` (L383), `WavLMEncoderStableLayerNorm` (L433), `WavLMGumbelVectorQuantizer` (L487), `AMSoftmaxLoss` (L557), `WavLMPreTrainedModel` (L581) … 12 more top-level declarations. |
| [`src/transformers/models/wavlm/modular_wavlm.py`#L32](../../../../OSS/transformers/src/transformers/models/wavlm/modular_wavlm.py#L32) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `WavLMPositionalConvEmbedding` (L32), `WavLMFeatureProjection` (L36), `WavLMAttention` (L40), `WavLMFeedForward` (L205), `WavLMEncoderLayer` (L209), `WavLMEncoderLayerStableLayerNorm` (L252), `WavLMEncoder` (L290), `WavLMEncoderStableLayerNorm` (L340), `WavLMGumbelVectorQuantizer` (L394), `WavLMPreTrainedModel` (L464), `WavLMModel` (L519), `WavLMForCTC` (L523) … 3 more top-level declarations. |
| [`tests/models/wavlm/__init__.py`](../../../../OSS/transformers/tests/models/wavlm/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/wavlm/test_modeling_wavlm.py`#L49](../../../../OSS/transformers/tests/models/wavlm/test_modeling_wavlm.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `WavLMModelTester` (L49), `WavLMModelTest` (L275), `WavLMModelIntegrationTest` (L411). |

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
