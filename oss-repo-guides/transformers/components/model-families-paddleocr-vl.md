# Paddleocr Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/paddleocr_vl.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/paddleocr_vl.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PaddleOCR-VL` (L18), `Overview` (L25), `**Core Features**` (L37), `**Model Architecture**` (L45), `Usage` (L51), `Usage tips` (L53). |
| [`src/transformers/models/paddleocr_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/paddleocr_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/paddleocr_vl/configuration_paddleocr_vl.py`#L37](../../../../OSS/transformers/src/transformers/models/paddleocr_vl/configuration_paddleocr_vl.py#L37) | Example:

```python
>>> from transformers import PaddleOCRVisionConfig, PaddleOCRVisionModel

>>> # Initializing a PaddleOCRVisionConfig with PaddlePaddle/PaddleOCR-VL style configuration
>>> configuration = PaddleOCRVis; key declarations: PaddleOCRVisionConfig, PaddleOCRTextConfig, PaddleOCRVLConfig **Declarations:** `PaddleOCRVisionConfig` (L37), `PaddleOCRTextConfig` (L75), `PaddleOCRVLConfig` (L142). |
| [`src/transformers/models/paddleocr_vl/image_processing_paddleocr_vl.py`#L41](../../../../OSS/transformers/src/transformers/models/paddleocr_vl/image_processing_paddleocr_vl.py#L41) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: PaddleOCRVLImageProcessorKwargs, smart_resize, PaddleOCRVLImageProcessor **Declarations:** `PaddleOCRVLImageProcessorKwargs` (L41), `smart_resize` (L62), `PaddleOCRVLImageProcessor` (L95). |
| [`src/transformers/models/paddleocr_vl/image_processing_pil_paddleocr_vl.py`#L39](../../../../OSS/transformers/src/transformers/models/paddleocr_vl/image_processing_pil_paddleocr_vl.py#L39) | patch_size (`int`, *optional*, defaults to 14):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 1):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: PaddleOCRVLImageProcessorKwargs, smart_resize, PaddleOCRVLImageProcessorPil **Declarations:** `PaddleOCRVLImageProcessorKwargs` (L39), `smart_resize` (L60), `PaddleOCRVLImageProcessorPil` (L93). |
| [`src/transformers/models/paddleocr_vl/modeling_paddleocr_vl.py`#L70](../../../../OSS/transformers/src/transformers/models/paddleocr_vl/modeling_paddleocr_vl.py#L70) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: PaddleOCRProjector, PaddleOCRVisionRotaryEmbedding, PaddleOCRRotaryEmbedding, PaddleOCRMLP, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb **Declarations:** `PaddleOCRProjector` (L70), `PaddleOCRVisionRotaryEmbedding` (L106), `PaddleOCRRotaryEmbedding` (L166), `PaddleOCRMLP` (L224), `repeat_kv` (L241), `eager_attention_forward` (L253), `rotate_half` (L278), `apply_rotary_pos_emb` (L286), `PaddleOCRAttention` (L312), `PaddleOCRRMSNorm` (L395), `PaddleOCRDecoderLayer` (L415), `PaddleOCRVLPreTrainedModel` (L460) … 11 more top-level declarations. |
| [`src/transformers/models/paddleocr_vl/modular_paddleocr_vl.py`#L94](../../../../OSS/transformers/src/transformers/models/paddleocr_vl/modular_paddleocr_vl.py#L94) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `smart_resize` (L94), `PaddleOCRVLImageProcessorKwargs` (L126), `PaddleOCRVLImageProcessorPil` (L141), `PaddleOCRVLImageProcessor` (L183), `PaddleOCRVLProcessor` (L223), `PaddleOCRVisionConfig` (L283), `PaddleOCRTextConfig` (L318), `PaddleOCRVLConfig` (L324), `PaddleOCRProjector` (L353), `PaddleOCRVisionRotaryEmbedding` (L389), `PaddleOCRRotaryEmbedding` (L393), `PaddleOCRMLP` (L397) … 12 more top-level declarations. |
| [`src/transformers/models/paddleocr_vl/processing_paddleocr_vl.py`#L30](../../../../OSS/transformers/src/transformers/models/paddleocr_vl/processing_paddleocr_vl.py#L30) | [`PaddleOCRVLProcessor`] offers all the functionalities of [`PaddleOCRVLImageProcessor`] and [`LLamaTokenizerFast`]. See the
[`~PaddleOCRVLProcessor.__call__`] and [`~PaddleOCRVLProcessor.decode`] for more information.
A; key declarations: PaddleOCRVLProcessor **Declarations:** `PaddleOCRVLProcessor` (L30). |
| [`tests/models/paddleocr_vl/__init__.py`](../../../../OSS/transformers/tests/models/paddleocr_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/paddleocr_vl/test_image_processing_paddleocr_vl.py`#L36](../../../../OSS/transformers/tests/models/paddleocr_vl/test_image_processing_paddleocr_vl.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PaddleOCRVLImageProcessingTester` (L36), `PaddleOCRVLImageProcessingTest` (L88). |
| [`tests/models/paddleocr_vl/test_modeling_paddleocr_vl.py`#L55](../../../../OSS/transformers/tests/models/paddleocr_vl/test_modeling_paddleocr_vl.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PaddleOCRVLVisionText2TextModelTester` (L55), `PaddleOCRVLModelTest` (L171), `PaddleOCRVLIntegrationTest` (L314). |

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
