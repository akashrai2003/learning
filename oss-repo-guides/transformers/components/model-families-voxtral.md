# Voxtral model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/voxtral.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/voxtral.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Voxtral` (L18), `Key Features` (L29), `Usage` (L40), `Audio Instruct Mode` (L42), `Transcription Mode` (L304), `set the language if already known for better accuracy` (L318). |
| [`src/transformers/models/voxtral/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/voxtral/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/voxtral/configuration_voxtral.py`#L25](../../../../OSS/transformers/src/transformers/models/voxtral/configuration_voxtral.py#L25) | max_source_positions (`int`, *optional*, defaults to 1500):
    The maximum sequence length of log-mel filter-bank features that this model might ever be used with.

```python
>>> from transformers import VoxtralEncoderC; key declarations: VoxtralEncoderConfig, VoxtralConfig **Declarations:** `VoxtralEncoderConfig` (L25), `VoxtralConfig` (L76). |
| [`src/transformers/models/voxtral/convert_voxtral_weights_to_hf.py`#L71](../../../../OSS/transformers/src/transformers/models/voxtral/convert_voxtral_weights_to_hf.py#L71) | Map of a key of the original state dict to the equivalent key in HF format; key declarations: convert_config, map_old_key_to_new, permute_for_rope, convert_state_dict, write_model, write_processor, main **Declarations:** `convert_config` (L71), `map_old_key_to_new` (L126), `permute_for_rope` (L137), `convert_state_dict` (L145), `write_model` (L173), `write_processor` (L238), `main` (L252). |
| [`src/transformers/models/voxtral/modeling_voxtral.py`#L47](../../../../OSS/transformers/src/transformers/models/voxtral/modeling_voxtral.py#L47) | Multi-headed attention from 'Attention Is All You Need' paper; key declarations: eager_attention_forward, VoxtralAttention, VoxtralEncoderLayer, VoxtralPreTrainedModel, VoxtralEncoder, VoxtralMultiModalProjector, VoxtralModelOutputWithPast, VoxtralModel **Declarations:** `eager_attention_forward` (L47), `VoxtralAttention` (L73), `VoxtralEncoderLayer` (L161), `VoxtralPreTrainedModel` (L218), `VoxtralEncoder` (L237), `VoxtralMultiModalProjector` (L342), `VoxtralModelOutputWithPast` (L362), `VoxtralModel` (L377), `VoxtralForConditionalGeneration` (L484). |
| [`src/transformers/models/voxtral/modular_voxtral.py`#L45](../../../../OSS/transformers/src/transformers/models/voxtral/modular_voxtral.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VoxtralAttention` (L45), `VoxtralEncoderLayer` (L49), `VoxtralPreTrainedModel` (L53), `VoxtralEncoder` (L67), `VoxtralMultiModalProjector` (L126), `VoxtralModelOutputWithPast` (L146), `VoxtralModel` (L161), `VoxtralForConditionalGeneration` (L268). |
| [`src/transformers/models/voxtral/processing_voxtral.py`#L48](../../../../OSS/transformers/src/transformers/models/voxtral/processing_voxtral.py#L48) | max_source_positions (`int`, *optional*, defaults to `3000`):
    Maximum number of positions per chunk when splitting mel spectrogram features along the time dimension.; key declarations: VoxtralAudioKwargs, VoxtralProcessorKwargs, VoxtralProcessor **Declarations:** `VoxtralAudioKwargs` (L48), `VoxtralProcessorKwargs` (L57), `VoxtralProcessor` (L63). |
| [`tests/models/voxtral/__init__.py`](../../../../OSS/transformers/tests/models/voxtral/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/voxtral/test_modeling_voxtral.py`#L44](../../../../OSS/transformers/tests/models/voxtral/test_modeling_voxtral.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VoxtralModelTester` (L44), `VoxtralForConditionalGenerationModelTest` (L73), `VoxtralForConditionalGenerationIntegrationTest` (L129). |
| [`tests/models/voxtral/test_processing_voxtral.py`#L22](../../../../OSS/transformers/tests/models/voxtral/test_processing_voxtral.py#L22) | Test/support module; exercises test_voxtral_assistant_prefill_matches_mistral_tokenizer **Declarations:** `test_voxtral_assistant_prefill_matches_mistral_tokenizer` (L22). |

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
