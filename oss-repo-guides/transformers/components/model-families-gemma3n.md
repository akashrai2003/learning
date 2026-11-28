# Gemma3N model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gemma3n.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/gemma3n.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Gemma3n` (L25), `Overview` (L27), `Notes` (L114), `Gemma3nAudioFeatureExtractor` (L149), `Gemma3nProcessor` (L153), `Gemma3nTextConfig` (L158). |
| [`src/transformers/models/gemma3n/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gemma3n/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gemma3n/configuration_gemma3n.py`#L36](../../../../OSS/transformers/src/transformers/models/gemma3n/configuration_gemma3n.py#L36) | vocab_size_per_layer_input (`int`, *optional*, defaults to 262144):
    Vocabulary size of the per-layer text embeddings that augment the standard embeddings.
hidden_size_per_layer_input (`int`, *optional*, defaults to 2; key declarations: Gemma3nTextConfig, Gemma3nAudioConfig, Gemma3nVisionConfig, Gemma3nConfig **Declarations:** `Gemma3nTextConfig` (L36), `Gemma3nAudioConfig` (L236), `Gemma3nVisionConfig` (L336), `Gemma3nConfig` (L429). |
| [`src/transformers/models/gemma3n/convert_gemma3n_weights.py`#L231](../../../../OSS/transformers/src/transformers/models/gemma3n/convert_gemma3n_weights.py#L231) | Utility to convert Gemma models from Orbax to HF Transformers checkpoint.

python src/transformers/models/gemma3n/convert_gemma3n_weights.py \
    --variant='gemma3n_e4b' \
    --tokenizer_path="$HOME/tokenizers/gemma-3n; key declarations: convert_audio_encoder_weights, convert_transformer_weights, convert_vision_weights, convert, main **Declarations:** `convert_audio_encoder_weights` (L231), `convert_transformer_weights` (L348), `convert_vision_weights` (L513), `convert` (L646), `main` (L698). |
| [`src/transformers/models/gemma3n/feature_extraction_gemma3n.py`#L28](../../../../OSS/transformers/src/transformers/models/gemma3n/feature_extraction_gemma3n.py#L28) | Create a frequency bin conversion matrix (NumPy version).

Args:
    n_freqs (int): Number of frequencies to highlight/apply
    f_min (float): Minimum frequency (Hz)
    f_max (float): Maximum frequency (Hz)
    n_mels ; key declarations: create_fb_matrix, _unfold, Gemma3nAudioFeatureExtractor **Declarations:** `create_fb_matrix` (L28), `_unfold` (L89), `Gemma3nAudioFeatureExtractor` (L108). |
| [`src/transformers/models/gemma3n/modeling_gemma3n.py`#L69](../../../../OSS/transformers/src/transformers/models/gemma3n/modeling_gemma3n.py#L69) | audio_mel_mask (`torch.BoolTensor`, *optional*):
    A torch.BoolTensor of shape `(batch_size, num_frames)`; key declarations: Gemma3nAudioEncoderModelOutput, Gemma3nModelOutputWithPast, Gemma3nCausalLMOutputWithPast, Gemma3nRMSNorm, Gemma3nAudioRelativePositionEmbedding, Gemma3nAudioAttention, Gemma3nAudioCumulativeGroupNorm, Gemma3nAudioSSCPConvBlock **Declarations:** `Gemma3nAudioEncoderModelOutput` (L69), `Gemma3nModelOutputWithPast` (L80), `Gemma3nCausalLMOutputWithPast` (L100), `Gemma3nRMSNorm` (L118), `Gemma3nAudioRelativePositionEmbedding` (L142), `Gemma3nAudioAttention` (L308), `Gemma3nAudioCumulativeGroupNorm` (L532), `Gemma3nAudioSSCPConvBlock` (L641), `Gemma3nAudioSubSampleConvProjection` (L710), `Gemma3nAudioConformerAttention` (L783), `Gemma3nAudioConformerFeedForward` (L811), `Gemma3nAudioConformerLightConv1d` (L836) … 12 more top-level declarations. |
| [`src/transformers/models/gemma3n/modular_gemma3n.py`#L77](../../../../OSS/transformers/src/transformers/models/gemma3n/modular_gemma3n.py#L77) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Gemma3nTextConfig` (L77), `Gemma3nAudioConfig` (L245), `Gemma3nVisionConfig` (L345), `Gemma3nConfig` (L387), `Gemma3nAudioEncoderModelOutput` (L451), `Gemma3nModelOutputWithPast` (L460), `Gemma3nCausalLMOutputWithPast` (L470), `Gemma3nRMSNorm` (L480), `Gemma3nAudioRelativePositionEmbedding` (L504), `Gemma3nAudioAttention` (L670), `Gemma3nAudioCumulativeGroupNorm` (L894), `Gemma3nAudioSSCPConvBlock` (L1003) … 12 more top-level declarations. |
| [`src/transformers/models/gemma3n/processing_gemma3n.py`#L27](../../../../OSS/transformers/src/transformers/models/gemma3n/processing_gemma3n.py#L27) | Python implementation/support module; key declarations: Gemma3nProcessor **Declarations:** `Gemma3nProcessor` (L27). |
| [`tests/models/gemma3n/__init__.py`](../../../../OSS/transformers/tests/models/gemma3n/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gemma3n/test_feature_extraction_gemma3n.py`#L38](../../../../OSS/transformers/tests/models/gemma3n/test_feature_extraction_gemma3n.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma3nAudioFeatureExtractionTester` (L38), `Gemma3nAudioFeatureExtractionTest` (L121). |
| [`tests/models/gemma3n/test_modeling_gemma3n.py`#L78](../../../../OSS/transformers/tests/models/gemma3n/test_modeling_gemma3n.py#L78) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma3nAudioModelTester` (L78), `Gemma3nAudioModelTest` (L147), `Gemma3nTextModelTester` (L253), `Gemma3nTextModelTest` (L305), `Gemma3nVision2TextModelTester` (L537), `Gemma3nVision2TextModelTest` (L659), `Gemma3nIntegrationTest` (L829). |
| [`tests/models/gemma3n/test_processing_gemma3n.py`#L36](../../../../OSS/transformers/tests/models/gemma3n/test_processing_gemma3n.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma3nProcessorTest` (L36). |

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
