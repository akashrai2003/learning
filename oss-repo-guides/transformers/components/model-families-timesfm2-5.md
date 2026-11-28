# Timesfm2 5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/timesfm2_5.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/timesfm2_5.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TimesFM 2.5` (L25), `Overview` (L27), `Usage example` (L39), `TimesFm2_5Config` (L66), `TimesFm2_5Model` (L70), `TimesFm2_5ModelForPrediction` (L75). |
| [`src/transformers/models/timesfm2_5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/timesfm2_5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/timesfm2_5/configuration_timesfm2_5.py`#L30](../../../../OSS/transformers/src/transformers/models/timesfm2_5/configuration_timesfm2_5.py#L30) | patch_length (`int`, *optional*, defaults to 32):
    The length of one patch in the input sequence.
context_length (`int`, *optional*, defaults to 16384):
    The length of the input context.
horizon_length (`int`, *opt; key declarations: TimesFm2_5Config **Declarations:** `TimesFm2_5Config` (L30). |
| [`src/transformers/models/timesfm2_5/convert_timesfm2_5_original_to_hf.py`#L38](../../../../OSS/transformers/src/transformers/models/timesfm2_5/convert_timesfm2_5_original_to_hf.py#L38) | Recursively retrieves an attribute from an object, handling list/tuple indexing if present.; key declarations: get_nested_attr, download_checkpoint_from_hub, write_model, check_outputs, main **Declarations:** `get_nested_attr` (L38), `download_checkpoint_from_hub` (L51), `write_model` (L63), `check_outputs` (L230), `main` (L324). |
| [`src/transformers/models/timesfm2_5/modeling_timesfm2_5.py`#L47](../../../../OSS/transformers/src/transformers/models/timesfm2_5/modeling_timesfm2_5.py#L47) | context_mu (`torch.Tensor` of shape `(batch_size, num_patches)`):
    Running means computed per input patch during normalization.
context_sigma (`torch.Tensor` of shape `(batch_size, num_patches)`):
    Running standard; key declarations: TimesFm2_5Output, TimesFm2_5OutputForPrediction, TimesFm2_5MLP, TimesFm2_5ResidualBlock, TimesFm2_5RMSNorm, TimesFm2_5RotaryEmbedding, rotate_half, apply_rotary_pos_emb **Declarations:** `TimesFm2_5Output` (L47), `TimesFm2_5OutputForPrediction` (L64), `TimesFm2_5MLP` (L79), `TimesFm2_5ResidualBlock` (L94), `TimesFm2_5RMSNorm` (L120), `TimesFm2_5RotaryEmbedding` (L140), `rotate_half` (L186), `apply_rotary_pos_emb` (L194), `repeat_kv` (L219), `eager_attention_forward` (L231), `TimesFm2_5Attention` (L257), `TimesFm2_5DecoderLayer` (L334) … 4 more top-level declarations. |
| [`src/transformers/models/timesfm2_5/modular_timesfm2_5.py`#L57](../../../../OSS/transformers/src/transformers/models/timesfm2_5/modular_timesfm2_5.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `TimesFm2_5Config` (L57), `TimesFm2_5Output` (L115), `TimesFm2_5OutputForPrediction` (L129), `TimesFm2_5MLP` (L142), `TimesFm2_5ResidualBlock` (L150), `TimesFm2_5RMSNorm` (L168), `TimesFm2_5RotaryEmbedding` (L172), `TimesFm2_5Attention` (L176), `TimesFm2_5DecoderLayer` (L232), `TimesFm2_5PreTrainedModel` (L268), `TimesFm2_5Model` (L280), `TimesFm2_5ModelForPrediction` (L462). |
| [`tests/models/timesfm2_5/__init__.py`](../../../../OSS/transformers/tests/models/timesfm2_5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/timesfm2_5/test_modeling_timesfm2_5.py`#L34](../../../../OSS/transformers/tests/models/timesfm2_5/test_modeling_timesfm2_5.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TimesFm2_5ModelTester` (L34), `TimesFm2_5ModelTest` (L105), `TimesFm2_5ModelIntegrationTests` (L317). |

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
