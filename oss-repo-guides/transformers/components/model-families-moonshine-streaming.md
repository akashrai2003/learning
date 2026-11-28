# Moonshine Streaming model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/moonshine_streaming.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/moonshine_streaming.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Moonshine Streaming` (L25), `MoonshineStreamingProcessor` (L83), `MoonshineStreamingEncoderConfig` (L87), `MoonshineStreamingConfig` (L91), `MoonshineStreamingModel` (L95), `MoonshineStreamingForConditionalGeneration` (L100). |
| [`src/transformers/models/moonshine_streaming/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/moonshine_streaming/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/moonshine_streaming/configuration_moonshine_streaming.py`#L25](../../../../OSS/transformers/src/transformers/models/moonshine_streaming/configuration_moonshine_streaming.py#L25) | sample_rate (`int`, *optional*, defaults to 16000):
    The sample rate of the audio input in Hz.
frame_ms (`float`, *optional*, defaults to 5.0):
    The frame duration in milliseconds for audio processing.
sliding_wind; key declarations: MoonshineStreamingEncoderConfig, MoonshineStreamingConfig **Declarations:** `MoonshineStreamingEncoderConfig` (L25), `MoonshineStreamingConfig` (L80). |
| [`src/transformers/models/moonshine_streaming/modeling_moonshine_streaming.py`#L58](../../../../OSS/transformers/src/transformers/models/moonshine_streaming/modeling_moonshine_streaming.py#L58) | attention_mask (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):
    Mask to avoid performing attention on padding token indices after sequence compression. Returned because the
    sequence length m; key declarations: MoonshineStreamingEncoderModelOutput, MoonshineStreamingFrameCMVN, MoonshineStreamingAsinhCompression, MoonshineStreamingCausalConv1d, MoonshineStreamingLayerNorm, MoonshineStreamingEncoderMLP, repeat_kv, eager_attention_forward **Declarations:** `MoonshineStreamingEncoderModelOutput` (L58), `MoonshineStreamingFrameCMVN` (L71), `MoonshineStreamingAsinhCompression` (L83), `MoonshineStreamingCausalConv1d` (L92), `MoonshineStreamingLayerNorm` (L121), `MoonshineStreamingEncoderMLP` (L134), `repeat_kv` (L149), `eager_attention_forward` (L161), `MoonshineStreamingEncoderAttention` (L186), `MoonshineStreamingEncoderLayer` (L243), `MoonshineStreamingEncoderEmbedder` (L285), `MoonshineStreamingPreTrainedModel` (L320) … 12 more top-level declarations. |
| [`src/transformers/models/moonshine_streaming/modular_moonshine_streaming.py`#L51](../../../../OSS/transformers/src/transformers/models/moonshine_streaming/modular_moonshine_streaming.py#L51) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MoonshineStreamingProcessor` (L51), `MoonshineStreamingEncoderModelOutput` (L66), `MoonshineStreamingFrameCMVN` (L79), `MoonshineStreamingAsinhCompression` (L91), `MoonshineStreamingCausalConv1d` (L100), `MoonshineStreamingLayerNorm` (L129), `MoonshineStreamingEncoderMLP` (L142), `MoonshineStreamingEncoderAttention` (L145), `MoonshineStreamingEncoderLayer` (L202), `MoonshineStreamingEncoderEmbedder` (L211), `MoonshineStreamingPreTrainedModel` (L245), `sliding_window_mask_function` (L260) … 5 more top-level declarations. |
| [`src/transformers/models/moonshine_streaming/processing_moonshine_streaming.py`#L28](../../../../OSS/transformers/src/transformers/models/moonshine_streaming/processing_moonshine_streaming.py#L28) | Python implementation/support module; key declarations: MoonshineStreamingProcessor **Declarations:** `MoonshineStreamingProcessor` (L28). |
| [`tests/models/moonshine_streaming/__init__.py`](../../../../OSS/transformers/tests/models/moonshine_streaming/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/moonshine_streaming/test_modeling_moonshine_streaming.py`#L46](../../../../OSS/transformers/tests/models/moonshine_streaming/test_modeling_moonshine_streaming.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MoonshineStreamingModelTester` (L46), `MoonshineStreamingModelTest` (L128), `MoonshineStreamingModelIntegrationTests` (L475). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
