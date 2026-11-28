# Instructblipvideo model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/instructblipvideo.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/instructblipvideo.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `InstructBlipVideo` (L21), `Overview` (L24), `Usage tips` (L41), `InstructBlipVideoConfig` (L49), `InstructBlipVideoVisionConfig` (L53), `InstructBlipVideoQFormerConfig` (L57). |
| [`src/transformers/models/instructblipvideo/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/instructblipvideo/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/instructblipvideo/configuration_instructblipvideo.py`#L32](../../../../OSS/transformers/src/transformers/models/instructblipvideo/configuration_instructblipvideo.py#L32) | Example:

```python
>>> from transformers import InstructBlipVideoVisionConfig, InstructBlipVideoVisionModel

>>> # Initializing a InstructBlipVideoVisionConfig with Salesforce/instructblip-flan-t5-xl style configuration; key declarations: InstructBlipVideoVisionConfig, InstructBlipVideoQFormerConfig, InstructBlipVideoConfig **Declarations:** `InstructBlipVideoVisionConfig` (L32), `InstructBlipVideoQFormerConfig` (L67), `InstructBlipVideoConfig` (L109). |
| [`src/transformers/models/instructblipvideo/convert_instructblipvideo_original_to_pytorch.py`#L49](../../../../OSS/transformers/src/transformers/models/instructblipvideo/convert_instructblipvideo_original_to_pytorch.py#L49) | Convert InstructBlipVideo checkpoints from the original repository.

URL: https://github.com/salesforce/LAVIS/tree/main/projects/instructblipvideo; key declarations: load_demo_image, create_rename_keys, rename_key, read_in_q_v_bias, get_blip2_config, convert_blip2_checkpoint **Declarations:** `load_demo_image` (L49), `create_rename_keys` (L58), `rename_key` (L91), `read_in_q_v_bias` (L96), `get_blip2_config` (L107), `convert_blip2_checkpoint` (L134). |
| [`src/transformers/models/instructblipvideo/modeling_instructblipvideo.py`#L59](../../../../OSS/transformers/src/transformers/models/instructblipvideo/modeling_instructblipvideo.py#L59) | Construct the embeddings from word and position embeddings.; key declarations: InstructBlipVideoVisionEmbeddings, InstructBlipVideoQFormerEmbeddings, InstructBlipVideoPreTrainedModel, eager_attention_forward, InstructBlipVideoAttention, InstructBlipVideoMLP, InstructBlipVideoEncoderLayer, InstructBlipVideoEncoder **Declarations:** `InstructBlipVideoVisionEmbeddings` (L59), `InstructBlipVideoQFormerEmbeddings` (L133), `InstructBlipVideoPreTrainedModel` (L182), `eager_attention_forward` (L217), `InstructBlipVideoAttention` (L240), `InstructBlipVideoMLP` (L314), `InstructBlipVideoEncoderLayer` (L329), `InstructBlipVideoEncoder` (L361), `InstructBlipVideoVisionModel` (L393), `InstructBlipVideoQFormerMultiHeadAttention` (L447), `InstructBlipVideoQFormerSelfOutput` (L519), `InstructBlipVideoQFormerAttention` (L533) … 9 more top-level declarations. |
| [`src/transformers/models/instructblipvideo/modular_instructblipvideo.py`#L42](../../../../OSS/transformers/src/transformers/models/instructblipvideo/modular_instructblipvideo.py#L42) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `InstructBlipVideoVisionConfig` (L42), `InstructBlipVideoQFormerConfig` (L62), `InstructBlipVideoConfig` (L86), `InstructBlipVideoPreTrainedModel` (L128), `InstructBlipVideoVisionModel` (L132), `InstructBlipVideoQFormerModel` (L136), `InstructBlipVideoForConditionalGenerationModelOutput` (L140), `InstructBlipVideoModel` (L144), `InstructBlipVideoForConditionalGeneration` (L241). |
| [`src/transformers/models/instructblipvideo/processing_instructblipvideo.py`#L35](../../../../OSS/transformers/src/transformers/models/instructblipvideo/processing_instructblipvideo.py#L35) | Processor class for InstructBLIP. Largely copy of Blip2Processor with addition of a tokenizer for the Q-Former.; key declarations: InstructBlipVideoProcessor **Declarations:** `InstructBlipVideoProcessor` (L35). |
| [`src/transformers/models/instructblipvideo/video_processing_instructblipvideo.py`#L30](../../../../OSS/transformers/src/transformers/models/instructblipvideo/video_processing_instructblipvideo.py#L30) | Video processor class for InstructBLIPVideo; key declarations: InstructBlipVideoVideoProcessor **Declarations:** `InstructBlipVideoVideoProcessor` (L30). |
| [`tests/models/instructblipvideo/__init__.py`](../../../../OSS/transformers/tests/models/instructblipvideo/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/instructblipvideo/test_modeling_instructblipvideo.py`#L67](../../../../OSS/transformers/tests/models/instructblipvideo/test_modeling_instructblipvideo.py#L67) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_prepare_qformer_config_headdim` (L67), `InstructBlipVideoVisionModelTester` (L73), `InstructBlipVideoVisionModelTest` (L160), `InstructBlipVideoQFormerModelTester` (L236), `InstructBlipVideoTextModelDecoderOnlyTester` (L314), `InstructBlipVideoForConditionalGenerationDecoderOnlyModelTester` (L392), `InstructBlipVideoForConditionalGenerationDecoderOnlyTest` (L488), `prepare_video` (L804), `InstructBlipVideoModelIntegrationTest` (L817). |
| [`tests/models/instructblipvideo/test_processing_instructblipvideo.py`#L28](../../../../OSS/transformers/tests/models/instructblipvideo/test_processing_instructblipvideo.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InstructBlipVideoProcessorTest` (L28). |
| [`tests/models/instructblipvideo/test_video_processing_instructblipvideo.py`#L29](../../../../OSS/transformers/tests/models/instructblipvideo/test_video_processing_instructblipvideo.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InstructBlipVideoVideoProcessingTester` (L29), `InstructBlipVideoProcessingTest` (L89). |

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
