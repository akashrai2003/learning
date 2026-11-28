# Sew D model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sew-d.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sew-d.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SEW-D` (L18), `Overview` (L21), `Usage tips` (L39), `Resources` (L45), `SEWDConfig` (L50), `SEWDModel` (L54). |
| [`src/transformers/models/sew_d/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sew_d/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sew_d/configuration_sew_d.py`#L27](../../../../OSS/transformers/src/transformers/models/sew_d/configuration_sew_d.py#L27) | SEW-D model configuration; key declarations: SEWDConfig **Declarations:** `SEWDConfig` (L27). |
| [`src/transformers/models/sew_d/convert_sew_d_original_pytorch_checkpoint_to_pytorch.py`#L62](../../../../OSS/transformers/src/transformers/models/sew_d/convert_sew_d_original_pytorch_checkpoint_to_pytorch.py#L62) | Convert SEW checkpoint.; key declarations: set_recursively, recursively_load_weights, load_conv_layer, convert_config, convert_sew_checkpoint **Declarations:** `set_recursively` (L62), `recursively_load_weights` (L90), `load_conv_layer` (L136), `convert_config` (L176), `convert_sew_checkpoint` (L234). |
| [`src/transformers/models/sew_d/modeling_sew_d.py`#L44](../../../../OSS/transformers/src/transformers/models/sew_d/modeling_sew_d.py#L44) | Generated/copy-linked implementation from `transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices`. **Declarations:** `_compute_mask_indices` (L44), `make_log_bucket_position` (L163), `build_relative_position` (L178), `c2p_dynamic_expand` (L208), `p2c_dynamic_expand` (L212), `pos_dynamic_expand` (L216), `get_mask` (L220), `SEWDNoLayerNormConvLayer` (L240), `SEWDLayerNormConvLayer` (L262), `SEWDGroupNormConvLayer` (L290), `SEWDPositionalConvEmbedding` (L315), `SEWDSamePadLayer` (L359) … 12 more top-level declarations. |
| [`tests/models/sew_d/__init__.py`](../../../../OSS/transformers/tests/models/sew_d/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sew_d/test_modeling_sew_d.py`#L48](../../../../OSS/transformers/tests/models/sew_d/test_modeling_sew_d.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SEWDModelTester` (L48), `SEWDModelTest` (L296), `SEWDUtilsTest` (L443), `SEWDModelIntegrationTest` (L472). |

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
