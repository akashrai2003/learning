# Step3P7 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/step3p7.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/step3p7.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Step3p7 (Step-3.7-Flash)` (L21), `Overview` (L23), `Architecture` (L27), `Usage example` (L37), `Step3p7Config` (L66), `Step3p7VisionConfig` (L70). |
| [`src/transformers/models/step3p7/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/step3p7/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/step3p7/configuration_step3p7.py`#L30](../../../../OSS/transformers/src/transformers/models/step3p7/configuration_step3p7.py#L30) | Example:

```python
>>> from transformers import Step3p7VisionConfig, Step3p7VisionModel

>>> # Initializing a Step3p7VisionConfig with google/step3p7-base-patch16-224 style configuration
>>> configuration = Step3p7Visio; key declarations: Step3p7VisionConfig, Step3p7TextConfig, Step3p7Config **Declarations:** `Step3p7VisionConfig` (L30), `Step3p7TextConfig` (L79), `Step3p7Config` (L311). |
| [`src/transformers/models/step3p7/image_processing_step3p7.py`#L32](../../../../OSS/transformers/src/transformers/models/step3p7/image_processing_step3p7.py#L32) | patch_size (`int`, *optional*, defaults to 504):
    Target size (height = width) for each local patch crop.
max_image_size (`int`, *optional*, defaults to 3024):
    Images larger than this (on their longest side) are s; key declarations: Step3p7ImageProcessorKwargs, Step3p7ImageProcessor **Declarations:** `Step3p7ImageProcessorKwargs` (L32), `Step3p7ImageProcessor` (L46). |
| [`src/transformers/models/step3p7/modeling_step3p7.py`#L56](../../../../OSS/transformers/src/transformers/models/step3p7/modeling_step3p7.py#L56) | Simple axial 2D rope with same freqs used for H and W grids. The freqs are
pre-computed using `head-dim//4` which is later used to concat H and W positions.
The final angles rotate over the whole head dim, no partial rot; key declarations: Step3p7VisionRotaryEmbedding, Step3p7VisionMLP, eager_attention_forward, rotate_half, repeat_kv, apply_rotary_pos_emb_vision, Step3p7VisionAttention, Step3p7VisionEncoderLayer **Declarations:** `Step3p7VisionRotaryEmbedding` (L56), `Step3p7VisionMLP` (L115), `eager_attention_forward` (L130), `rotate_half` (L155), `repeat_kv` (L162), `apply_rotary_pos_emb_vision` (L174), `Step3p7VisionAttention` (L188), `Step3p7VisionEncoderLayer` (L242), `Step3p7VisionEmbeddings` (L279), `Step3p7PreTrainedModel` (L341), `Step3p7VisionModel` (L383), `Step3p7RotaryEmbedding` (L433) … 12 more top-level declarations. |
| [`src/transformers/models/step3p7/modular_step3p7.py`#L88](../../../../OSS/transformers/src/transformers/models/step3p7/modular_step3p7.py#L88) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Step3p7VisionConfig` (L88), `Step3p7TextConfig` (L136), `Step3p7Config` (L330), `Step3p7ImageProcessorKwargs` (L351), `Step3p7ImageProcessor` (L365), `Step3p7VisionRotaryEmbedding` (L598), `Step3p7VisionMLP` (L607), `Step3p7VisionAttention` (L611), `Step3p7VisionEncoderLayer` (L650), `Step3p7VisionEmbeddings` (L687), `Step3p7PreTrainedModel` (L720), `Step3p7VisionModel` (L762) … 12 more top-level declarations. |
| [`src/transformers/models/step3p7/processing_step3p7.py`#L26](../../../../OSS/transformers/src/transformers/models/step3p7/processing_step3p7.py#L26) | Processor for Step-3.7-Flash.

Uses :class:`ProcessorMixin.__call__` for the standard image-token expansion
flow: the image processor splits each image into global + local patch crops,
then :meth:`replace_image_token` bu; key declarations: Step3p7Processor **Declarations:** `Step3p7Processor` (L26). |
| [`tests/models/step3p7/__init__.py`](../../../../OSS/transformers/tests/models/step3p7/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/step3p7/test_image_processing_step3p7.py`#L28](../../../../OSS/transformers/tests/models/step3p7/test_image_processing_step3p7.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Step3p7ImageProcessingTester` (L28), `Step3p7ImageProcessingTest` (L62). |
| [`tests/models/step3p7/test_modeling_step3p7.py`#L49](../../../../OSS/transformers/tests/models/step3p7/test_modeling_step3p7.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Step3p7VisionText2TextModelTester` (L49), `Step3p7ModelTest` (L91), `Step3p7ConversionMappingIntegrationTest` (L157), `Step3p7IntegrationTest` (L237). |
| [`tests/models/step3p7/test_processing_step3p7.py`#L32](../../../../OSS/transformers/tests/models/step3p7/test_processing_step3p7.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Step3p7ProcessorTest` (L32). |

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
