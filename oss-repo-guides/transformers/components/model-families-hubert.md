# Hubert model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/hubert.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/hubert.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `HuBERT` (L25), `Quantization` (L82), `Notes` (L116), `HubertConfig` (L120), `HubertModel` (L125), `HubertForCTC` (L130). |
| [`src/transformers/models/hubert/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/hubert/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/hubert/configuration_hubert.py`#L27](../../../../OSS/transformers/src/transformers/models/hubert/configuration_hubert.py#L27) | Hubert model configuration; key declarations: HubertConfig **Declarations:** `HubertConfig` (L27). |
| [`src/transformers/models/hubert/convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py`#L43](../../../../OSS/transformers/src/transformers/models/hubert/convert_distilhubert_original_s3prl_checkpoint_to_pytorch.py#L43) | Convert Hubert checkpoint.; key declarations: set_recursively, recursively_load_weights, load_conv_layer, convert_config, convert_hubert_checkpoint **Declarations:** `set_recursively` (L43), `recursively_load_weights` (L71), `load_conv_layer` (L113), `convert_config` (L153), `convert_hubert_checkpoint` (L187). |
| [`src/transformers/models/hubert/convert_hubert_original_pytorch_checkpoint_to_pytorch.py`#L57](../../../../OSS/transformers/src/transformers/models/hubert/convert_hubert_original_pytorch_checkpoint_to_pytorch.py#L57) | Convert Hubert checkpoint.; key declarations: set_recursively, recursively_load_weights, load_conv_layer, convert_hubert_checkpoint **Declarations:** `set_recursively` (L57), `recursively_load_weights` (L91), `load_conv_layer` (L141), `convert_hubert_checkpoint` (L182). |
| [`src/transformers/models/hubert/convert_hubert_original_s3prl_checkpoint_to_pytorch.py`#L30](../../../../OSS/transformers/src/transformers/models/hubert/convert_hubert_original_s3prl_checkpoint_to_pytorch.py#L30) | Convert Hubert checkpoint.; key declarations: convert_s3prl_checkpoint **Declarations:** `convert_s3prl_checkpoint` (L30). |
| [`src/transformers/models/hubert/modeling_hubert.py`#L48](../../../../OSS/transformers/src/transformers/models/hubert/modeling_hubert.py#L48) | Construct the features from raw audio waveform; key declarations: HubertPositionalConvEmbedding, HubertSamePadLayer, HubertNoLayerNormConvLayer, HubertLayerNormConvLayer, HubertGroupNormConvLayer, HubertFeatureEncoder, HubertFeatureProjection, eager_attention_forward **Declarations:** `HubertPositionalConvEmbedding` (L48), `HubertSamePadLayer` (L98), `HubertNoLayerNormConvLayer` (L109), `HubertLayerNormConvLayer` (L130), `HubertGroupNormConvLayer` (L157), `HubertFeatureEncoder` (L181), `HubertFeatureProjection` (L219), `eager_attention_forward` (L237), `HubertAttention` (L265), `HubertFeedForward` (L350), `HubertEncoderLayer` (L374), `HubertEncoder` (L408) … 8 more top-level declarations. |
| [`src/transformers/models/hubert/modular_hubert.py`#L41](../../../../OSS/transformers/src/transformers/models/hubert/modular_hubert.py#L41) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HubertPositionalConvEmbedding` (L41), `HubertSamePadLayer` (L91), `HubertFeatureEncoder` (L95), `HubertFeatureProjection` (L99), `HubertEncoder` (L117), `HubertEncoderStableLayerNorm` (L121), `HubertPreTrainedModel` (L126), `HubertModel` (L194), `HubertForCTC` (L289), `HubertForSequenceClassification` (L293). |
| [`tests/models/hubert/__init__.py`](../../../../OSS/transformers/tests/models/hubert/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/hubert/test_modeling_hubert.py`#L48](../../../../OSS/transformers/tests/models/hubert/test_modeling_hubert.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HubertModelTester` (L48), `HubertModelTest` (L284), `HubertRobustModelTest` (L414), `HubertUtilsTest` (L537), `HubertModelIntegrationTest` (L566). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
