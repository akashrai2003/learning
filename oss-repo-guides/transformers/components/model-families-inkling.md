# Inkling model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/inkling.md`#L28](../../../../OSS/transformers/docs/source/en/model_doc/inkling.md#L28) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Inkling` (L28), `Notes` (L108), `InklingAudioConfig` (L232), `InklingConfig` (L236), `InklingTextConfig` (L240), `InklingVisionConfig` (L244). |
| [`src/transformers/models/inkling/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/inkling/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/inkling/configuration_inkling.py`#L30](../../../../OSS/transformers/src/transformers/models/inkling/configuration_inkling.py#L30) | unpadded_vocab_size (`int`, *optional*, defaults to `None`):
    Number of rows the checkpoint's unembedding matrix actually holds when the head is not padded to
    `vocab_size`. Logits beyond it are dropped. If `None`,; key declarations: InklingTextConfig, InklingAudioConfig, InklingVisionConfig, InklingConfig **Declarations:** `InklingTextConfig` (L30), `InklingAudioConfig` (L197), `InklingVisionConfig` (L224), `InklingConfig` (L250). |
| [`src/transformers/models/inkling/feature_extraction_inkling.py`#L30](../../../../OSS/transformers/src/transformers/models/inkling/feature_extraction_inkling.py#L30) | Constructs a TML audio feature extractor, which converts raw audio waveforms into log-mel spectrogram
features (mel filterbank energies in log10 space). The quantization of these features into discrete
dMel bins is perfo; key declarations: _to_exact_int, InklingFeatureExtractor **Declarations:** `_to_exact_int` (L30), `InklingFeatureExtractor` (L38). |
| [`src/transformers/models/inkling/image_processing_inkling.py`#L29](../../../../OSS/transformers/src/transformers/models/inkling/image_processing_inkling.py#L29) | rescale_image_frac (`float`, *optional*):
    Factor applied to the image's long edge before patch division, preserving aspect ratio. `None` disables
    the pre-scaling.
rescale_image_max_upscaled_long_edge (`int`, *opt; key declarations: InklingImageProcessorKwargs, get_patch_grid, get_rescaled_size, divide_to_patches, InklingImageProcessor **Declarations:** `InklingImageProcessorKwargs` (L29), `get_patch_grid` (L43), `get_rescaled_size` (L48), `divide_to_patches` (L66), `InklingImageProcessor` (L81). |
| [`src/transformers/models/inkling/modeling_inkling.py`#L63](../../../../OSS/transformers/src/transformers/models/inkling/modeling_inkling.py#L63) | hidden states conditioned relative position bias. `proj` is a trained bank of bias-vs-distance profiles; each token's
`relative_states` mixes them into one bias value per backward distance
(`sglang RelLogitsProj` + the F; key declarations: InklingModelOutputWithPast, InklingCausalLMOutputWithPast, InklingRMSNorm, InklingRelativeLogits, repeat_kv, eager_attention_forward, InklingAttention, InklingMLP **Declarations:** `InklingModelOutputWithPast` (L63), `InklingCausalLMOutputWithPast` (L77), `InklingRMSNorm` (L90), `InklingRelativeLogits` (L110), `repeat_kv` (L136), `eager_attention_forward` (L148), `InklingAttention` (L176), `InklingMLP` (L277), `InklingExperts` (L295), `InklingTopkRouter` (L334), `InklingSharedExperts` (L374), `InklingMoE` (L401) … 12 more top-level declarations. |
| [`src/transformers/models/inkling/modular_inkling.py`#L66](../../../../OSS/transformers/src/transformers/models/inkling/modular_inkling.py#L66) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `InklingTextConfig` (L66), `InklingAudioConfig` (L233), `InklingVisionConfig` (L260), `InklingConfig` (L286), `InklingModelOutputWithPast` (L322), `InklingCausalLMOutputWithPast` (L326), `InklingRMSNorm` (L330), `InklingRelativeLogits` (L334), `eager_attention_forward` (L360), `InklingAttention` (L388), `InklingMLP` (L489), `InklingExperts` (L500) … 12 more top-level declarations. |
| [`src/transformers/models/inkling/processing_inkling.py`#L31](../../../../OSS/transformers/src/transformers/models/inkling/processing_inkling.py#L31) | Python implementation/support module; key declarations: InklingProcessor **Declarations:** `InklingProcessor` (L31). |
| [`tests/models/inkling/__init__.py`](../../../../OSS/transformers/tests/models/inkling/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/inkling/test_image_processing_inkling.py`#L32](../../../../OSS/transformers/tests/models/inkling/test_image_processing_inkling.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InklingImageProcessingTester` (L32), `InklingImageProcessingTest` (L44). |
| [`tests/models/inkling/test_modeling_inkling.py`#L51](../../../../OSS/transformers/tests/models/inkling/test_modeling_inkling.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InklingTextModelTester` (L51), `InklingTextModelTests` (L76), `InklingAudio2TextModelTester` (L145), `InklingAudio2TextModelTest` (L192), `InklingVision2TextModelTester` (L295), `InklingVision2TextModelTest` (L344), `InklingIntegrationTest` (L460). |
| [`tests/models/inkling/test_processing_inkling.py`#L46](../../../../OSS/transformers/tests/models/inkling/test_processing_inkling.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InklingProcessorTest` (L46), `InklingProcessingIntegrationTest` (L305). |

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

**Coverage note:** these 12 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
