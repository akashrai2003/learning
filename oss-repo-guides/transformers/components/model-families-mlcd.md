# Mlcd model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mlcd.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/mlcd.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MLCD` (L18), `Overview` (L24), `Usage` (L47), `Load model and processor` (L56), `Process single image` (L60), `Generate outputs` (L65). |
| [`src/transformers/models/mlcd/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mlcd/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mlcd/configuration_mlcd.py`#L28](../../../../OSS/transformers/src/transformers/models/mlcd/configuration_mlcd.py#L28) | num_key_value_groups (`int`, *optional*, defaults to 1):
    Number of key-value groups used in Attention.

Example:

```python
>>> from transformers import MLCDVisionConfig, MLCDVisionModel

>>> # Initializing a MLCDVis; key declarations: MLCDVisionConfig **Declarations:** `MLCDVisionConfig` (L28). |
| [`src/transformers/models/mlcd/convert_mlcd_weights_to_hf.py`#L119](../../../../OSS/transformers/src/transformers/models/mlcd/convert_mlcd_weights_to_hf.py#L119) | Convert MLCD checkpoints from the original repository.

URL: https://github.com/deepglint/unicom/tree/main; key declarations: get_mlcd_config, get_mlcd_image_processor, flatten_nested_dict, split_resblocks_layers, chunk_qkv_for_attn, convert_old_keys_to_new_keys, convert_mlcd_checkpoint **Declarations:** `get_mlcd_config` (L119), `get_mlcd_image_processor` (L137), `flatten_nested_dict` (L162), `split_resblocks_layers` (L176), `chunk_qkv_for_attn` (L194), `convert_old_keys_to_new_keys` (L212), `convert_mlcd_checkpoint` (L236). |
| [`src/transformers/models/mlcd/modeling_mlcd.py`#L37](../../../../OSS/transformers/src/transformers/models/mlcd/modeling_mlcd.py#L37) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: MLCDMLP, MLCDRotaryEmbedding, MLCDVisionEmbeddings, eager_attention_forward, rotate_half, repeat_kv, apply_rotary_pos_emb_vision, MLCDAttention **Declarations:** `MLCDMLP` (L37), `MLCDRotaryEmbedding` (L52), `MLCDVisionEmbeddings` (L110), `eager_attention_forward` (L186), `rotate_half` (L211), `repeat_kv` (L218), `apply_rotary_pos_emb_vision` (L230), `MLCDAttention` (L244), `MLCDEncoderLayer` (L316), `MLCDEncoder` (L362), `MLCDPreTrainedModel` (L415), `MLCDVisionModel` (L464). |
| [`src/transformers/models/mlcd/modular_mlcd.py`#L43](../../../../OSS/transformers/src/transformers/models/mlcd/modular_mlcd.py#L43) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MLCDVisionConfig` (L43), `MLCDMLP` (L83), `MLCDRotaryEmbedding` (L87), `MLCDVisionEmbeddings` (L91), `MLCDAttention` (L109), `MLCDEncoderLayer` (L169), `MLCDEncoder` (L211), `MLCDPreTrainedModel` (L261), `MLCDVisionModel` (L305). |
| [`tests/models/mlcd/__init__.py`](../../../../OSS/transformers/tests/models/mlcd/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mlcd/test_modeling_mlcd.py`#L40](../../../../OSS/transformers/tests/models/mlcd/test_modeling_mlcd.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MLCDVisionModelTester` (L40), `MLCDVisionModelTest` (L112), `MLCDVisionModelIntegrationTest` (L144). |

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
