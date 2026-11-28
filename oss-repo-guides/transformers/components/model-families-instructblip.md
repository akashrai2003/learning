# Instructblip model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/instructblip.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/instructblip.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `InstructBLIP` (L21), `Overview` (L24), `Usage tips` (L41), `InstructBlipConfig` (L49), `InstructBlipVisionConfig` (L53), `InstructBlipQFormerConfig` (L57). |
| [`src/transformers/models/instructblip/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/instructblip/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/instructblip/configuration_instructblip.py`#L29](../../../../OSS/transformers/src/transformers/models/instructblip/configuration_instructblip.py#L29) | InstructBLIP model configuration; key declarations: InstructBlipVisionConfig, InstructBlipQFormerConfig, InstructBlipConfig **Declarations:** `InstructBlipVisionConfig` (L29), `InstructBlipQFormerConfig` (L64), `InstructBlipConfig` (L106). |
| [`src/transformers/models/instructblip/convert_instructblip_original_to_pytorch.py`#L49](../../../../OSS/transformers/src/transformers/models/instructblip/convert_instructblip_original_to_pytorch.py#L49) | Convert InstructBLIP checkpoints from the original repository.

URL: https://github.com/salesforce/LAVIS/tree/main/projects/instructblip; key declarations: load_demo_image, create_rename_keys, rename_key, read_in_q_v_bias, get_blip2_config, convert_blip2_checkpoint **Declarations:** `load_demo_image` (L49), `create_rename_keys` (L58), `rename_key` (L91), `read_in_q_v_bias` (L96), `get_blip2_config` (L107), `convert_blip2_checkpoint` (L132). |
| [`src/transformers/models/instructblip/modeling_instructblip.py`#L52](../../../../OSS/transformers/src/transformers/models/instructblip/modeling_instructblip.py#L52) | Generated/copy-linked implementation from `transformers.models.blip_2.modeling_blip_2.Blip2ForConditionalGenerationModelOutput with Blip2->InstructBlip`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.blip_2.modeling_blip_2.Blip2ForConditionalGenerationModelOutput with Blip2->InstructBlip`. **Declarations:** `BaseModelOutputWithVisionQformerOutputs` (L52), `InstructBlipForConditionalGenerationModelOutput` (L71), `InstructBlipVisionEmbeddings` (L101), `eager_attention_forward` (L176), `InstructBlipAttention` (L200), `InstructBlipMLP` (L275), `InstructBlipEncoderLayer` (L291), `InstructBlipPreTrainedModel` (L324), `InstructBlipEncoder` (L359), `InstructBlipVisionModel` (L391), `InstructBlipQFormerMultiHeadAttention` (L445), `InstructBlipQFormerSelfOutput` (L518) … 9 more top-level declarations. |
| [`src/transformers/models/instructblip/processing_instructblip.py`#L30](../../../../OSS/transformers/src/transformers/models/instructblip/processing_instructblip.py#L30) | Processor class for InstructBLIP. Largely copy of Blip2Processor with addition of a tokenizer for the Q-Former.; key declarations: InstructBlipProcessor **Declarations:** `InstructBlipProcessor` (L30). |
| [`tests/models/instructblip/__init__.py`](../../../../OSS/transformers/tests/models/instructblip/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/instructblip/test_modeling_instructblip.py`#L69](../../../../OSS/transformers/tests/models/instructblip/test_modeling_instructblip.py#L69) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_prepare_qformer_config_headdim` (L69), `InstructBlipVisionModelTester` (L75), `InstructBlipVisionModelTest` (L156), `InstructBlipQFormerModelTester` (L230), `InstructBlipTextModelDecoderOnlyTester` (L308), `InstructBlipForConditionalGenerationDecoderOnlyModelTester` (L386), `InstructBlipForConditionalGenerationDecoderOnlyTest` (L473), `prepare_img` (L785), `InstructBlipModelIntegrationTest` (L794). |
| [`tests/models/instructblip/test_processing_instructblip.py`#L29](../../../../OSS/transformers/tests/models/instructblip/test_processing_instructblip.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `InstructBlipProcessorTest` (L29). |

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
