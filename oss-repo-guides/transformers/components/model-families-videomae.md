# Videomae model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/videomae.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/videomae.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VideoMAE` (L18), `Overview` (L25), `Using Scaled Dot Product Attention (SDPA)` (L42), `Resources` (L72), `VideoMAEConfig` (L85), `VideoMAEImageProcessor` (L89). |
| [`src/transformers/models/videomae/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/videomae/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/videomae/configuration_videomae.py`#L24](../../../../OSS/transformers/src/transformers/models/videomae/configuration_videomae.py#L24) | VideoMAE model configuration; key declarations: VideoMAEConfig **Declarations:** `VideoMAEConfig` (L24). |
| [`src/transformers/models/videomae/convert_videomae_to_pytorch.py`#L32](../../../../OSS/transformers/src/transformers/models/videomae/convert_videomae_to_pytorch.py#L32) | Convert VideoMAE checkpoints from the original repository: https://github.com/MCG-NJU/VideoMAE; key declarations: get_videomae_config, set_architecture_configs, rename_key, convert_state_dict, prepare_video, convert_videomae_checkpoint **Declarations:** `get_videomae_config` (L32), `set_architecture_configs` (L58), `rename_key` (L90), `convert_state_dict` (L137), `prepare_video` (L170), `convert_videomae_checkpoint` (L178). |
| [`src/transformers/models/videomae/image_processing_pil_videomae.py`#L33](../../../../OSS/transformers/src/transformers/models/videomae/image_processing_pil_videomae.py#L33) | PIL image processor class for VideoMAE.; key declarations: VideoMAEImageProcessorPil **Declarations:** `VideoMAEImageProcessorPil` (L33). |
| [`src/transformers/models/videomae/image_processing_videomae.py`#L35](../../../../OSS/transformers/src/transformers/models/videomae/image_processing_videomae.py#L35) | Image processor class for VideoMAE.; key declarations: VideoMAEImageProcessor **Declarations:** `VideoMAEImageProcessor` (L35). |
| [`src/transformers/models/videomae/modeling_videomae.py`#L47](../../../../OSS/transformers/src/transformers/models/videomae/modeling_videomae.py#L47) | PyTorch VideoMAE (masked autoencoder) model.; key declarations: VideoMAEDecoderOutput, VideoMAEForPreTrainingOutput, get_sinusoid_encoding_table, VideoMAEEmbeddings, VideoMAEPatchEmbeddings, eager_attention_forward, VideoMAESelfAttention, VideoMAESelfOutput **Declarations:** `VideoMAEDecoderOutput` (L47), `VideoMAEForPreTrainingOutput` (L64), `get_sinusoid_encoding_table` (L80), `VideoMAEEmbeddings` (L94), `VideoMAEPatchEmbeddings` (L127), `eager_attention_forward` (L181), `VideoMAESelfAttention` (L209), `VideoMAESelfOutput` (L261), `VideoMAEAttention` (L279), `VideoMAEIntermediate` (L296), `VideoMAEOutput` (L312), `VideoMAELayer` (L326) … 6 more top-level declarations. |
| [`src/transformers/models/videomae/video_processing_videomae.py`#L25](../../../../OSS/transformers/src/transformers/models/videomae/video_processing_videomae.py#L25) | Video processor class for VideoMAE.; key declarations: VideoMAEVideoProcessor **Declarations:** `VideoMAEVideoProcessor` (L25). |
| [`tests/models/videomae/__init__.py`](../../../../OSS/transformers/tests/models/videomae/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/videomae/test_image_processing_videomae.py`#L33](../../../../OSS/transformers/tests/models/videomae/test_image_processing_videomae.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoMAEImageProcessingTester` (L33), `VideoMAEImageProcessingTest` (L62). |
| [`tests/models/videomae/test_modeling_videomae.py`#L61](../../../../OSS/transformers/tests/models/videomae/test_modeling_videomae.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoMAEModelTester` (L61), `VideoMAEModelTest` (L168), `prepare_video` (L397), `VideoMAEModelIntegrationTest` (L407). |
| [`tests/models/videomae/test_video_processing_videomae.py`#L32](../../../../OSS/transformers/tests/models/videomae/test_video_processing_videomae.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoMAEVideoProcessingTester` (L32), `VideoMAEVideoProcessingTest` (L108). |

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
