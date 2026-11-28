# Pe Video model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pe_video.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/pe_video.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PE Video` (L19), `Quickstart` (L27), `Usage tips and notes` (L54), `PeVideoConfig` (L60), `PeVideoEncoderConfig` (L64), `PeVideoVideoProcessor` (L68). |
| [`src/transformers/models/pe_video/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pe_video/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pe_video/configuration_pe_video.py`#L27](../../../../OSS/transformers/src/transformers/models/pe_video/configuration_pe_video.py#L27) | Example:

```python
>>> from transformers import PeAudioEncoder, PeAudioEncoderConfig

>>> # Initializing a PeAudioEncoder style configuration
>>> configuration = PeAudioEncoderConfig()

>>> # Initializing a model from t; key declarations: PeVideoEncoderConfig, PeVideoConfig **Declarations:** `PeVideoEncoderConfig` (L27), `PeVideoConfig` (L86). |
| [`src/transformers/models/pe_video/modeling_pe_video.py`#L53](../../../../OSS/transformers/src/transformers/models/pe_video/modeling_pe_video.py#L53) | loss (`torch.Tensor` of shape `(1,)`, *optional*):
    Contrastive loss computed between video and text representations.
logits_video_text (`torch.Tensor` of shape `(batch_size, batch_size)`, *optional*):
    Similarity ; key declarations: PeVideoOutput, PeVideoContrastiveHead, PeVideoMaskedGroupNorm, PeVideoConvBlock1d, PeVideoResnetBlock1d, PeVideoEncoderPatchEmbedder, PeVideoEncoderEmbedder, repeat_kv **Declarations:** `PeVideoOutput` (L53), `PeVideoContrastiveHead` (L82), `PeVideoMaskedGroupNorm` (L96), `PeVideoConvBlock1d` (L120), `PeVideoResnetBlock1d` (L138), `PeVideoEncoderPatchEmbedder` (L167), `PeVideoEncoderEmbedder` (L188), `repeat_kv` (L214), `eager_attention_forward` (L226), `stack_freqs` (L251), `apply_rotary_pos_emb` (L259), `PeVideoEncoderRMSNorm` (L268) … 7 more top-level declarations. |
| [`src/transformers/models/pe_video/modular_pe_video.py`#L44](../../../../OSS/transformers/src/transformers/models/pe_video/modular_pe_video.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PeVideoOutput` (L44), `PeVideoContrastiveHead` (L73), `PeVideoEncoderPatchEmbedder` (L76), `PeVideoEncoderEmbedder` (L79), `PeVideoPreTrainedModel` (L105), `PeVideoEncoder` (L116), `PeVideoModel` (L171). |
| [`src/transformers/models/pe_video/processing_pe_video.py`#L4](../../../../OSS/transformers/src/transformers/models/pe_video/processing_pe_video.py#L4) | Python implementation/support module; key declarations: PeVideoProcessor **Declarations:** `PeVideoProcessor` (L4). |
| [`src/transformers/models/pe_video/video_processing_pe_video.py`#L26](../../../../OSS/transformers/src/transformers/models/pe_video/video_processing_pe_video.py#L26) | Python implementation/support module; key declarations: PeVideoVideoProcessor **Declarations:** `PeVideoVideoProcessor` (L26). |
| [`tests/models/pe_video/__init__.py`](../../../../OSS/transformers/tests/models/pe_video/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pe_video/test_modeling_pe_video.py`#L43](../../../../OSS/transformers/tests/models/pe_video/test_modeling_pe_video.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PeVideoEncoderTester` (L43), `PeVideoEncoderTest` (L133), `PeVideoTextModelTester` (L199), `PeVideoModelTester` (L263), `PeVideoModelTest` (L315), `PeVideoIntegrationTest` (L376). |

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
