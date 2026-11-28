# Umt5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/umt5.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/umt5.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `UMT5` (L18), `Overview` (L21), `Usage tips` (L39), `Differences with mT5?` (L46), `Sample usage` (L51), `UMT5Config` (L74). |
| [`src/transformers/models/umt5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/umt5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/umt5/configuration_umt5.py`#L24](../../../../OSS/transformers/src/transformers/models/umt5/configuration_umt5.py#L24) | UMT5 model configuration; key declarations: UMT5Config **Declarations:** `UMT5Config` (L24). |
| [`src/transformers/models/umt5/convert_umt5_checkpoint_to_pytorch.py`#L45](../../../../OSS/transformers/src/transformers/models/umt5/convert_umt5_checkpoint_to_pytorch.py#L45) | Convert T5X checkpoint to PyTorch

Steps:
- Install gsutil according to https://cloud.google.com/storage/docs/gsutil_install
- Get a T5X checkpoint at https://github.com/google-research/t5x/blob/main/docs/models.md#t5-11; key declarations: t5x_relpos_bias_lookup, t5x_attention_lookup, t5x_mlp_lookup, t5x_layer_norm_lookup, convert_t5x_to_pytorch, make_state_dict, load_t5x_weights_in_t5, convert_t5x_checkpoint_to_pytorch **Declarations:** `t5x_relpos_bias_lookup` (L45), `t5x_attention_lookup` (L50), `t5x_mlp_lookup` (L63), `t5x_layer_norm_lookup` (L76), `convert_t5x_to_pytorch` (L81), `make_state_dict` (L181), `load_t5x_weights_in_t5` (L201), `convert_t5x_checkpoint_to_pytorch` (L211). |
| [`src/transformers/models/umt5/modeling_umt5.py`#L59](../../../../OSS/transformers/src/transformers/models/umt5/modeling_umt5.py#L59) | Generated/copy-linked implementation from `transformers.models.t5.modeling_t5.T5LayerNorm with T5->UMT5`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.t5.modeling_t5.T5LayerNorm with T5->UMT5`. **Declarations:** `UMT5LayerNorm` (L59), `UMT5DenseActDense` (L85), `UMT5DenseGatedActDense` (L108), `UMT5LayerFF` (L138), `eager_attention_forward` (L157), `UMT5Attention` (L189), `UMT5LayerSelfAttention` (L374), `UMT5LayerCrossAttention` (L406), `UMT5Block` (L437), `UMT5ClassificationHead` (L500), `UMT5PreTrainedModel` (L519), `UMT5Stack` (L638) … 6 more top-level declarations. |
| [`tests/models/umt5/__init__.py`](../../../../OSS/transformers/tests/models/umt5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/umt5/test_modeling_umt5.py`#L50](../../../../OSS/transformers/tests/models/umt5/test_modeling_umt5.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `test.models.t5.test_modeling_t5.T5ModelTester with T5->UMT5`. **Declarations:** `UMT5ModelTester` (L50), `UMT5ModelTest` (L218), `UMT5EncoderOnlyModelTester` (L383), `UMT5EncoderOnlyModelTest` (L509), `Umt5IntegrationTest` (L572). |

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
