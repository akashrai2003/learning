# Minimax M2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/minimax_m2.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/minimax_m2.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `MiniMax-M2` (L22), `Overview` (L24), `Usage examples` (L30), `MiniMaxM2Config` (L59), `MiniMaxM2Model` (L63), `MiniMaxM2ForCausalLM` (L68). |
| [`src/transformers/models/minimax_m2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/minimax_m2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/minimax_m2/configuration_minimax_m2.py`#L31](../../../../OSS/transformers/src/transformers/models/minimax_m2/configuration_minimax_m2.py#L31) | Example:

```python
>>> from transformers import MiniMaxM2Model, MiniMaxM2Config

>>> # Initializing a MiniMaxM2 style configuration
>>> configuration = MiniMaxM2Config()

>>> # Initializing a model from the MiniMaxM2 st; key declarations: MiniMaxM2Config **Declarations:** `MiniMaxM2Config` (L31). |
| [`src/transformers/models/minimax_m2/modeling_minimax_m2.py`#L46](../../../../OSS/transformers/src/transformers/models/minimax_m2/modeling_minimax_m2.py#L46) | Collection of expert weights stored as 3D tensors.; key declarations: MiniMaxM2TopKRouter, MiniMaxM2Experts, MiniMaxM2SparseMoeBlock, MiniMaxM2RMSNorm, MiniMaxM2RotaryEmbedding, repeat_kv, eager_attention_forward, apply_rotary_pos_emb **Declarations:** `MiniMaxM2TopKRouter` (L46), `MiniMaxM2Experts` (L68), `MiniMaxM2SparseMoeBlock` (L107), `MiniMaxM2RMSNorm` (L128), `MiniMaxM2RotaryEmbedding` (L148), `repeat_kv` (L196), `eager_attention_forward` (L208), `apply_rotary_pos_emb` (L233), `rotate_half` (L269), `MiniMaxM2Attention` (L276), `MiniMaxM2DecoderLayer` (L341), `MiniMaxM2PreTrainedModel` (L381) … 3 more top-level declarations. |
| [`src/transformers/models/minimax_m2/modular_minimax_m2.py`#L51](../../../../OSS/transformers/src/transformers/models/minimax_m2/modular_minimax_m2.py#L51) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MiniMaxM2Config` (L51), `MiniMaxM2TopKRouter` (L123), `MiniMaxM2Experts` (L137), `MiniMaxM2SparseMoeBlock` (L141), `MiniMaxM2RMSNorm` (L157), `MiniMaxM2RotaryEmbedding` (L161), `MiniMaxM2Attention` (L166), `MiniMaxM2PreTrainedModel` (L175), `MiniMaxM2Model` (L188), `MiniMaxM2ForCausalLM` (L248). |
| [`tests/models/minimax_m2/__init__.py`](../../../../OSS/transformers/tests/models/minimax_m2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/minimax_m2/test_modeling_minimax_m2.py`#L43](../../../../OSS/transformers/tests/models/minimax_m2/test_modeling_minimax_m2.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniMaxM2ModelTester` (L43), `MiniMaxM2ModelTest` (L49), `MiniMaxM2IntegrationTest` (L120). |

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
