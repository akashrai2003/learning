# Blt model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/blt.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/blt.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Byte Latent Transformer (BLT)` (L25), `Overview` (L27), `Usage Tips` (L38), `BltConfig` (L84), `BltForCausalLM` (L91). |
| [`src/transformers/models/blt/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/blt/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/blt/configuration_blt.py`#L28](../../../../OSS/transformers/src/transformers/models/blt/configuration_blt.py#L28) | Blt model configuration; key declarations: BltLocalEncoderConfig, BltLocalDecoderConfig, BltGlobalTransformerConfig, BltPatcherConfig, BltConfig **Declarations:** `BltLocalEncoderConfig` (L28), `BltLocalDecoderConfig` (L67), `BltGlobalTransformerConfig` (L110), `BltPatcherConfig` (L138), `BltConfig` (L167). |
| [`src/transformers/models/blt/convert_blt_weights_to_hf.py`#L22](../../../../OSS/transformers/src/transformers/models/blt/convert_blt_weights_to_hf.py#L22) | Convert ModuleList hash embeddings to nn.embedding format; key declarations: merge_configurations, apply_weight_mapping, convert_hash_embeddings_to_fused, merge_weights, create_tokenizer_config, create_tokenizer_json, push_to_hub, convert_hf_blt_to_unified **Declarations:** `merge_configurations` (L22), `apply_weight_mapping` (L179), `convert_hash_embeddings_to_fused` (L212), `merge_weights` (L245), `create_tokenizer_config` (L282), `create_tokenizer_json` (L301), `push_to_hub` (L342), `convert_hf_blt_to_unified` (L364), `main` (L415). |
| [`src/transformers/models/blt/modeling_blt.py`#L52](../../../../OSS/transformers/src/transformers/models/blt/modeling_blt.py#L52) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: BltMLP, BltRMSNorm, BltRotaryEmbedding, BltTransformerLayer, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb **Declarations:** `BltMLP` (L52), `BltRMSNorm` (L69), `BltRotaryEmbedding` (L89), `BltTransformerLayer` (L136), `repeat_kv` (L205), `eager_attention_forward` (L217), `rotate_half` (L242), `apply_rotary_pos_emb` (L250), `BltSelfAttention` (L275), `BltCrossAttention` (L341), `BltPreTrainedModel` (L405), `BltLocalEncoder` (L562) … 10 more top-level declarations. |
| [`src/transformers/models/blt/modular_blt.py`#L58](../../../../OSS/transformers/src/transformers/models/blt/modular_blt.py#L58) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `rolling_polynomial_hash` (L58), `byte_group_hash_function` (L87), `compute_hash_embeddings` (L105), `_prepare_patch_cross_attention_mask` (L143), `process_patch_lengths` (L221), `BltMLP` (L268), `BltRMSNorm` (L272), `BltRotaryEmbedding` (L276), `BltTransformerLayer` (L287), `BltSelfAttention` (L297), `BltCrossAttention` (L302), `BltPreTrainedModel` (L350) … 6 more top-level declarations. |
| [`tests/models/blt/__init__.py`](../../../../OSS/transformers/tests/models/blt/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/blt/test_modeling_blt.py`#L49](../../../../OSS/transformers/tests/models/blt/test_modeling_blt.py#L49) | Test/support module; exercises test_process_patch_lengths_vectorized **Declarations:** `test_process_patch_lengths_vectorized` (L49), `BltModelTester` (L60), `BltModelTest` (L148), `BltIntegrationTest` (L312). |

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
