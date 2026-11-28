# Moonshine model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/moonshine.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/moonshine.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Moonshine` (L25), `MoonshineConfig` (L81), `MoonshineModel` (L85), `MoonshineForConditionalGeneration` (L90). |
| [`src/transformers/models/moonshine/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/moonshine/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/moonshine/configuration_moonshine.py`#L30](../../../../OSS/transformers/src/transformers/models/moonshine/configuration_moonshine.py#L30) | encoder_num_key_value_heads (`int`, *optional*):
    This is the number of key_value heads that should be used to implement Grouped Query Attention. If
    `encoder_num_key_value_heads=encoder_num_attention_heads`, the m; key declarations: MoonshineConfig **Declarations:** `MoonshineConfig` (L30). |
| [`src/transformers/models/moonshine/convert_usefulsensors_to_hf.py`#L27](../../../../OSS/transformers/src/transformers/models/moonshine/convert_usefulsensors_to_hf.py#L27) | Generated/copy-linked implementation from `https://github.com/usefulsensors/moonshine/blob/a1d77cc573b0471ac4602b86f67b3f48d67df1a9/moonshine/model.py`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `https://github.com/usefulsensors/moonshine/blob/a1d77cc573b0471ac4602b86f67b3f48d67df1a9/moonshine/model.py`. **Declarations:** `_get_weights` (L27), `_read_h5_weights` (L35), `_convert_layer_names` (L58), `_convert_weights` (L97), `convert_usefulsensors_moonshine_to_hf` (L117). |
| [`src/transformers/models/moonshine/modeling_moonshine.py`#L56](../../../../OSS/transformers/src/transformers/models/moonshine/modeling_moonshine.py#L56) | attention_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):
    Mask to avoid performing attention on padding token indices after sequence compression. Returned because the
    sequence length m; key declarations: MoonshineEncoderModelOutput, MoonshineEncoderMLP, MoonshineDecoderMLP, MoonshineRotaryEmbedding, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb **Declarations:** `MoonshineEncoderModelOutput` (L56), `MoonshineEncoderMLP` (L69), `MoonshineDecoderMLP` (L84), `MoonshineRotaryEmbedding` (L100), `repeat_kv` (L148), `eager_attention_forward` (L160), `rotate_half` (L185), `apply_rotary_pos_emb` (L192), `MoonshineAttention` (L232), `MoonshineEncoderLayer` (L355), `MoonshineDecoderLayer` (L405), `MoonshinePreTrainedModel` (L479) … 5 more top-level declarations. |
| [`src/transformers/models/moonshine/modular_moonshine.py`#L53](../../../../OSS/transformers/src/transformers/models/moonshine/modular_moonshine.py#L53) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MoonshineConfig` (L53), `MoonshineEncoderModelOutput` (L144), `MoonshineEncoderMLP` (L157), `MoonshineDecoderMLP` (L172), `MoonshineRotaryEmbedding` (L188), `MoonshineAttention` (L192), `MoonshineEncoderLayer` (L297), `MoonshineDecoderLayer` (L314), `MoonshinePreTrainedModel` (L388), `MoonshineEncoder` (L412), `MoonshineDecoder` (L515), `MoonshineModel` (L605) … 1 more top-level declarations. |
| [`tests/models/moonshine/__init__.py`](../../../../OSS/transformers/tests/models/moonshine/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/moonshine/test_modeling_moonshine.py`#L48](../../../../OSS/transformers/tests/models/moonshine/test_modeling_moonshine.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MoonshineModelTester` (L48), `MoonshineModelTest` (L126), `MoonshineModelIntegrationTests` (L475). |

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
