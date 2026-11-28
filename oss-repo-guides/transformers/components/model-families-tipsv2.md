# Tipsv2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/tipsv2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/tipsv2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TIPSv2` (L18), `Overview` (L27), `[{'score': 0.999, 'label': 'a photo of a cat'}, {'score': 0.001, 'label': 'a photo of a dog'}, {'score': 0.0, 'label': 'a photo of a car'}]` (L61), `Most likely label: 'a photo of a cat' with probability: 0.975` (L90), `Most likely label: 'a photo of a cat' with probability: 0.975` (L127), `feature_maps is a tuple of tensors, one per requested stage` (L151). |
| [`src/transformers/models/tipsv2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/tipsv2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/tipsv2/configuration_tipsv2.py`#L30](../../../../OSS/transformers/src/transformers/models/tipsv2/configuration_tipsv2.py#L30) | layerscale_value (`float`, *optional*, defaults to `1.0`):
    Initial value to use for layer scale.
use_swiglu_ffn (`bool`, *optional*, defaults to `False`):
    Whether to use the SwiGLU feedforward neural network. Oth; key declarations: Tipsv2VisionConfig, Tipsv2TextConfig, Tipsv2Config **Declarations:** `Tipsv2VisionConfig` (L30), `Tipsv2TextConfig` (L92), `Tipsv2Config` (L141). |
| [`src/transformers/models/tipsv2/image_processing_tipsv2.py`#L27](../../../../OSS/transformers/src/transformers/models/tipsv2/image_processing_tipsv2.py#L27) | Python implementation/support module; key declarations: Tipsv2ImageProcessor **Declarations:** `Tipsv2ImageProcessor` (L27). |
| [`src/transformers/models/tipsv2/modeling_tipsv2.py`#L45](../../../../OSS/transformers/src/transformers/models/tipsv2/modeling_tipsv2.py#L45) | loss (`torch.Tensor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):
    Contrastive loss for image-text similarity.
logits_per_image (`torch.Tensor` of shape `(image_batch_size, text_batch_size)`):
; key declarations: Tipsv2Output, Tipsv2VisionPatchEmbeddings, Tipsv2VisionEmbeddings, Tipsv2VisionLayerScale, eager_attention_forward, Tipsv2VisionAttention, Tipsv2VisionMLP, Tipsv2VisionSwiGLUFFN **Declarations:** `Tipsv2Output` (L45), `Tipsv2VisionPatchEmbeddings` (L77), `Tipsv2VisionEmbeddings` (L108), `Tipsv2VisionLayerScale` (L203), `eager_attention_forward` (L212), `Tipsv2VisionAttention` (L240), `Tipsv2VisionMLP` (L289), `Tipsv2VisionSwiGLUFFN` (L306), `Tipsv2VisionDropPath` (L322), `Tipsv2VisionLayer` (L346), `Tipsv2VisionPreTrainedModel` (L382), `Tipsv2VisionEncoder` (L417) … 12 more top-level declarations. |
| [`src/transformers/models/tipsv2/modular_tipsv2.py`#L65](../../../../OSS/transformers/src/transformers/models/tipsv2/modular_tipsv2.py#L65) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Tipsv2Tokenizer` (L65), `Tipsv2ImageProcessor` (L139), `Tipsv2Processor` (L149), `Tipsv2VisionConfig` (L162), `Tipsv2TextConfig` (L199), `Tipsv2Config` (L245), `Tipsv2Output` (L295), `Tipsv2VisionEmbeddings` (L299), `Tipsv2VisionPreTrainedModel` (L355), `Tipsv2VisionEncoder` (L362), `Tipsv2VisionModel` (L366), `Tipsv2VisionBackbone` (L399) … 10 more top-level declarations. |
| [`src/transformers/models/tipsv2/processing_tipsv2.py`#L27](../../../../OSS/transformers/src/transformers/models/tipsv2/processing_tipsv2.py#L27) | Python implementation/support module; key declarations: Tipsv2Processor **Declarations:** `Tipsv2Processor` (L27). |
| [`src/transformers/models/tipsv2/tokenization_tipsv2.py`#L30](../../../../OSS/transformers/src/transformers/models/tipsv2/tokenization_tipsv2.py#L30) | Tipsv2 tokenizer backed by HuggingFace's *tokenizers* library, based on a BPE (SentencePiece) model.; key declarations: Tipsv2Tokenizer **Declarations:** `Tipsv2Tokenizer` (L30). |
| [`tests/models/tipsv2/__init__.py`#L1](../../../../OSS/transformers/tests/models/tipsv2/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/tipsv2/test_image_processing_tipsv2.py`#L22](../../../../OSS/transformers/tests/models/tipsv2/test_image_processing_tipsv2.py#L22) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Tipsv2ImageProcessingTester` (L22), `Tipsv2ImageProcessingTest` (L32). |
| [`tests/models/tipsv2/test_modeling_tipsv2.py`#L65](../../../../OSS/transformers/tests/models/tipsv2/test_modeling_tipsv2.py#L65) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Tipsv2VisionModelTester` (L65), `Tipsv2VisionModelTest` (L131), `Tipsv2VisionBackboneTest` (L210), `Tipsv2TextModelTester` (L222), `Tipsv2TextModelTest` (L287), `Tipsv2ModelTester` (L307), `Tipsv2ModelTest` (L370), `prepare_img` (L437), `Tipsv2ModelIntegrationTest` (L448). |
| [`tests/models/tipsv2/test_processing_tipsv2.py`#L26](../../../../OSS/transformers/tests/models/tipsv2/test_processing_tipsv2.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Tipsv2ProcessorTest` (L26). |
| [`tests/models/tipsv2/test_tokenization_tipsv2.py`#L24](../../../../OSS/transformers/tests/models/tipsv2/test_tokenization_tipsv2.py#L24) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Tipsv2TokenizationTest` (L24). |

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
