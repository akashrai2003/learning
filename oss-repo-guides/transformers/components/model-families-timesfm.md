# Timesfm model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/timesfm.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/timesfm.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TimesFM` (L18), `Overview` (L21), `Convert inputs to sequence of tensors` (L56), `Get predictions from the pre-trained model` (L63), `TimesFmConfig` (L70), `TimesFmModel` (L74). |
| [`src/transformers/models/timesfm/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/timesfm/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/timesfm/configuration_timesfm.py`#L24](../../../../OSS/transformers/src/transformers/models/timesfm/configuration_timesfm.py#L24) | TimesFM model configuration; key declarations: TimesFmConfig **Declarations:** `TimesFmConfig` (L24). |
| [`src/transformers/models/timesfm/convert_timesfm_original_to_hf.py`#L23](../../../../OSS/transformers/src/transformers/models/timesfm/convert_timesfm_original_to_hf.py#L23) | Recursively retrieves an attribute from an object, handling list/tuple indexing if present.; key declarations: get_nested_attr, write_model, check_outputs, main **Declarations:** `get_nested_attr` (L23), `write_model` (L36), `check_outputs` (L150), `main` (L244). |
| [`src/transformers/models/timesfm/modeling_timesfm.py`#L46](../../../../OSS/transformers/src/transformers/models/timesfm/modeling_timesfm.py#L46) | loc (`torch.Tensor` of shape `(batch_size, )`):
    The mean of the time series inputs.
scale (`torch.Tensor` of shape `(batch_size,)`):
    The scale of the time series inputs.; key declarations: TimesFmOutput, TimesFmOutputForPrediction, TimesFmMLP, TimesFmResidualBlock, TimesFmRMSNorm, TimesFmPositionalEmbedding, simple_eager_attention_forward, TimesFmAttention **Declarations:** `TimesFmOutput` (L46), `TimesFmOutputForPrediction` (L60), `TimesFmMLP` (L75), `TimesFmResidualBlock` (L97), `TimesFmRMSNorm` (L120), `TimesFmPositionalEmbedding` (L140), `simple_eager_attention_forward` (L185), `TimesFmAttention` (L207), `TimesFmDecoderLayer` (L267), `TimesFmPreTrainedModel` (L300), `TimesFmModel` (L331), `TimesFmModelForPrediction` (L565). |
| [`src/transformers/models/timesfm/modular_timesfm.py`#L42](../../../../OSS/transformers/src/transformers/models/timesfm/modular_timesfm.py#L42) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `TimesFmOutput` (L42), `TimesFmOutputForPrediction` (L56), `TimesFmMLP` (L71), `TimesFmResidualBlock` (L93), `TimesFmRMSNorm` (L115), `TimesFmPositionalEmbedding` (L119), `TimesFmAttention` (L164), `TimesFmDecoderLayer` (L224), `TimesFmPreTrainedModel` (L257), `TimesFmModel` (L288), `TimesFmModelForPrediction` (L522). |
| [`tests/models/timesfm/__init__.py`](../../../../OSS/transformers/tests/models/timesfm/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/timesfm/test_modeling_timesfm.py`#L36](../../../../OSS/transformers/tests/models/timesfm/test_modeling_timesfm.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TimesFmModelTester` (L36), `TimesFmModelTest` (L113), `TimesFmModelIntegrationTests` (L206). |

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
