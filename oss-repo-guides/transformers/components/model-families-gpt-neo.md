# Gpt Neo model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gpt_neo.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/gpt_neo.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GPT-Neo` (L24), `Notes` (L92), `GPTNeoConfig` (L96), `GPTNeoModel` (L100), `GPTNeoForCausalLM` (L105), `GPTNeoForQuestionAnswering` (L110). |
| [`src/transformers/models/gpt_neo/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gpt_neo/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gpt_neo/configuration_gpt_neo.py`#L24](../../../../OSS/transformers/src/transformers/models/gpt_neo/configuration_gpt_neo.py#L24) | GPT Neo model configuration; key declarations: GPTNeoConfig, custom_unfold, custom_get_block_length_and_num_blocks **Declarations:** `GPTNeoConfig` (L24), `custom_unfold` (L99), `custom_get_block_length_and_num_blocks` (L121). |
| [`src/transformers/models/gpt_neo/convert_gpt_neo_mesh_tf_to_pytorch.py`#L31](../../../../OSS/transformers/src/transformers/models/gpt_neo/convert_gpt_neo_mesh_tf_to_pytorch.py#L31) | Convert GPT Neo checkpoint.; key declarations: load_tf_weights_in_gpt_neo, convert_tf_checkpoint_to_pytorch **Declarations:** `load_tf_weights_in_gpt_neo` (L31), `convert_tf_checkpoint_to_pytorch` (L111). |
| [`src/transformers/models/gpt_neo/modeling_gpt_neo.py`#L53](../../../../OSS/transformers/src/transformers/models/gpt_neo/modeling_gpt_neo.py#L53) | PyTorch GPT Neo model.; key declarations: GPTNeoSelfAttention, GPTNeoFlashAttention2, GPTNeoAttention, GPTNeoMLP, GPTNeoBlock, GPTNeoPreTrainedModel, GPTNeoModel, GPTNeoForCausalLM **Declarations:** `GPTNeoSelfAttention` (L53), `GPTNeoFlashAttention2` (L163), `GPTNeoAttention` (L262), `GPTNeoMLP` (L298), `GPTNeoBlock` (L315), `GPTNeoPreTrainedModel` (L357), `GPTNeoModel` (L378), `GPTNeoForCausalLM` (L519), `GPTNeoForSequenceClassification` (L617), `GPTNeoForTokenClassification` (L734), `GPTNeoForQuestionAnswering` (L819). |
| [`tests/models/gpt_neo/__init__.py`](../../../../OSS/transformers/tests/models/gpt_neo/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gpt_neo/test_modeling_gpt_neo.py`#L42](../../../../OSS/transformers/tests/models/gpt_neo/test_modeling_gpt_neo.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GPTNeoModelTester` (L42), `GPTNeoModelTest` (L339), `GPTNeoModelLanguageGenerationTest` (L460). |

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
