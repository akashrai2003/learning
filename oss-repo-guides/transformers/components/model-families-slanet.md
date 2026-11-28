# Slanet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/slanet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/slanet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SLANet` (L18), `Overview` (L21), `Model Architecture` (L25), `Usage` (L29), `Single input inference` (L31), `SLANetConfig` (L64). |
| [`src/transformers/models/slanet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/slanet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/slanet/configuration_slanet.py`#L31](../../../../OSS/transformers/src/transformers/models/slanet/configuration_slanet.py#L31) | post_conv_out_channels (`int`, *optional*, defaults to 96):
    Number of output channels for the post-encoder convolution layer.
out_channels (`int`, *optional*, defaults to 50):
    Vocabulary size for the table struct; key declarations: SLANetConfig **Declarations:** `SLANetConfig` (L31). |
| [`src/transformers/models/slanet/modeling_slanet.py`#L42](../../../../OSS/transformers/src/transformers/models/slanet/modeling_slanet.py#L42) | head_hidden_states (`tuple(torch.Tensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_states=True`):
    Hidden-states of the SLANetSLAHead at each prediction step, vari; key declarations: SLANetPreTrainedModel, SLANetForTableRecognitionOutput, SLANetAttentionGRUCell, SLANetMLP, SLANetSLAHead, SLANetConvLayer, SLANetDepthwiseSeparableConvLayer, SLANetBottleneck **Declarations:** `SLANetPreTrainedModel` (L42), `SLANetForTableRecognitionOutput` (L78), `SLANetAttentionGRUCell` (L90), `SLANetMLP` (L123), `SLANetSLAHead` (L137), `SLANetConvLayer` (L189), `SLANetDepthwiseSeparableConvLayer` (L222), `SLANetBottleneck` (L263), `SLANetCSPLayer` (L291), `SLANetCSPPAN` (L331), `SLANetBackbone` (L427), `SLANetForTableRecognition` (L454). |
| [`src/transformers/models/slanet/modular_slanet.py`#L46](../../../../OSS/transformers/src/transformers/models/slanet/modular_slanet.py#L46) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SLANetConfig` (L46), `SLANetPreTrainedModel` (L88), `SLANetForTableRecognitionOutput` (L119), `SLANetSLAHead` (L131), `SLANetConvLayer` (L135), `SLANetDepthwiseSeparableConvLayer` (L139), `SLANetBottleneck` (L158), `SLANetCSPLayer` (L186), `SLANetCSPPAN` (L226), `SLANetBackbone` (L322), `SLANetForTableRecognition` (L349). |
| [`tests/models/slanet/__init__.py`](../../../../OSS/transformers/tests/models/slanet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/slanet/test_modeling_slanet.py`#L46](../../../../OSS/transformers/tests/models/slanet/test_modeling_slanet.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SLANetModelTester` (L46), `SLANetModelTest` (L109), `SLANetModelIntegrationTest` (L188). |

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

**Coverage note:** these 7 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
