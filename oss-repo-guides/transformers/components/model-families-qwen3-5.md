# Qwen3 5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen3_5.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/qwen3_5.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen3.5` (L25), `Quickstart` (L36), `Usage tips and notes` (L74), `Qwen3_5Config` (L91), `Qwen3_5TextConfig` (L95), `Qwen3_5VisionConfig` (L99). |
| [`src/transformers/models/qwen3_5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen3_5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen3_5/configuration_qwen3_5.py`#L29](../../../../OSS/transformers/src/transformers/models/qwen3_5/configuration_qwen3_5.py#L29) | linear_conv_kernel_dim (`int`, *optional*, defaults to 4):
    Kernel size of the convolution used in linear attention layers.
linear_key_head_dim (`int`, *optional*, defaults to 128):
    Dimension of each key head in l; key declarations: Qwen3_5TextConfig, Qwen3_5VisionConfig, Qwen3_5Config **Declarations:** `Qwen3_5TextConfig` (L29), `Qwen3_5VisionConfig` (L123), `Qwen3_5Config` (L153). |
| [`src/transformers/models/qwen3_5/modeling_qwen3_5.py`#L71](../../../../OSS/transformers/src/transformers/models/qwen3_5/modeling_qwen3_5.py#L71) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: Qwen3_5VisionRotaryEmbedding, Qwen3_5TextRotaryEmbedding, Qwen3_5RMSNormGated, apply_mask_to_padding_states, causal_conv1d_update, causal_conv1d_fn, causal_conv1d_forward, l2norm **Declarations:** `Qwen3_5VisionRotaryEmbedding` (L71), `Qwen3_5TextRotaryEmbedding` (L131), `Qwen3_5RMSNormGated` (L199), `apply_mask_to_padding_states` (L218), `causal_conv1d_update` (L231), `causal_conv1d_fn` (L251), `causal_conv1d_forward` (L274), `l2norm` (L328), `torch_chunk_gated_delta_rule` (L335), `torch_recurrent_gated_delta_rule` (L477), `Qwen3_5GatedDeltaNet` (L554), `rotate_half` (L740) … 12 more top-level declarations. |
| [`src/transformers/models/qwen3_5/modular_qwen3_5.py`#L76](../../../../OSS/transformers/src/transformers/models/qwen3_5/modular_qwen3_5.py#L76) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Qwen3_5TextConfig` (L76), `Qwen3_5VisionConfig` (L148), `Qwen3_5Config` (L161), `Qwen3_5VisionRotaryEmbedding` (L184), `Qwen3_5TextRotaryEmbedding` (L188), `Qwen3_5GatedDeltaNet` (L217), `Qwen3_5Attention` (L374), `Qwen3_5MLP` (L378), `Qwen3_5RMSNorm` (L385), `Qwen3_5DecoderLayer` (L389), `Qwen3_5PreTrainedModel` (L446), `Qwen3_5VisionModel` (L468) … 7 more top-level declarations. |
| [`src/transformers/models/qwen3_5/tokenization_qwen3_5.py`#L28](../../../../OSS/transformers/src/transformers/models/qwen3_5/tokenization_qwen3_5.py#L28) | Tokenization classes for Qwen3.5.; key declarations: Qwen3_5Tokenizer **Declarations:** `Qwen3_5Tokenizer` (L28). |
| [`tests/models/qwen3_5/__init__.py`](../../../../OSS/transformers/tests/models/qwen3_5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen3_5/test_modeling_qwen3_5.py`#L64](../../../../OSS/transformers/tests/models/qwen3_5/test_modeling_qwen3_5.py#L64) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3_5TextModelTester` (L64), `Qwen3_5TextModelTest` (L89), `Qwen3_5VisionText2TextModelTester` (L249), `Qwen3_5ModelTest` (L384), `Qwen3_5IntegrationTest` (L728). |
| [`tests/models/qwen3_5/test_tokenization_qwen3_5.py`#L26](../../../../OSS/transformers/tests/models/qwen3_5/test_tokenization_qwen3_5.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3_5TokenizationTest` (L26). |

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
