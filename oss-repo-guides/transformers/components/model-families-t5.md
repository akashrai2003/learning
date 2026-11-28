# T5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/t5.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/t5.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `T5` (L19), `pip install torchao` (L63), `Notes` (L81), `T5Config` (L86), `T5Tokenizer` (L90), `T5Model` (L96). |
| [`src/transformers/models/t5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/t5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/t5/configuration_t5.py`#L24](../../../../OSS/transformers/src/transformers/models/t5/configuration_t5.py#L24) | T5 model configuration; key declarations: T5Config **Declarations:** `T5Config` (L24). |
| [`src/transformers/models/t5/convert_t5_original_tf_checkpoint_to_pytorch.py`#L29](../../../../OSS/transformers/src/transformers/models/t5/convert_t5_original_tf_checkpoint_to_pytorch.py#L29) | Convert T5 checkpoint.; key declarations: load_tf_weights_in_t5, convert_tf_checkpoint_to_pytorch **Declarations:** `load_tf_weights_in_t5` (L29), `convert_tf_checkpoint_to_pytorch` (L134). |
| [`src/transformers/models/t5/convert_t5x_checkpoint_to_pytorch.py`#L44](../../../../OSS/transformers/src/transformers/models/t5/convert_t5x_checkpoint_to_pytorch.py#L44) | Convert T5X checkpoint to PyTorch

Steps:
- Install gsutil according to https://cloud.google.com/storage/docs/gsutil_install
- Get a T5X checkpoint at https://github.com/google-research/t5x/blob/main/docs/models.md#t5-11; key declarations: t5x_attention_lookup, t5x_mlp_lookup, t5x_layer_norm_lookup, convert_t5x_to_pytorch, make_state_dict, load_t5x_weights_in_t5, convert_t5x_checkpoint_to_pytorch **Declarations:** `t5x_attention_lookup` (L44), `t5x_mlp_lookup` (L53), `t5x_layer_norm_lookup` (L66), `convert_t5x_to_pytorch` (L71), `make_state_dict` (L156), `load_t5x_weights_in_t5` (L176), `convert_t5x_checkpoint_to_pytorch` (L189). |
| [`src/transformers/models/t5/download_from_gcp.sh`#L1](../../../../OSS/transformers/src/transformers/models/t5/download_from_gcp.sh#L1) | Build, metadata, workflow, or support artifact; identify its consumer, trigger conditions, and how it affects package/runtime behavior. |
| [`src/transformers/models/t5/modeling_t5.py`#L51](../../../../OSS/transformers/src/transformers/models/t5/modeling_t5.py#L51) | PyTorch T5 model.; key declarations: T5LayerNorm, T5DenseActDense, T5DenseGatedActDense, T5LayerFF, eager_attention_forward, T5Attention, T5LayerSelfAttention, T5LayerCrossAttention **Declarations:** `T5LayerNorm` (L51), `T5DenseActDense` (L76), `T5DenseGatedActDense` (L98), `T5LayerFF` (L127), `eager_attention_forward` (L145), `T5Attention` (L177), `T5LayerSelfAttention` (L374), `T5LayerCrossAttention` (L407), `T5Block` (L439), `T5ClassificationHead` (L517), `T5PreTrainedModel` (L536), `T5Stack` (L644) … 6 more top-level declarations. |
| [`src/transformers/models/t5/tokenization_t5.py`#L30](../../../../OSS/transformers/src/transformers/models/t5/tokenization_t5.py#L30) | Tokenization class for model T5.; key declarations: T5Tokenizer **Declarations:** `T5Tokenizer` (L30). |
| [`tests/models/t5/__init__.py`](../../../../OSS/transformers/tests/models/t5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/t5/test_modeling_t5.py`#L59](../../../../OSS/transformers/tests/models/t5/test_modeling_t5.py#L59) | Test/support module; exercises TestAsymmetricT5 **Declarations:** `T5ModelTester` (L59), `T5ModelTest` (L480), `T5EncoderOnlyModelTester` (L695), `T5EncoderOnlyModelTest` (L820), `use_task_specific_params` (L880), `T5ModelFp16Tests` (L898), `T5ModelIntegrationTests` (L962), `TestAsymmetricT5` (L1603). |
| [`tests/models/t5/test_tokenization_t5.py`#L27](../../../../OSS/transformers/tests/models/t5/test_tokenization_t5.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `T5TokenizationTest` (L27). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
