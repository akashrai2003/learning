# Pe Audio Video model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pe_audio_video.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/pe_audio_video.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PE Audio Video` (L19), `Quickstart` (L27), `Usage tips and notes` (L59), `PeAudioVideoConfig` (L66), `PeAudioVideoEncoderConfig` (L70), `PeAudioVideoProcessor` (L74). |
| [`src/transformers/models/pe_audio_video/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pe_audio_video/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pe_audio_video/configuration_pe_audio_video.py`#L26](../../../../OSS/transformers/src/transformers/models/pe_audio_video/configuration_pe_audio_video.py#L26) | video_config (`Union[PreTrainedConfig, dict]`, *optional*):
    Configuration for the video encoder. If a dictionary is provided, it is used to instantiate
    [`~transformers.PeVideoEncoderConfig`].

```python
>>> from ; key declarations: PeAudioVideoEncoderConfig, PeAudioVideoConfig **Declarations:** `PeAudioVideoEncoderConfig` (L26), `PeAudioVideoConfig` (L78). |
| [`src/transformers/models/pe_audio_video/convert_pe_audio_video_to_hf.py`#L61](../../../../OSS/transformers/src/transformers/models/pe_audio_video/convert_pe_audio_video_to_hf.py#L61) | Permute weights for rotary embeddings.
Based on convert_perception_lm_weights_to_hf.py line 227-228; key declarations: convert_key, permute **Declarations:** `convert_key` (L61), `permute` (L67). |
| [`src/transformers/models/pe_audio_video/modeling_pe_audio_video.py`#L45](../../../../OSS/transformers/src/transformers/models/pe_audio_video/modeling_pe_audio_video.py#L45) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: PeAudioVideoMaskedGroupNorm, PeAudioVideoConvBlock1d, PeAudioVideoResnetBlock1d, PeAudioVideoEncoderPatchEmbedder, PeAudioVideoContrastiveHead, PeAudioVideoEncoderEmbedder, repeat_kv, eager_attention_forward **Declarations:** `PeAudioVideoMaskedGroupNorm` (L45), `PeAudioVideoConvBlock1d` (L69), `PeAudioVideoResnetBlock1d` (L87), `PeAudioVideoEncoderPatchEmbedder` (L116), `PeAudioVideoContrastiveHead` (L137), `PeAudioVideoEncoderEmbedder` (L151), `repeat_kv` (L248), `eager_attention_forward` (L260), `stack_freqs` (L285), `apply_rotary_pos_emb` (L293), `PeAudioVideoEncoderAttention` (L301), `PeAudioVideoEncoderMLP` (L372) … 9 more top-level declarations. |
| [`src/transformers/models/pe_audio_video/modular_pe_audio_video.py`#L35](../../../../OSS/transformers/src/transformers/models/pe_audio_video/modular_pe_audio_video.py#L35) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PeAudioVideoMaskedGroupNorm` (L35), `PeAudioVideoConvBlock1d` (L59), `PeAudioVideoResnetBlock1d` (L77), `PeAudioVideoEncoderPatchEmbedder` (L106), `PeAudioVideoContrastiveHead` (L127), `PeAudioVideoEncoderEmbedder` (L141), `PeAudioVideoEncoderAttention` (L239), `PeAudioVideoEncoderLayer` (L282), `PeAudioVideoEncoderRMSNorm` (L288), `stack_freqs` (L291), `apply_rotary_pos_emb` (L299), `PeAudioVideoEncoderRotaryEmbedding` (L307) … 6 more top-level declarations. |
| [`src/transformers/models/pe_audio_video/processing_pe_audio_video.py`#L17](../../../../OSS/transformers/src/transformers/models/pe_audio_video/processing_pe_audio_video.py#L17) | Python implementation/support module; key declarations: PeAudioVideoProcessor **Declarations:** `PeAudioVideoProcessor` (L17). |
| [`tests/models/pe_audio_video/__init__.py`](../../../../OSS/transformers/tests/models/pe_audio_video/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pe_audio_video/test_modeling_pe_audio_video.py`#L44](../../../../OSS/transformers/tests/models/pe_audio_video/test_modeling_pe_audio_video.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PeAudioVideoEncoderTester` (L44), `PeAudioVideoEncoderTest` (L208), `PeAudioVideoModelIntegrationTest` (L279). |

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
