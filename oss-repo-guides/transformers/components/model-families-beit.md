# Beit model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/beit.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/beit.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `BEiT` (L18), `Overview` (L24), `Usage tips` (L49), `Using Scaled Dot Product Attention (SDPA)` (L78), `Training` (L102), `Inference` (L108). |
| [`src/transformers/models/beit/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/beit/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/beit/configuration_beit.py`#L25](../../../../OSS/transformers/src/transformers/models/beit/configuration_beit.py#L25) | BEiT model configuration; key declarations: BeitConfig **Declarations:** `BeitConfig` (L25). |
| [`src/transformers/models/beit/convert_beit_unilm_to_pytorch.py`#L43](../../../../OSS/transformers/src/transformers/models/beit/convert_beit_unilm_to_pytorch.py#L43) | Convert BEiT checkpoints from the unilm repository.; key declarations: create_rename_keys, read_in_q_k_v, rename_key, prepare_img, convert_beit_checkpoint **Declarations:** `create_rename_keys` (L43), `read_in_q_k_v` (L115), `rename_key` (L157), `prepare_img` (L163), `convert_beit_checkpoint` (L171). |
| [`src/transformers/models/beit/image_processing_beit.py`#L38](../../../../OSS/transformers/src/transformers/models/beit/image_processing_beit.py#L38) | Image processor class for BEiT.; key declarations: BeitImageProcessorKwargs, BeitImageProcessor **Declarations:** `BeitImageProcessorKwargs` (L38), `BeitImageProcessor` (L50). |
| [`src/transformers/models/beit/image_processing_pil_beit.py`#L41](../../../../OSS/transformers/src/transformers/models/beit/image_processing_pil_beit.py#L41) | Image processor class for BEiT.; key declarations: BeitImageProcessorKwargs, BeitImageProcessorPil **Declarations:** `BeitImageProcessorKwargs` (L41), `BeitImageProcessorPil` (L53). |
| [`src/transformers/models/beit/modeling_beit.py`#L54](../../../../OSS/transformers/src/transformers/models/beit/modeling_beit.py#L54) | pooler_output (`torch.Tensor` of shape `(batch_size, hidden_size)`):
    Average of the last layer hidden states of the patch tokens (excluding the *[CLS]* token) if
    *config.use_mean_pooling* is set to True. If set t; key declarations: BeitModelOutputWithPooling, BeitPatchEmbeddings, BeitEmbeddings, BeitRelativePositionBias, eager_attention_forward, BeitAttention, BeitMLP, BeitDropPath **Declarations:** `BeitModelOutputWithPooling` (L54), `BeitPatchEmbeddings` (L63), `BeitEmbeddings` (L93), `BeitRelativePositionBias` (L179), `eager_attention_forward` (L268), `BeitAttention` (L296), `BeitMLP` (L344), `BeitDropPath` (L360), `BeitLayer` (L384), `BeitPreTrainedModel` (L448), `BeitModel` (L485), `BeitPooler` (L562) … 11 more top-level declarations. |
| [`src/transformers/models/beit/modular_beit.py`#L49](../../../../OSS/transformers/src/transformers/models/beit/modular_beit.py#L49) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `BeitModelOutputWithPooling` (L49), `BeitPatchEmbeddings` (L58), `BeitEmbeddings` (L62), `BeitRelativePositionBias` (L104), `BeitAttention` (L193), `BeitMLP` (L202), `BeitDropPath` (L206), `BeitLayer` (L210), `BeitPreTrainedModel` (L269), `BeitModel` (L293), `BeitPooler` (L370), `BeitForMaskedImageModeling` (L390) … 10 more top-level declarations. |
| [`tests/models/beit/__init__.py`](../../../../OSS/transformers/tests/models/beit/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/beit/test_image_processing_beit.py`#L33](../../../../OSS/transformers/tests/models/beit/test_image_processing_beit.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BeitImageProcessingTester` (L33), `BeitImageProcessingTest` (L66). |
| [`tests/models/beit/test_modeling_beit.py`#L61](../../../../OSS/transformers/tests/models/beit/test_modeling_beit.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BeitModelTester` (L61), `BeitModelTest` (L232), `prepare_img` (L383), `BeitModelIntegrationTest` (L390), `BeitBackboneTest` (L550). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
