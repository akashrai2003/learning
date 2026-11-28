# Sam Hq model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/sam_hq.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/sam_hq.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SAM-HQ` (L18), `Overview` (L20), `Resources` (L109), `SamHQConfig` (L116), `SamHQVisionConfig` (L120), `SamHQMaskDecoderConfig` (L124). |
| [`src/transformers/models/sam_hq/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/sam_hq/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/sam_hq/configuration_sam_hq.py`#L29](../../../../OSS/transformers/src/transformers/models/sam_hq/configuration_sam_hq.py#L29) | mask_input_channels (`int`, *optional*, defaults to 16):
    The number of channels to be fed to the `MaskDecoder` module.
num_point_embeddings (`int`, *optional*, defaults to 4):
    The number of point embeddings to be; key declarations: SamHQPromptEncoderConfig, SamHQVisionConfig, SamHQMaskDecoderConfig, SamHQConfig **Declarations:** `SamHQPromptEncoderConfig` (L29), `SamHQVisionConfig` (L55), `SamHQMaskDecoderConfig` (L120), `SamHQConfig` (L155). |
| [`src/transformers/models/sam_hq/convert_samhq_to_hf.py`#L34](../../../../OSS/transformers/src/transformers/models/sam_hq/convert_samhq_to_hf.py#L34) | Convert SAM-HQ checkpoints from the original repository.

URL: https://github.com/SysCV/sam-hq; key declarations: get_config, replace_keys, convert_sam_hq_checkpoint **Declarations:** `get_config` (L34), `replace_keys` (L119), `convert_sam_hq_checkpoint` (L158). |
| [`src/transformers/models/sam_hq/modeling_sam_hq.py`#L52](../../../../OSS/transformers/src/transformers/models/sam_hq/modeling_sam_hq.py#L52) | image_embeds (`torch.Tensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized with `with_projection=True`):
    The image embeddings obtained by applying the projection layer to the poole; key declarations: SamHQVisionEncoderOutput, SamHQMMaskDecoderOutputs, SamHQImageSegmentationOutput, SamHQVisionAttention, SamHQMLPBlock, SamHQVisionSdpaAttention, SamHQVisionLayer, SamHQPositionalEmbedding **Declarations:** `SamHQVisionEncoderOutput` (L52), `SamHQMMaskDecoderOutputs` (L71), `SamHQImageSegmentationOutput` (L93), `SamHQVisionAttention` (L125), `SamHQMLPBlock` (L258), `SamHQVisionSdpaAttention` (L272), `SamHQVisionLayer` (L329), `SamHQPositionalEmbedding` (L413), `SamHQPreTrainedModel` (L437), `SamHQPatchEmbeddings` (L459), `SamHQVisionNeck` (L494), `SamHQVisionEncoder` (L514) … 11 more top-level declarations. |
| [`src/transformers/models/sam_hq/modular_sam_hq.py`#L46](../../../../OSS/transformers/src/transformers/models/sam_hq/modular_sam_hq.py#L46) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SamHQPromptEncoderConfig` (L46), `SamHQVisionConfig` (L52), `SamHQMaskDecoderConfig` (L58), `SamHQConfig` (L79), `SamHQVisionEncoderOutput` (L88), `SamHQMMaskDecoderOutputs` (L102), `SamHQImageSegmentationOutput` (L118), `SamHQVisionAttention` (L122), `SamHQVisionLayer` (L126), `SamHQPreTrainedModel` (L130), `SamHQVisionEncoder` (L134), `SamHQLayerNorm` (L169) … 5 more top-level declarations. |
| [`src/transformers/models/sam_hq/processing_sam_hq.py`#L38](../../../../OSS/transformers/src/transformers/models/sam_hq/processing_sam_hq.py#L38) | Processor class for SAMHQ.; key declarations: DeprecatedSamHQImagesKwargs, SamHQProcessorKwargs, SamHQProcessor **Declarations:** `DeprecatedSamHQImagesKwargs` (L38), `SamHQProcessorKwargs` (L81), `SamHQProcessor` (L94). |
| [`tests/models/sam_hq/__init__.py`](../../../../OSS/transformers/tests/models/sam_hq/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/sam_hq/test_modeling_sam_hq.py`#L45](../../../../OSS/transformers/tests/models/sam_hq/test_modeling_sam_hq.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SamHQVisionModelTester` (L45), `SamHQVisionModelTest` (L159), `SamHQPromptEncoderTester` (L242), `SamHQMaskDecoderTester` (L278), `SamHQModelTester` (L331), `SamHQModelTest` (L514), `prepare_image` (L765), `prepare_dog_img` (L771), `SamHQModelIntegrationTest` (L778). |
| [`tests/models/sam_hq/test_processing_sam_hq.py`#L35](../../../../OSS/transformers/tests/models/sam_hq/test_processing_sam_hq.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SamHQProcessorTest` (L35). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
