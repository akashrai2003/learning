# Sew model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sew.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sew.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SEW` (L18), `Overview` (L25), `Usage tips` (L43), `Resources` (L49), `SEWConfig` (L54), `SEWModel` (L58). |
| [`src/transformers/models/sew/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sew/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sew/configuration_sew.py`#L27](../../../../OSS/transformers/src/transformers/models/sew/configuration_sew.py#L27) | SEW model configuration; key declarations: SEWConfig **Declarations:** `SEWConfig` (L27). |
| [`src/transformers/models/sew/convert_sew_original_pytorch_checkpoint_to_pytorch.py`#L60](../../../../OSS/transformers/src/transformers/models/sew/convert_sew_original_pytorch_checkpoint_to_pytorch.py#L60) | Convert SEW checkpoint.; key declarations: set_recursively, recursively_load_weights, load_conv_layer, convert_config, convert_sew_checkpoint **Declarations:** `set_recursively` (L60), `recursively_load_weights` (L88), `load_conv_layer` (L132), `convert_config` (L172), `convert_sew_checkpoint` (L222). |
| [`src/transformers/models/sew/modeling_sew.py`#L49](../../../../OSS/transformers/src/transformers/models/sew/modeling_sew.py#L49) | Construct the features from raw audio waveform; key declarations: SEWNoLayerNormConvLayer, SEWLayerNormConvLayer, SEWGroupNormConvLayer, SEWPositionalConvEmbedding, SEWSamePadLayer, SEWUpsampling, SEWFeatureEncoder, eager_attention_forward **Declarations:** `SEWNoLayerNormConvLayer` (L49), `SEWLayerNormConvLayer` (L70), `SEWGroupNormConvLayer` (L97), `SEWPositionalConvEmbedding` (L121), `SEWSamePadLayer` (L164), `SEWUpsampling` (L175), `SEWFeatureEncoder` (L197), `eager_attention_forward` (L235), `SEWAttention` (L263), `SEWFeedForward` (L348), `SEWEncoderLayer` (L372), `SEWEncoder` (L406) … 5 more top-level declarations. |
| [`src/transformers/models/sew/modular_sew.py`#L51](../../../../OSS/transformers/src/transformers/models/sew/modular_sew.py#L51) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SEWNoLayerNormConvLayer` (L51), `SEWLayerNormConvLayer` (L55), `SEWGroupNormConvLayer` (L59), `SEWPositionalConvEmbedding` (L63), `SEWSamePadLayer` (L106), `SEWUpsampling` (L110), `SEWFeatureEncoder` (L132), `SEWAttention` (L136), `SEWFeedForward` (L140), `SEWEncoderLayer` (L144), `SEWEncoder` (L148), `SEWPreTrainedModel` (L220) … 3 more top-level declarations. |
| [`tests/models/sew/__init__.py`](../../../../OSS/transformers/tests/models/sew/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sew/test_modeling_sew.py`#L48](../../../../OSS/transformers/tests/models/sew/test_modeling_sew.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SEWModelTester` (L48), `SEWModelTest` (L260), `SEWUtilsTest` (L389), `SEWModelIntegrationTest` (L418). |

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
