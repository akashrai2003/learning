# Gpt2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gpt2.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/gpt2.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GPT-2` (L25), `Notes` (L103), `GPT2Config` (L109), `GPT2Tokenizer` (L113), `GPT2 specific outputs` (L118), `GPT2Model` (L122). |
| [`src/transformers/models/gpt2/CONVERSION.md`#L1](../../../../OSS/transformers/src/transformers/models/gpt2/CONVERSION.md#L1) | Here is how to convert a GPT2 model generated outside of `transformers` |
| [`src/transformers/models/gpt2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gpt2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gpt2/configuration_gpt2.py`#L25](../../../../OSS/transformers/src/transformers/models/gpt2/configuration_gpt2.py#L25) | OpenAI GPT-2 configuration; key declarations: GPT2Config **Declarations:** `GPT2Config` (L25). |
| [`src/transformers/models/gpt2/convert_gpt2_original_tf_checkpoint_to_pytorch.py`#L29](../../../../OSS/transformers/src/transformers/models/gpt2/convert_gpt2_original_tf_checkpoint_to_pytorch.py#L29) | Convert OpenAI GPT checkpoint.; key declarations: load_tf_weights_in_gpt2, convert_gpt2_checkpoint_to_pytorch **Declarations:** `load_tf_weights_in_gpt2` (L29), `convert_gpt2_checkpoint_to_pytorch` (L85). |
| [`src/transformers/models/gpt2/modeling_gpt2.py`#L55](../../../../OSS/transformers/src/transformers/models/gpt2/modeling_gpt2.py#L55) | PyTorch OpenAI GPT-2 model.; key declarations: eager_attention_forward, GPT2Attention, GPT2MLP, GPT2Block, GPT2SequenceSummary, GPT2PreTrainedModel, GPT2DoubleHeadsModelOutput, GPT2Model **Declarations:** `eager_attention_forward` (L55), `GPT2Attention` (L76), `GPT2MLP` (L231), `GPT2Block` (L248), `GPT2SequenceSummary` (L316), `GPT2PreTrainedModel` (L414), `GPT2DoubleHeadsModelOutput` (L458), `GPT2Model` (L485), `GPT2LMHeadModel` (L636), `GPT2DoubleHeadsModel` (L728), `GPT2ForSequenceClassification` (L860), `GPT2ForTokenClassification` (L967) … 1 more top-level declarations. |
| [`src/transformers/models/gpt2/tokenization_gpt2.py`#L31](../../../../OSS/transformers/src/transformers/models/gpt2/tokenization_gpt2.py#L31) | Tokenization classes for OpenAI GPT.; key declarations: GPT2Tokenizer **Declarations:** `GPT2Tokenizer` (L31). |
| [`tests/models/gpt2/__init__.py`](../../../../OSS/transformers/tests/models/gpt2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gpt2/test_modeling_gpt2.py`#L49](../../../../OSS/transformers/tests/models/gpt2/test_modeling_gpt2.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GPT2ModelTester` (L49), `GPT2ModelTest` (L141), `GPT2ModelLanguageGenerationTest` (L369). |
| [`tests/models/gpt2/test_tokenization_gpt2.py`#L25](../../../../OSS/transformers/tests/models/gpt2/test_tokenization_gpt2.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GPT2TokenizationTest` (L25), `OPTTokenizationTest` (L89). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
