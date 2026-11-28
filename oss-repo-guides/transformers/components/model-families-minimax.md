# Minimax model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/minimax.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/minimax.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MiniMax` (L18), `Overview` (L22), `Architectural details` (L30), `License` (L52), `Usage tips` (L56), `Speeding up MiniMax by using Flash Attention` (L82). |
| [`src/transformers/models/minimax/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/minimax/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/minimax/configuration_minimax.py`#L30](../../../../OSS/transformers/src/transformers/models/minimax/configuration_minimax.py#L30) | block_size (`int`, *optional*, defaults to 256):
    The length of each attention block, determining how queries, keys, and values
    are grouped and processed for intra- and inter-block attention.
full_attn_alpha_facto; key declarations: MiniMaxConfig **Declarations:** `MiniMaxConfig` (L30). |
| [`src/transformers/models/minimax/modeling_minimax.py`#L53](../../../../OSS/transformers/src/transformers/models/minimax/modeling_minimax.py#L53) | Tunes out the hidden states for padding tokens, see https://github.com/state-spaces/mamba/issues/66; key declarations: MiniMaxRMSNorm, MiniMaxCache, apply_mask_to_padding_states, MiniMaxLightningAttention, MiniMaxRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv **Declarations:** `MiniMaxRMSNorm` (L53), `MiniMaxCache` (L73), `apply_mask_to_padding_states` (L114), `MiniMaxLightningAttention` (L126), `MiniMaxRotaryEmbedding` (L276), `rotate_half` (L322), `apply_rotary_pos_emb` (L330), `repeat_kv` (L355), `eager_attention_forward` (L367), `MiniMaxAttention` (L393), `MiniMaxTopKRouter` (L453), `MiniMaxExperts` (L472) … 9 more top-level declarations. |
| [`src/transformers/models/minimax/modular_minimax.py`#L58](../../../../OSS/transformers/src/transformers/models/minimax/modular_minimax.py#L58) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MiniMaxConfig` (L58), `MiniMaxRMSNorm` (L155), `MiniMaxCache` (L159), `MiniMaxLightningAttention` (L200), `MiniMaxRotaryEmbedding` (L350), `MiniMaxAttention` (L354), `MiniMaxTopKRouter` (L358), `MiniMaxSparseMoeBlock` (L362), `MiniMaxDecoderLayer` (L366), `MiniMaxPreTrainedModel` (L416), `MiniMaxModel` (L435), `MiniMaxForCausalLM` (L505) … 3 more top-level declarations. |
| [`tests/models/minimax/__init__.py`](../../../../OSS/transformers/tests/models/minimax/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/minimax/test_modeling_minimax.py`#L40](../../../../OSS/transformers/tests/models/minimax/test_modeling_minimax.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniMaxModelTester` (L40), `MiniMaxModelTest` (L51), `MiniMaxIntegrationTest` (L224). |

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
