# Qwen3 Omni Moe model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/qwen3_omni_moe.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/qwen3_omni_moe.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Qwen3-Omni-MOE` (L18), `Overview` (L25), `Notes` (L33), `Usage example` (L39), `Single Media inference` (L43), `Generation params for audio or text can be different and have to be prefixed with `thinker_` or `talker_`` (L89). |
| [`src/transformers/models/qwen3_omni_moe/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/qwen3_omni_moe/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/qwen3_omni_moe/configuration_qwen3_omni_moe.py`#L30](../../../../OSS/transformers/src/transformers/models/qwen3_omni_moe/configuration_qwen3_omni_moe.py#L30) | max_source_positions (`int`, *optional*, defaults to 1500):
    Maximum sequence length for the inputs
n_window (`int`, *optional*, defaults to 50):
    Number of windows
output_dim (`int`, *optional*, defaults to 3584):; key declarations: Qwen3OmniMoeAudioEncoderConfig, Qwen3OmniMoeVisionEncoderConfig, Qwen3OmniMoeTextConfig, Qwen3OmniMoeThinkerConfig, Qwen3OmniMoeTalkerCodePredictorConfig, Qwen3OmniMoeTalkerTextConfig, Qwen3OmniMoeTalkerConfig, Qwen3OmniMoeCode2WavConfig **Declarations:** `Qwen3OmniMoeAudioEncoderConfig` (L30), `Qwen3OmniMoeVisionEncoderConfig` (L76), `Qwen3OmniMoeTextConfig` (L109), `Qwen3OmniMoeThinkerConfig` (L191), `Qwen3OmniMoeTalkerCodePredictorConfig` (L240), `Qwen3OmniMoeTalkerTextConfig` (L307), `Qwen3OmniMoeTalkerConfig` (L395), `Qwen3OmniMoeCode2WavConfig` (L474), `Qwen3OmniMoeConfig` (L530). |
| [`src/transformers/models/qwen3_omni_moe/modeling_qwen3_omni_moe.py`#L85](../../../../OSS/transformers/src/transformers/models/qwen3_omni_moe/modeling_qwen3_omni_moe.py#L85) | deepstack_features (`List[torch.Tensor]`, *optional*):
    List of hidden-states (feature maps) from deepstack layers.; key declarations: BaseModelOutputWithDeepstackFeatures, SinusoidsPositionEmbedding, Qwen3OmniMoePreTrainedModel, _get_feat_extract_output_lengths, Qwen3OmniMoePreTrainedModelForConditionalGeneration, repeat_kv, eager_attention_forward, Qwen3OmniMoeAudioAttention **Declarations:** `BaseModelOutputWithDeepstackFeatures` (L85), `SinusoidsPositionEmbedding` (L94), `Qwen3OmniMoePreTrainedModel` (L116), `_get_feat_extract_output_lengths` (L150), `Qwen3OmniMoePreTrainedModelForConditionalGeneration` (L160), `repeat_kv` (L467), `eager_attention_forward` (L479), `Qwen3OmniMoeAudioAttention` (L509), `Qwen3OmniMoeAudioEncoderLayer` (L604), `chunk_and_pad_features` (L653), `get_valid_indices` (L688), `get_audio_cu_seqlens` (L707) … 12 more top-level declarations. |
| [`src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py`#L114](../../../../OSS/transformers/src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py#L114) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `_get_feat_extract_output_lengths` (L114), `chunk_and_pad_features` (L124), `get_valid_indices` (L159), `get_audio_cu_seqlens` (L178), `BaseModelOutputWithDeepstackFeatures` (L222), `Qwen3OmniMoeAudioEncoderConfig` (L233), `Qwen3OmniMoeVisionEncoderConfig` (L257), `Qwen3OmniMoeTextConfig` (L263), `Qwen3OmniMoeThinkerConfig` (L345), `Qwen3OmniMoeTalkerCodePredictorConfig` (L386), `Qwen3OmniMoeTalkerTextConfig` (L409), `Qwen3OmniMoeTalkerConfig` (L433) … 12 more top-level declarations. |
| [`src/transformers/models/qwen3_omni_moe/processing_qwen3_omni_moe.py`#L44](../../../../OSS/transformers/src/transformers/models/qwen3_omni_moe/processing_qwen3_omni_moe.py#L44) | min_pixels (`int`, *optional*):
    Minimum number of pixels (height × width) for video frames after resizing. Frames smaller than this
    threshold will be upscaled to meet the minimum requirement.
max_pixels (`int`, *; key declarations: DeprecatedQwen3OmniMoeVideosKwargs, Qwen3OmniMoeProcessorKwargs, _get_feat_extract_output_lengths, Qwen3OmniMoeProcessor **Declarations:** `DeprecatedQwen3OmniMoeVideosKwargs` (L44), `Qwen3OmniMoeProcessorKwargs` (L98), `_get_feat_extract_output_lengths` (L117), `Qwen3OmniMoeProcessor` (L128). |
| [`tests/models/qwen3_omni_moe/__init__.py`](../../../../OSS/transformers/tests/models/qwen3_omni_moe/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/qwen3_omni_moe/test_modeling_qwen3_omni_moe.py`#L73](../../../../OSS/transformers/tests/models/qwen3_omni_moe/test_modeling_qwen3_omni_moe.py#L73) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3OmniMoeThinkerForConditionalGenerationTester` (L73), `Qwen3OmniMoeThinkerForConditionalGenerationModelTest` (L271), `Qwen3OmniModelIntegrationTest` (L699). |
| [`tests/models/qwen3_omni_moe/test_processing_qwen3_omni_moe.py`#L42](../../../../OSS/transformers/tests/models/qwen3_omni_moe/test_processing_qwen3_omni_moe.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Qwen3OmniMoeProcessorTest` (L42). |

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
