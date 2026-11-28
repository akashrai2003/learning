# Dinov2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/dinov2.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/dinov2.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DINOv2` (L21), `pip install torchao` (L82), `Notes` (L111), `Dinov2Config` (L176), `Dinov2Model` (L180), `Dinov2ForImageClassification` (L185). |
| [`src/transformers/models/dinov2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/dinov2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/dinov2/configuration_dinov2.py`#L25](../../../../OSS/transformers/src/transformers/models/dinov2/configuration_dinov2.py#L25) | DINOv2 model configuration; key declarations: Dinov2Config **Declarations:** `Dinov2Config` (L25). |
| [`src/transformers/models/dinov2/convert_dinov2_to_hf.py`#L40](../../../../OSS/transformers/src/transformers/models/dinov2/convert_dinov2_to_hf.py#L40) | Convert DINOv2 checkpoints from the original repository.

URL: https://github.com/facebookresearch/dinov2/tree/main; key declarations: get_dinov2_config, create_rename_keys, rename_key, read_in_q_k_v, prepare_img, convert_dinov2_checkpoint **Declarations:** `get_dinov2_config` (L40), `create_rename_keys` (L73), `rename_key` (L116), `read_in_q_k_v` (L122), `prepare_img` (L141), `convert_dinov2_checkpoint` (L149). |
| [`src/transformers/models/dinov2/modeling_dinov2.py`#L40](../../../../OSS/transformers/src/transformers/models/dinov2/modeling_dinov2.py#L40) | This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial
`hidden_states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a
Transformer.; key declarations: Dinov2PatchEmbeddings, Dinov2Embeddings, eager_attention_forward, Dinov2Attention, Dinov2LayerScale, Dinov2MLP, Dinov2SwiGLUFFN, Dinov2DropPath **Declarations:** `Dinov2PatchEmbeddings` (L40), `Dinov2Embeddings` (L71), `eager_attention_forward` (L151), `Dinov2Attention` (L179), `Dinov2LayerScale` (L228), `Dinov2MLP` (L237), `Dinov2SwiGLUFFN` (L254), `Dinov2DropPath` (L270), `Dinov2Layer` (L294), `Dinov2PreTrainedModel` (L330), `Dinov2Encoder` (L365), `Dinov2Model` (L385) … 2 more top-level declarations. |
| [`src/transformers/models/dinov2/modular_dinov2.py`#L43](../../../../OSS/transformers/src/transformers/models/dinov2/modular_dinov2.py#L43) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Dinov2PatchEmbeddings` (L43), `Dinov2Embeddings` (L55), `Dinov2Attention` (L106), `Dinov2LayerScale` (L110), `Dinov2MLP` (L119), `Dinov2SwiGLUFFN` (L127), `Dinov2DropPath` (L139), `Dinov2Layer` (L143), `Dinov2PreTrainedModel` (L179), `Dinov2Encoder` (L192), `Dinov2Model` (L212), `Dinov2ForImageClassification` (L258) … 1 more top-level declarations. |
| [`tests/models/dinov2/__init__.py`](../../../../OSS/transformers/tests/models/dinov2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/dinov2/test_modeling_dinov2.py`#L50](../../../../OSS/transformers/tests/models/dinov2/test_modeling_dinov2.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Dinov2ModelTester` (L50), `Dinov2ModelTest` (L203), `prepare_img` (L290), `Dinov2ModelIntegrationTest` (L297), `Dinov2BackboneTest` (L330). |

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
