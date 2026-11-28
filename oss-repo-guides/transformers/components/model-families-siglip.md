# Siglip model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/siglip.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/siglip.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SigLIP` (L25), `Notes` (L113), `SiglipConfig` (L132), `SiglipTextConfig` (L136), `SiglipVisionConfig` (L140), `SiglipTokenizer` (L144). |
| [`src/transformers/models/siglip/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/siglip/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/siglip/configuration_siglip.py`#L27](../../../../OSS/transformers/src/transformers/models/siglip/configuration_siglip.py#L27) | Siglip model configuration; key declarations: SiglipTextConfig, SiglipVisionConfig, SiglipConfig **Declarations:** `SiglipTextConfig` (L27), `SiglipVisionConfig` (L70), `SiglipConfig` (L108). |
| [`src/transformers/models/siglip/convert_siglip_to_hf.py`#L113](../../../../OSS/transformers/src/transformers/models/siglip/convert_siglip_to_hf.py#L113) | Convert SigLIP checkpoints from the original repository.

URL: https://github.com/google-research/big_vision/tree/main; key declarations: get_image_size_from_model_name, get_patch_size_from_model_name, get_vocab_size_from_model_name, get_vocab_file_from_model_name, get_text_and_vision_vit_variants, get_siglip_config, get_tokenizer, get_image_processor **Declarations:** `get_image_size_from_model_name` (L113), `get_patch_size_from_model_name` (L121), `get_vocab_size_from_model_name` (L126), `get_vocab_file_from_model_name` (L136), `get_text_and_vision_vit_variants` (L146), `get_siglip_config` (L157), `get_tokenizer` (L177), `get_image_processor` (L196), `split_encoderblock_layers` (L211), `create_rename_keys` (L229), `rename_key` (L306), `read_in_q_k_v_head` (L330) … 3 more top-level declarations. |
| [`src/transformers/models/siglip/image_processing_pil_siglip.py`#L26](../../../../OSS/transformers/src/transformers/models/siglip/image_processing_pil_siglip.py#L26) | Image processor class for SigLIP.; key declarations: SiglipImageProcessorPil **Declarations:** `SiglipImageProcessorPil` (L26). |
| [`src/transformers/models/siglip/image_processing_siglip.py`#L26](../../../../OSS/transformers/src/transformers/models/siglip/image_processing_siglip.py#L26) | Image processor class for SigLIP.; key declarations: SiglipImageProcessor **Declarations:** `SiglipImageProcessor` (L26). |
| [`src/transformers/models/siglip/modeling_siglip.py`#L50](../../../../OSS/transformers/src/transformers/models/siglip/modeling_siglip.py#L50) | Generated/copy-linked implementation from `transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Siglip`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Siglip`. **Declarations:** `SiglipVisionModelOutput` (L50), `SiglipTextModelOutput` (L69), `SiglipOutput` (L84), `SiglipVisionEmbeddings` (L116), `SiglipTextEmbeddings` (L189), `eager_attention_forward` (L227), `SiglipAttention` (L250), `SiglipMLP` (L310), `SiglipEncoderLayer` (L325), `SiglipPreTrainedModel` (L360), `SiglipEncoder` (L431), `SiglipTextModel` (L470) … 4 more top-level declarations. |
| [`src/transformers/models/siglip/processing_siglip.py`#L23](../../../../OSS/transformers/src/transformers/models/siglip/processing_siglip.py#L23) | Image/Text processor class for SigLIP.; key declarations: SiglipProcessor **Declarations:** `SiglipProcessor` (L23). |
| [`src/transformers/models/siglip/tokenization_siglip.py`#L44](../../../../OSS/transformers/src/transformers/models/siglip/tokenization_siglip.py#L44) | Tokenization class for SigLIP model.; key declarations: SiglipTokenizer **Declarations:** `SiglipTokenizer` (L44). |
| [`tests/models/siglip/__init__.py`](../../../../OSS/transformers/tests/models/siglip/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/siglip/test_image_processing_siglip.py`#L23](../../../../OSS/transformers/tests/models/siglip/test_image_processing_siglip.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SiglipImageProcessingTester` (L23), `SiglipImageProcessingTest` (L33). |
| [`tests/models/siglip/test_modeling_siglip.py`#L61](../../../../OSS/transformers/tests/models/siglip/test_modeling_siglip.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SiglipModelTesterMixin` (L61), `SiglipVisionModelTester` (L91), `SiglipVisionModelTest` (L166), `SiglipTextModelTester` (L254), `SiglipTextModelTest` (L331), `SiglipModelTester` (L380), `SiglipModelTest` (L444), `SiglipForImageClassificationModelTester` (L537), `SiglipForImageClassificationModelTest` (L560), `prepare_img` (L601), `SiglipModelIntegrationTest` (L609). |
| [`tests/models/siglip/test_tokenization_siglip.py`#L29](../../../../OSS/transformers/tests/models/siglip/test_tokenization_siglip.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SiglipTokenizationTest` (L29), `CommonSpmIntegrationTests` (L282). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
