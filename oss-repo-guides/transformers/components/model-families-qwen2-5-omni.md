# Qwen2 5 Omni model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen2_5_omni.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/qwen2_5_omni.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen2.5-Omni` (L18), `Overview` (L25), `Notes` (L36), `Usage example` (L42), `Single Media inference` (L46), `Generation params for audio or text can be different and have to be prefixed with `thinker_` or `talker_`` (L92). |
| [`src/transformers/models/qwen2_5_omni/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen2_5_omni/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen2_5_omni/configuration_qwen2_5_omni.py`#L30](../../../../OSS/transformers/src/transformers/models/qwen2_5_omni/configuration_qwen2_5_omni.py#L30) | window_size (`int`, *optional*, defaults to 11):
    Size of windows.
out_hidden_size (`int`, *optional*, defaults to 3584):
    The output hidden size of the vision model.
fullatt_block_indexes (`int`, *optional*, defau; key declarations: Qwen2_5OmniVisionEncoderConfig, Qwen2_5OmniAudioEncoderConfig, Qwen2_5OmniTextConfig, Qwen2_5OmniThinkerConfig, Qwen2_5OmniTalkerConfig, Qwen2_5OmniDiTConfig, Qwen2_5OmniBigVGANConfig, Qwen2_5OmniToken2WavConfig **Declarations:** `Qwen2_5OmniVisionEncoderConfig` (L30), `Qwen2_5OmniAudioEncoderConfig` (L77), `Qwen2_5OmniTextConfig` (L128), `Qwen2_5OmniThinkerConfig` (L211), `Qwen2_5OmniTalkerConfig` (L277), `Qwen2_5OmniDiTConfig` (L390), `Qwen2_5OmniBigVGANConfig` (L455), `Qwen2_5OmniToken2WavConfig` (L483), `Qwen2_5OmniConfig` (L532). |
| [`src/transformers/models/qwen2_5_omni/modeling_qwen2_5_omni.py`#L86](../../../../OSS/transformers/src/transformers/models/qwen2_5_omni/modeling_qwen2_5_omni.py#L86) | Generates a 1D Kaiser-windowed sinc filter.

Args:
    cutoff (float): Normalized cutoff frequency (0 to 0.5).
    half_width (float): Transition bandwidth.
    kernel_size (int): Number of filter taps.

Returns:
    tor; key declarations: kaiser_sinc_filter1d, Qwen2_5OmniPreTrainedModel, Qwen2_5OmniPreTrainedModelForConditionalGeneration, repeat_kv, eager_attention_forward, Qwen2_5OmniAudioAttention, Qwen2_5OmniAudioEncoderLayer, SinusoidsPositionEmbedding **Declarations:** `kaiser_sinc_filter1d` (L86), `Qwen2_5OmniPreTrainedModel` (L133), `Qwen2_5OmniPreTrainedModelForConditionalGeneration` (L157), `repeat_kv` (L507), `eager_attention_forward` (L519), `Qwen2_5OmniAudioAttention` (L549), `Qwen2_5OmniAudioEncoderLayer` (L648), `SinusoidsPositionEmbedding` (L697), `chunk_and_pad_features` (L718), `get_audio_cu_seqlens` (L753), `get_valid_indices` (L772), `get_pool_indices` (L790) … 12 more top-level declarations. |
| [`src/transformers/models/qwen2_5_omni/modular_qwen2_5_omni.py`#L86](../../../../OSS/transformers/src/transformers/models/qwen2_5_omni/modular_qwen2_5_omni.py#L86) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `chunk_and_pad_features` (L86), `get_audio_cu_seqlens` (L121), `get_valid_indices` (L140), `get_pool_indices` (L158), `Qwen2_5OmniVisionEncoderConfig` (L181), `Qwen2_5OmniAudioEncoderConfig` (L212), `Qwen2_5OmniTextConfig` (L245), `Qwen2_5OmniThinkerConfig` (L328), `Qwen2_5OmniTalkerConfig` (L394), `Qwen2_5OmniDiTConfig` (L507), `Qwen2_5OmniBigVGANConfig` (L572), `Qwen2_5OmniToken2WavConfig` (L600) … 12 more top-level declarations. |
| [`src/transformers/models/qwen2_5_omni/processing_qwen2_5_omni.py`#L44](../../../../OSS/transformers/src/transformers/models/qwen2_5_omni/processing_qwen2_5_omni.py#L44) | Processor class for Qwen2.5Omni.; key declarations: DeprecatedQwen2_5_OmniVideosKwargs, Qwen2_5OmniProcessorKwargs, _get_feat_extract_output_lengths, Qwen2_5OmniProcessor **Declarations:** `DeprecatedQwen2_5_OmniVideosKwargs` (L44), `Qwen2_5OmniProcessorKwargs` (L96), `_get_feat_extract_output_lengths` (L112), `Qwen2_5OmniProcessor` (L121). |
| [`tests/models/qwen2_5_omni/__init__.py`](../../../../OSS/transformers/tests/models/qwen2_5_omni/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen2_5_omni/test_modeling_qwen2_5_omni.py`#L69](../../../../OSS/transformers/tests/models/qwen2_5_omni/test_modeling_qwen2_5_omni.py#L69) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen2_5OmniThinkerForConditionalGenerationTester` (L69), `Qwen2_5OmniThinkerForConditionalGenerationModelTest` (L250), `Qwen2_5OmniModelIntegrationTest` (L606), `Qwen2_5OmniToken2WavMaxPositionEmbeddingsTest` (L1020). |
| [`tests/models/qwen2_5_omni/test_processing_qwen2_5_omni.py`#L44](../../../../OSS/transformers/tests/models/qwen2_5_omni/test_processing_qwen2_5_omni.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen2_5OmniProcessorTest` (L44). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
