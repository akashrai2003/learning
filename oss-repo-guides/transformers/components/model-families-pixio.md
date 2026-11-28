# Pixio model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pixio.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/pixio.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Pixio` (L22), `Notes` (L52), `PixioConfig` (L110), `PixioModel` (L114), `PixioBackbone` (L119). |
| [`src/transformers/models/pixio/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pixio/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pixio/configuration_pixio.py`#L29](../../../../OSS/transformers/src/transformers/models/pixio/configuration_pixio.py#L29) | apply_layernorm (`bool`, *optional*, defaults to `True`):
    Whether to apply layer normalization to the feature maps in case the model is used as backbone.
reshape_hidden_states (`bool`, *optional*, defaults to `True`); key declarations: PixioConfig **Declarations:** `PixioConfig` (L29). |
| [`src/transformers/models/pixio/convert_pixio_to_pytorch.py`#L36](../../../../OSS/transformers/src/transformers/models/pixio/convert_pixio_to_pytorch.py#L36) | Convert Pixio checkpoints from the original repository.

URL: https://github.com/facebookresearch/pixio/tree/main; key declarations: get_pixio_config, create_rename_keys, rename_key, read_in_q_k_v, prepare_img, convert_pixio_checkpoint **Declarations:** `get_pixio_config` (L36), `create_rename_keys` (L75), `rename_key` (L108), `read_in_q_k_v` (L114), `prepare_img` (L133), `convert_pixio_checkpoint` (L141). |
| [`src/transformers/models/pixio/modeling_pixio.py`#L40](../../../../OSS/transformers/src/transformers/models/pixio/modeling_pixio.py#L40) | This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial
`hidden_states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a
Transformer.; key declarations: PixioPatchEmbeddings, PixioEmbeddings, eager_attention_forward, PixioAttention, PixioMLP, PixioDropPath, PixioLayer, PixioPreTrainedModel **Declarations:** `PixioPatchEmbeddings` (L40), `PixioEmbeddings` (L70), `eager_attention_forward` (L141), `PixioAttention` (L169), `PixioMLP` (L218), `PixioDropPath` (L235), `PixioLayer` (L259), `PixioPreTrainedModel` (L291), `PixioModel` (L321), `PixioBackbone` (L368). |
| [`src/transformers/models/pixio/modular_pixio.py`#L35](../../../../OSS/transformers/src/transformers/models/pixio/modular_pixio.py#L35) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PixioConfig` (L35), `PixioPatchEmbeddings` (L75), `PixioEmbeddings` (L79), `PixioAttention` (L150), `PixioMLP` (L154), `PixioDropPath` (L158), `PixioLayer` (L162), `PixioPreTrainedModel` (L188), `PixioModel` (L193), `PixioBackbone` (L240). |
| [`tests/models/pixio/__init__.py`](../../../../OSS/transformers/tests/models/pixio/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pixio/test_modeling_pixio.py`#L49](../../../../OSS/transformers/tests/models/pixio/test_modeling_pixio.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PixioModelTester` (L49), `PixioModelTest` (L182), `prepare_img` (L237), `PixioModelIntegrationTest` (L244), `PixioBackboneTest` (L278). |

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
