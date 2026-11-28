# Blip 2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/blip-2.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/blip-2.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `BLIP-2` (L24), `Overview` (L27), `Usage tips` (L46), `Resources` (L55), `Blip2Config` (L63), `Blip2VisionConfig` (L67). |
| [`src/transformers/models/blip_2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/blip_2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/blip_2/configuration_blip_2.py`#L29](../../../../OSS/transformers/src/transformers/models/blip_2/configuration_blip_2.py#L29) | BLIP-2 model configuration; key declarations: Blip2VisionConfig, Blip2QFormerConfig, Blip2Config **Declarations:** `Blip2VisionConfig` (L29), `Blip2QFormerConfig` (L64), `Blip2Config` (L107). |
| [`src/transformers/models/blip_2/convert_blip_2_original_to_pytorch.py`#L49](../../../../OSS/transformers/src/transformers/models/blip_2/convert_blip_2_original_to_pytorch.py#L49) | Convert BLIP-2 checkpoints from the original repository.

URL: https://github.com/salesforce/LAVIS/tree/main/projects/blip2; key declarations: load_demo_image, create_rename_keys, rename_key, read_in_q_v_bias, get_blip2_config, convert_blip2_checkpoint **Declarations:** `load_demo_image` (L49), `create_rename_keys` (L58), `rename_key` (L98), `read_in_q_v_bias` (L103), `get_blip2_config` (L114), `convert_blip2_checkpoint` (L145). |
| [`src/transformers/models/blip_2/modeling_blip_2.py`#L60](../../../../OSS/transformers/src/transformers/models/blip_2/modeling_blip_2.py#L60) | PyTorch BLIP-2 model.; key declarations: BaseModelOutputWithVisionQformerOutputs, Blip2ForConditionalGenerationModelOutput, Blip2ImageTextMatchingModelOutput, Blip2TextModelOutput, Blip2VisionModelOutput, Blip2VisionEmbeddings, eager_attention_forward, Blip2Attention **Declarations:** `BaseModelOutputWithVisionQformerOutputs` (L60), `Blip2ForConditionalGenerationModelOutput` (L78), `Blip2ImageTextMatchingModelOutput` (L109), `Blip2TextModelOutput` (L151), `Blip2VisionModelOutput` (L170), `Blip2VisionEmbeddings` (L183), `eager_attention_forward` (L258), `Blip2Attention` (L281), `Blip2MLP` (L356), `Blip2EncoderLayer` (L372), `Blip2PreTrainedModel` (L405), `Blip2Encoder` (L446) … 12 more top-level declarations. |
| [`src/transformers/models/blip_2/processing_blip_2.py`#L30](../../../../OSS/transformers/src/transformers/models/blip_2/processing_blip_2.py#L30) | Processor class for BLIP-2.; key declarations: Blip2Processor **Declarations:** `Blip2Processor` (L30). |
| [`tests/models/blip_2/__init__.py`](../../../../OSS/transformers/tests/models/blip_2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/blip_2/test_modeling_blip_2.py`#L71](../../../../OSS/transformers/tests/models/blip_2/test_modeling_blip_2.py#L71) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_prepare_qformer_config_headdim` (L71), `Blip2VisionModelTester` (L77), `Blip2VisionModelTest` (L158), `Blip2QFormerModelTester` (L228), `Blip2TextModelDecoderOnlyTester` (L307), `Blip2ForConditionalGenerationDecoderOnlyModelTester` (L385), `Blip2ForConditionalGenerationDecoderOnlyTest` (L462), `Blip2TextModelTester` (L621), `Blip2ModelTester` (L734), `Blip2ModelTest` (L825), `Blip2TextModelWithProjectionTester` (L1061), `Blip2TextModelWithProjectionTest` (L1135) … 6 more top-level declarations. |
| [`tests/models/blip_2/test_processing_blip_2.py`#L27](../../../../OSS/transformers/tests/models/blip_2/test_processing_blip_2.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Blip2ProcessorTest` (L27). |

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
