# Persimmon model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/persimmon.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/persimmon.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Persimmon` (L18), `Overview` (L21), `Usage tips` (L34), `PersimmonConfig` (L82), `PersimmonModel` (L86), `PersimmonForCausalLM` (L91). |
| [`src/transformers/models/persimmon/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/persimmon/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/persimmon/configuration_persimmon.py`#L25](../../../../OSS/transformers/src/transformers/models/persimmon/configuration_persimmon.py#L25) | Persimmon model configuration; key declarations: PersimmonConfig **Declarations:** `PersimmonConfig` (L25). |
| [`src/transformers/models/persimmon/convert_persimmon_weights_to_hf.py`#L69](../../../../OSS/transformers/src/transformers/models/persimmon/convert_persimmon_weights_to_hf.py#L69) | Python implementation/support module; key declarations: rename_state_dict, convert_persimmon_checkpoint, main **Declarations:** `rename_state_dict` (L69), `convert_persimmon_checkpoint` (L81), `main` (L96). |
| [`src/transformers/models/persimmon/modeling_persimmon.py`#L57](../../../../OSS/transformers/src/transformers/models/persimmon/modeling_persimmon.py#L57) | Generated/copy-linked implementation from `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Persimmon`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Persimmon`. **Declarations:** `PersimmonRotaryEmbedding` (L57), `rotate_half` (L106), `apply_rotary_pos_emb` (L114), `PersimmonMLP` (L140), `eager_attention_forward` (L154), `PersimmonAttention` (L176), `PersimmonDecoderLayer` (L301), `PersimmonPreTrainedModel` (L350), `PersimmonModel` (L366), `PersimmonForCausalLM` (L447), `PersimmonForSequenceClassification` (L519), `PersimmonForTokenClassification` (L522). |
| [`tests/models/persimmon/__init__.py`](../../../../OSS/transformers/tests/models/persimmon/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/persimmon/test_modeling_persimmon.py`#L46](../../../../OSS/transformers/tests/models/persimmon/test_modeling_persimmon.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PersimmonModelTester` (L46), `PersimmonModelTest` (L52), `PersimmonIntegrationTest` (L81). |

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
