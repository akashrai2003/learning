# Lara Mini model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lara_mini.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/lara_mini.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Lara Mini` (L19), `Overview` (L21), `Usage tips` (L37), `Example` (L46), `Fine-tuning with LoRA` (L62), `LaraMiniConfig` (L88). |
| [`src/transformers/models/lara_mini/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lara_mini/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lara_mini/configuration_lara_mini.py`#L29](../../../../OSS/transformers/src/transformers/models/lara_mini/configuration_lara_mini.py#L29) | linear_conv_kernel_dim (`int`, *optional*, defaults to 4):
    Kernel size of the causal depthwise convolution in the gated delta net (`"linear_attention"`) layers.
linear_key_head_dim (`int`, *optional*, defaults to 128; key declarations: LaraMiniConfig **Declarations:** `LaraMiniConfig` (L29). |
| [`src/transformers/models/lara_mini/modeling_lara_mini.py`#L53](../../../../OSS/transformers/src/transformers/models/lara_mini/modeling_lara_mini.py#L53) | RMSNorm that applies its weight in float32 and only then casts back to the input dtype.; key declarations: LaraMiniRMSNorm, LaraMiniRMSNormGated, LaraMiniRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, LaraMiniAttention **Declarations:** `LaraMiniRMSNorm` (L53), `LaraMiniRMSNormGated` (L74), `LaraMiniRotaryEmbedding` (L96), `rotate_half` (L142), `apply_rotary_pos_emb` (L150), `repeat_kv` (L175), `eager_attention_forward` (L187), `LaraMiniAttention` (L213), `apply_mask_to_padding_states` (L287), `causal_conv1d_update` (L300), `causal_conv1d_fn` (L320), `causal_conv1d_forward` (L343) … 12 more top-level declarations. |
| [`src/transformers/models/lara_mini/modular_lara_mini.py`#L57](../../../../OSS/transformers/src/transformers/models/lara_mini/modular_lara_mini.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LaraMiniConfig` (L57), `LaraMiniRMSNorm` (L140), `LaraMiniRMSNormGated` (L144), `LaraMiniRotaryEmbedding` (L150), `LaraMiniAttention` (L154), `LaraMiniGatedDeltaNet` (L209), `LaraMiniExperts` (L215), `LaraMiniTopKRouter` (L219), `LaraMiniSparseMoeBlock` (L232), `LaraMiniDecoderLayer` (L236), `LaraMiniPreTrainedModel` (L244), `LaraMiniModel` (L265) … 1 more top-level declarations. |
| [`tests/models/lara_mini/__init__.py`](../../../../OSS/transformers/tests/models/lara_mini/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lara_mini/test_modeling_lara_mini.py`#L41](../../../../OSS/transformers/tests/models/lara_mini/test_modeling_lara_mini.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LaraMiniModelTester` (L41), `LaraMiniModelTest` (L59), `LaraMiniIntegrationTest` (L192). |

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
