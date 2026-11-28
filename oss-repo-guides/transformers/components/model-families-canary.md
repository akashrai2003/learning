# Canary model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/canary.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/canary.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Canary` (L22), `Overview` (L24), `Usage` (L41), `Transcription` (L43), `Translation` (L62), `Batch inference` (L76). |
| [`src/transformers/models/canary/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/canary/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/canary/configuration_canary.py`#L30](../../../../OSS/transformers/src/transformers/models/canary/configuration_canary.py#L30) | ```python
>>> from transformers import CanaryDecoderModel, CanaryDecoderConfig

>>> # Initializing a CanaryDecoder canary_decoder-7b style configuration
>>> configuration = CanaryDecoderConfig()

>>> # Initializing a mod; key declarations: CanaryDecoderConfig, CanaryConfig **Declarations:** `CanaryDecoderConfig` (L30), `CanaryConfig` (L84). |
| [`src/transformers/models/canary/convert_canary_nemo_to_hf.py`#L101](../../../../OSS/transformers/src/transformers/models/canary/convert_canary_nemo_to_hf.py#L101) | Extract a Canary `.nemo` (tar) archive into `extract_dir`.; key declarations: extract_nemo_archive, convert_decoder_config, permute_for_sinusoids, load_and_convert_state_dict, write_processor, main **Declarations:** `extract_nemo_archive` (L101), `convert_decoder_config` (L109), `permute_for_sinusoids` (L130), `load_and_convert_state_dict` (L142), `write_processor` (L164), `main` (L192). |
| [`src/transformers/models/canary/modeling_canary.py`#L50](../../../../OSS/transformers/src/transformers/models/canary/modeling_canary.py#L50) | Identical to [`SinusoidsPositionEmbedding`] except that the timescales and the `1 / sqrt(channels)` scaling match
NeMo's `FixedPositionalEncoding`, and it is indexed by `position_ids`.; key declarations: CanaryPositionalEmbedding, CanaryPreTrainedModel, CanaryDecoderMLP, repeat_kv, eager_attention_forward, CanarySelfAttention, CanaryCrossAttention, CanaryDecoderLayer **Declarations:** `CanaryPositionalEmbedding` (L50), `CanaryPreTrainedModel` (L77), `CanaryDecoderMLP` (L96), `repeat_kv` (L111), `eager_attention_forward` (L123), `CanarySelfAttention` (L149), `CanaryCrossAttention` (L217), `CanaryDecoderLayer` (L294), `CanaryDecoder` (L348), `CanaryModel` (L457), `shift_tokens_right` (L545), `CanaryForConditionalGeneration` (L567). |
| [`src/transformers/models/canary/modular_canary.py`#L50](../../../../OSS/transformers/src/transformers/models/canary/modular_canary.py#L50) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `CanaryDecoderConfig` (L50), `CanaryConfig` (L79), `CanaryPositionalEmbedding` (L142), `CanaryPreTrainedModel` (L163), `CanaryDecoder` (L176), `CanaryModel` (L269), `CanaryForConditionalGeneration` (L281). |
| [`src/transformers/models/canary/processing_canary.py`#L64](../../../../OSS/transformers/src/transformers/models/canary/processing_canary.py#L64) | Python implementation/support module; key declarations: CanaryProcessor **Declarations:** `CanaryProcessor` (L64). |
| [`tests/models/canary/__init__.py`](../../../../OSS/transformers/tests/models/canary/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/canary/test_modeling_canary.py`#L38](../../../../OSS/transformers/tests/models/canary/test_modeling_canary.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CanaryModelTester` (L38), `CanaryModelTest` (L132), `CanaryIntegrationTest` (L494). |
| [`tests/models/canary/test_processing_canary.py`#L25](../../../../OSS/transformers/tests/models/canary/test_processing_canary.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_get_prompt` (L25), `CanaryProcessorTest` (L34). |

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
