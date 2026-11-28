# Vivit model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vivit.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/vivit.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Video Vision Transformer (ViViT)` (L14), `Overview` (L21), `Using Scaled Dot Product Attention (SDPA)` (L32), `Training` (L55), `Inference` (L61), `VivitConfig` (L70). |
| [`src/transformers/models/vivit/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vivit/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vivit/configuration_vivit.py`#L24](../../../../OSS/transformers/src/transformers/models/vivit/configuration_vivit.py#L24) | ViViT model configuration; key declarations: VivitConfig **Declarations:** `VivitConfig` (L24). |
| [`src/transformers/models/vivit/convert_vivit_flax_to_pytorch.py`#L33](../../../../OSS/transformers/src/transformers/models/vivit/convert_vivit_flax_to_pytorch.py#L33) | Convert Flax ViViT checkpoints from the original repository to PyTorch. URL:
https://github.com/google-research/scenic/tree/main/scenic/projects/vivit; key declarations: download_checkpoint, get_vivit_config, prepare_video, transform_attention, transform_attention_bias, transform_attention_kernel, transform_attention_output_weight, transform_state_encoder_block **Declarations:** `download_checkpoint` (L33), `get_vivit_config` (L42), `prepare_video` (L59), `transform_attention` (L67), `transform_attention_bias` (L78), `transform_attention_kernel` (L82), `transform_attention_output_weight` (L86), `transform_state_encoder_block` (L90), `get_n_layers` (L130), `transform_state` (L134), `get_processor` (L167), `convert` (L189). |
| [`src/transformers/models/vivit/image_processing_vivit.py`#L50](../../../../OSS/transformers/src/transformers/models/vivit/image_processing_vivit.py#L50) | Image processor class for Vivit.; key declarations: make_batched, VivitImageProcessor **Declarations:** `make_batched` (L50), `VivitImageProcessor` (L63). |
| [`src/transformers/models/vivit/modeling_vivit.py`#L39](../../../../OSS/transformers/src/transformers/models/vivit/modeling_vivit.py#L39) | This class turns `pixel_values` of shape `(batch_size, num_frames, num_channels, height, width)` into the initial
`hidden_states` (tubelet embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a
; key declarations: VivitTubeletEmbeddings, VivitEmbeddings, eager_attention_forward, VivitAttention, VivitMLP, VivitLayer, VivitPooler, VivitPreTrainedModel **Declarations:** `VivitTubeletEmbeddings` (L39), `VivitEmbeddings` (L70), `eager_attention_forward` (L149), `VivitAttention` (L177), `VivitMLP` (L226), `VivitLayer` (L242), `VivitPooler` (L274), `VivitPreTrainedModel` (L290), `VivitModel` (L317), `VivitForVideoClassification` (L446). |
| [`src/transformers/models/vivit/modular_vivit.py`#L44](../../../../OSS/transformers/src/transformers/models/vivit/modular_vivit.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `VivitTubeletEmbeddings` (L44), `VivitEmbeddings` (L75), `VivitAttention` (L120), `VivitMLP` (L124), `VivitLayer` (L128), `VivitPooler` (L132), `VivitPreTrainedModel` (L137), `VivitModel` (L152), `VivitForVideoClassification` (L275). |
| [`src/transformers/models/vivit/video_processing_vivit.py`#L25](../../../../OSS/transformers/src/transformers/models/vivit/video_processing_vivit.py#L25) | Video processor class for Vivit.; key declarations: VivitVideoProcessor **Declarations:** `VivitVideoProcessor` (L25). |
| [`tests/models/vivit/__init__.py`](../../../../OSS/transformers/tests/models/vivit/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vivit/test_image_processing_vivit.py`#L35](../../../../OSS/transformers/tests/models/vivit/test_image_processing_vivit.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VivitImageProcessingTester` (L35), `VivitImageProcessingTest` (L66). |
| [`tests/models/vivit/test_modeling_vivit.py`#L46](../../../../OSS/transformers/tests/models/vivit/test_modeling_vivit.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VivitModelTester` (L46), `VivitModelTest` (L148), `prepare_video` (L312), `VivitModelIntegrationTest` (L322). |
| [`tests/models/vivit/test_video_processing_vivit.py`#L32](../../../../OSS/transformers/tests/models/vivit/test_video_processing_vivit.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VivitVideoProcessingTester` (L32), `VivitVideoProcessingTest` (L106). |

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
