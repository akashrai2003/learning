# Phi4 Multimodal model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/phi4_multimodal.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/phi4_multimodal.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Phi4 Multimodal` (L19), `Notes` (L95), `Phi4MultimodalFeatureExtractor` (L143), `Phi4MultimodalImageProcessor` (L147), `Phi4MultimodalProcessor` (L152), `Phi4MultimodalAudioConfig` (L157). |
| [`src/transformers/models/phi4_multimodal/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/phi4_multimodal/configuration_phi4_multimodal.py`#L32](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/configuration_phi4_multimodal.py#L32) | crop_size (`int`, *optional*, defaults to 448):
    Crop size for the input images.
feature_layer (`int`, *optional*, defaults to -2):
    The index of the layer of the encoder from which to extract image features.

Exam; key declarations: Phi4MultimodalVisionConfig, Phi4MultimodalAudioConfig, Phi4MultimodalConfig **Declarations:** `Phi4MultimodalVisionConfig` (L32), `Phi4MultimodalAudioConfig` (L68), `Phi4MultimodalConfig` (L160). |
| [`src/transformers/models/phi4_multimodal/convert_phi4_multimodal_weights_to_hf.py`#L59](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/convert_phi4_multimodal_weights_to_hf.py#L59) | Map of a key of the original state dict to the equivalent key in HF format; key declarations: map_old_key_to_new, convert_state_dict, convert_config, read_json, convert_and_write_model, convert_and_save_processor, extract_adapters_data, main **Declarations:** `map_old_key_to_new` (L59), `convert_state_dict` (L78), `convert_config` (L88), `read_json` (L138), `convert_and_write_model` (L143), `convert_and_save_processor` (L169), `extract_adapters_data` (L216), `main` (L252). |
| [`src/transformers/models/phi4_multimodal/feature_extraction_phi4_multimodal.py`#L34](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/feature_extraction_phi4_multimodal.py#L34) | Processor class for Phi4Multimodal; key declarations: Phi4MultimodalFeatureExtractor **Declarations:** `Phi4MultimodalFeatureExtractor` (L34). |
| [`src/transformers/models/phi4_multimodal/image_processing_phi4_multimodal.py`#L31](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/image_processing_phi4_multimodal.py#L31) | Image processor class for Phi4Multimodal.; key declarations: Phi4MultimodalImageProcessorKwargs, Phi4MultimodalImageProcessor **Declarations:** `Phi4MultimodalImageProcessorKwargs` (L31), `Phi4MultimodalImageProcessor` (L44). |
| [`src/transformers/models/phi4_multimodal/modeling_phi4_multimodal.py`#L53](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/modeling_phi4_multimodal.py#L53) | Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a
[`Phi4MultimodalVisionEncoderLayer`].

Args:
    config: Phi4MultimodalVisionConfig; key declarations: Phi4MultimodalVisionMLP, simple_eager_attention_forward, Phi4MultimodalVisionAttention, Phi4MultimodalVisionEncoderLayer, Phi4MultimodalVisionEncoder, Phi4MultimodalVisionPreTrainedModel, Phi4MultimodalVisionEmbeddings, Phi4MultimodalVisionMultiheadAttentionPoolingHead **Declarations:** `Phi4MultimodalVisionMLP` (L53), `simple_eager_attention_forward` (L68), `Phi4MultimodalVisionAttention` (L90), `Phi4MultimodalVisionEncoderLayer` (L140), `Phi4MultimodalVisionEncoder` (L174), `Phi4MultimodalVisionPreTrainedModel` (L211), `Phi4MultimodalVisionEmbeddings` (L264), `Phi4MultimodalVisionMultiheadAttentionPoolingHead` (L361), `Phi4MultimodalVisionModel` (L387), `Phi4MultimodalImageEmbedding` (L455), `Phi4MultimodalAudioMLP` (L591), `Phi4MultimodalAudioAttention` (L612) … 12 more top-level declarations. |
| [`src/transformers/models/phi4_multimodal/modular_phi4_multimodal.py`#L70](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/modular_phi4_multimodal.py#L70) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Phi4MultimodalVisionConfig` (L70), `Phi4MultimodalAudioConfig` (L102), `Phi4MultimodalConfig` (L194), `Phi4MultimodalVisionMLP` (L235), `simple_eager_attention_forward` (L239), `Phi4MultimodalVisionAttention` (L261), `Phi4MultimodalVisionEncoderLayer` (L311), `Phi4MultimodalVisionEncoder` (L318), `Phi4MultimodalVisionPreTrainedModel` (L326), `Phi4MultimodalVisionEmbeddings` (L378), `Phi4MultimodalVisionMultiheadAttentionPoolingHead` (L437), `Phi4MultimodalVisionModel` (L457) … 12 more top-level declarations. |
| [`src/transformers/models/phi4_multimodal/processing_phi4_multimodal.py`#L28](../../../../OSS/transformers/src/transformers/models/phi4_multimodal/processing_phi4_multimodal.py#L28) | Processor class for Phi4Multimodal; key declarations: Phi4MultimodalProcessor **Declarations:** `Phi4MultimodalProcessor` (L28). |
| [`tests/models/phi4_multimodal/__init__.py`](../../../../OSS/transformers/tests/models/phi4_multimodal/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/phi4_multimodal/test_feature_extraction_phi4_multimodal.py`#L36](../../../../OSS/transformers/tests/models/phi4_multimodal/test_feature_extraction_phi4_multimodal.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Phi4MultimodalFeatureExtractionTester` (L36), `Phi4MultimodalFeatureExtractionTest` (L92). |
| [`tests/models/phi4_multimodal/test_image_processing_phi4_multimodal.py`#L37](../../../../OSS/transformers/tests/models/phi4_multimodal/test_image_processing_phi4_multimodal.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Phi4MultimodalImageProcessingTester` (L37), `Phi4MultimodalImageProcessingTest` (L68). |
| [`tests/models/phi4_multimodal/test_modeling_phi4_multimodal.py`#L62](../../../../OSS/transformers/tests/models/phi4_multimodal/test_modeling_phi4_multimodal.py#L62) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Phi4MultimodalModelTester` (L62), `Phi4MultimodalModelTest` (L197), `Phi4MultimodalIntegrationTest` (L274). |
| [`tests/models/phi4_multimodal/test_processing_phi4_multimodal.py`#L32](../../../../OSS/transformers/tests/models/phi4_multimodal/test_processing_phi4_multimodal.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Phi4MultimodalProcessorTest` (L32). |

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

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
