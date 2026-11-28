# Audioflamingo3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/audioflamingo3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/audioflamingo3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Audio Flamingo 3` (L18), `Overview` (L25), `Paper` (L39), `Usage` (L46), `Audio Instruct Mode` (L48), `NOTE: the revision must be used until the chat template marking the assistant turn (for training) is merged` (L253). |
| [`src/transformers/models/audioflamingo3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/audioflamingo3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/audioflamingo3/configuration_audioflamingo3.py`#L26](../../../../OSS/transformers/src/transformers/models/audioflamingo3/configuration_audioflamingo3.py#L26) | max_source_positions (`int`, *optional*, defaults to 1500):
    The maximum sequence length of log-mel filter-bank features that this model might ever be used with.

Example:

```python
>>> from transformers import Audio; key declarations: AudioFlamingo3EncoderConfig, AudioFlamingo3Config **Declarations:** `AudioFlamingo3EncoderConfig` (L26), `AudioFlamingo3Config` (L73). |
| [`src/transformers/models/audioflamingo3/convert_audioflamingo3_to_hf.py`#L45](../../../../OSS/transformers/src/transformers/models/audioflamingo3/convert_audioflamingo3_to_hf.py#L45) | Convert AudioFlamingo3 checkpoints into a Hugging Face repository layout.; key declarations: _load_json, write_processor, _resolve_component_dir, merge_and_shard_weights, main **Declarations:** `_load_json` (L45), `write_processor` (L52), `_resolve_component_dir` (L117), `merge_and_shard_weights` (L134), `main` (L252). |
| [`src/transformers/models/audioflamingo3/modeling_audioflamingo3.py`#L49](../../../../OSS/transformers/src/transformers/models/audioflamingo3/modeling_audioflamingo3.py#L49) | Multi-headed attention from 'Attention Is All You Need' paper; key declarations: eager_attention_forward, AudioFlamingo3Attention, AudioFlamingo3EncoderLayer, AudioFlamingo3PreTrainedModel, AudioFlamingo3ModelOutputWithPast, AudioFlamingo3CausalLMOutputWithPast, AudioFlamingo3Encoder, AudioFlamingo3MultiModalProjector **Declarations:** `eager_attention_forward` (L49), `AudioFlamingo3Attention` (L75), `AudioFlamingo3EncoderLayer` (L195), `AudioFlamingo3PreTrainedModel` (L252), `AudioFlamingo3ModelOutputWithPast` (L264), `AudioFlamingo3CausalLMOutputWithPast` (L279), `AudioFlamingo3Encoder` (L304), `AudioFlamingo3MultiModalProjector` (L420), `AudioFlamingo3Model` (L449), `AudioFlamingo3ForConditionalGeneration` (L572). |
| [`src/transformers/models/audioflamingo3/modular_audioflamingo3.py`#L48](../../../../OSS/transformers/src/transformers/models/audioflamingo3/modular_audioflamingo3.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `AudioFlamingo3Attention` (L48), `AudioFlamingo3EncoderLayer` (L52), `AudioFlamingo3PreTrainedModel` (L56), `AudioFlamingo3ModelOutputWithPast` (L61), `AudioFlamingo3CausalLMOutputWithPast` (L71), `AudioFlamingo3Encoder` (L96), `AudioFlamingo3MultiModalProjector` (L166), `AudioFlamingo3Model` (L189), `AudioFlamingo3ForConditionalGeneration` (L284). |
| [`src/transformers/models/audioflamingo3/processing_audioflamingo3.py`#L37](../../../../OSS/transformers/src/transformers/models/audioflamingo3/processing_audioflamingo3.py#L37) | Python implementation/support module; key declarations: AudioFlamingo3Processor **Declarations:** `AudioFlamingo3Processor` (L37). |
| [`tests/models/audioflamingo3/__init__.py`](../../../../OSS/transformers/tests/models/audioflamingo3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/audioflamingo3/test_modeling_audioflamingo3.py`#L45](../../../../OSS/transformers/tests/models/audioflamingo3/test_modeling_audioflamingo3.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AudioFlamingo3ModelTester` (L45), `AudioFlamingo3ForConditionalGenerationModelTest` (L78), `AudioFlamingo3ForConditionalGenerationIntegrationTest` (L134). |
| [`tests/models/audioflamingo3/test_processing_audioflamingo3.py`#L32](../../../../OSS/transformers/tests/models/audioflamingo3/test_processing_audioflamingo3.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AudioFlamingo3ProcessorTest` (L32). |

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
