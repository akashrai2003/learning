# Apertus1P5 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/apertus1p5.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/apertus1p5.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Apertus 1.5` (L22), `Overview` (L24), `Usage example` (L38), `Usage notes` (L69), `Apertus1p5Config` (L79), `Apertus1p5TextConfig` (L83). |
| [`src/transformers/models/apertus1p5/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/apertus1p5/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/apertus1p5/configuration_apertus1p5.py`#L30](../../../../OSS/transformers/src/transformers/models/apertus1p5/configuration_apertus1p5.py#L30) | codebook_size (`int`, *optional*, defaults to 131072):
    Number of entries in the IBQ codebook.
embed_dim (`int`, *optional*, defaults to 256):
    Dimension of the codebook vectors (the quantizer input after `quant_co; key declarations: Apertus1p5VisionTokenizerConfig, Apertus1p5TextConfig, Apertus1p5Config **Declarations:** `Apertus1p5VisionTokenizerConfig` (L30), `Apertus1p5TextConfig` (L89), `Apertus1p5Config` (L182). |
| [`src/transformers/models/apertus1p5/convert_apertus1p5_weights_to_hf.py`#L109](../../../../OSS/transformers/src/transformers/models/apertus1p5/convert_apertus1p5_weights_to_hf.py#L109) | Assemble Apertus 1.5 from a text backbone, original EMU3.5 vision weights, and converted WavTokenizer.

Sources accept local directories or Hub `repo_id[@revision]`; use FP32 media-tokenizer checkpoints.
Conversion valid; key declarations: convert_vision_config, convert_vision_key, convert_vision_state_dict, load_vision_tokenizer, _has_valid_logits_layout, _check_output_is_not_a_source, build_processor, build_config **Declarations:** `convert_vision_config` (L109), `convert_vision_key` (L132), `convert_vision_state_dict` (L148), `load_vision_tokenizer` (L157), `_has_valid_logits_layout` (L168), `_check_output_is_not_a_source` (L173), `build_processor` (L185), `build_config` (L219), `resolve_checkpoint_dir` (L267), `iter_source_shards` (L281), `_shard_filenames` (L287), `stored_tokenizer_dtypes` (L297) … 6 more top-level declarations. |
| [`src/transformers/models/apertus1p5/image_processing_apertus1p5.py`#L34](../../../../OSS/transformers/src/transformers/models/apertus1p5/image_processing_apertus1p5.py#L34) | size (`dict`, *optional*, defaults to `{"min_pixels": 128 * 128, "max_pixels": 1400 * 1400}`):
    Minimum and maximum pixel areas. Images are resized to approximately this area range.
spatial_factor (`int`, *optional*, ; key declarations: Apertus1p5ImageProcessorKwargs, smart_resize, Apertus1p5ImageProcessor **Declarations:** `Apertus1p5ImageProcessorKwargs` (L34), `smart_resize` (L46), `Apertus1p5ImageProcessor` (L76). |
| [`src/transformers/models/apertus1p5/modeling_apertus1p5.py`#L56](../../../../OSS/transformers/src/transformers/models/apertus1p5/modeling_apertus1p5.py#L56) | image_tokens (`torch.LongTensor` of shape `(batch_size, height // factor, width // factor)`):
    Discrete codebook indices in `[0, config.codebook_size)`, with one index per spatial cell.
    `height` and `width` are th; key declarations: Apertus1p5VisionTokenizerEncoderOutput, Apertus1p5VisionTokenizerModelOutput, Apertus1p5AudioTokenizerModelOutput, Apertus1p5VisionTokenizerResnetBlock, Apertus1p5VisionTokenizerAttnBlock, Apertus1p5VisionTokenizerDownsample, Apertus1p5VisionTokenizerEncoderBlock, Apertus1p5VisionTokenizerEncoderStage **Declarations:** `Apertus1p5VisionTokenizerEncoderOutput` (L56), `Apertus1p5VisionTokenizerModelOutput` (L69), `Apertus1p5AudioTokenizerModelOutput` (L85), `Apertus1p5VisionTokenizerResnetBlock` (L98), `Apertus1p5VisionTokenizerAttnBlock` (L142), `Apertus1p5VisionTokenizerDownsample` (L177), `Apertus1p5VisionTokenizerEncoderBlock` (L189), `Apertus1p5VisionTokenizerEncoderStage` (L206), `Apertus1p5VisionTokenizerMiddleBlock` (L235), `Apertus1p5VisionTokenizerEncoder` (L248), `Apertus1p5VisionTokenizerVectorQuantizer` (L276), `Apertus1p5VisionTokenizerPreTrainedModel` (L291) … 12 more top-level declarations. |
| [`src/transformers/models/apertus1p5/modular_apertus1p5.py`#L63](../../../../OSS/transformers/src/transformers/models/apertus1p5/modular_apertus1p5.py#L63) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Apertus1p5ImageProcessorKwargs` (L63), `Apertus1p5ImageProcessor` (L76), `Apertus1p5VisionTokenizerConfig` (L187), `Apertus1p5TextConfig` (L246), `Apertus1p5Config` (L294), `Apertus1p5VisionTokenizerEncoderOutput` (L358), `Apertus1p5VisionTokenizerModelOutput` (L371), `Apertus1p5AudioTokenizerModelOutput` (L387), `Apertus1p5VisionTokenizerResnetBlock` (L400), `Apertus1p5VisionTokenizerAttnBlock` (L404), `Apertus1p5VisionTokenizerDownsample` (L408), `Apertus1p5VisionTokenizerEncoderBlock` (L412) … 12 more top-level declarations. |
| [`src/transformers/models/apertus1p5/processing_apertus1p5.py`#L26](../../../../OSS/transformers/src/transformers/models/apertus1p5/processing_apertus1p5.py#L26) | Processor class for Apertus 1.5.; key declarations: Apertus1p5Processor **Declarations:** `Apertus1p5Processor` (L26). |
| [`tests/models/apertus1p5/__init__.py`](../../../../OSS/transformers/tests/models/apertus1p5/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/apertus1p5/test_image_processing_apertus1p5.py`#L34](../../../../OSS/transformers/tests/models/apertus1p5/test_image_processing_apertus1p5.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Apertus1p5ImageProcessingTester` (L34), `Apertus1p5ImageProcessingTest` (L53). |
| [`tests/models/apertus1p5/test_modeling_apertus1p5.py`#L53](../../../../OSS/transformers/tests/models/apertus1p5/test_modeling_apertus1p5.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Apertus1p5TextModelTester` (L53), `Apertus1p5TextModelTest` (L59), `Apertus1p5Vision2TextModelTester` (L65), `Apertus1p5ModelTestMixin` (L97), `Apertus1p5Vision2TextModelTest` (L120), `Apertus1p5Audio2TextModelTester` (L167), `Apertus1p5Audio2TextModelTest` (L218), `Apertus1p5IntegrationTest` (L281). |
| [`tests/models/apertus1p5/test_processing_apertus1p5.py`#L28](../../../../OSS/transformers/tests/models/apertus1p5/test_processing_apertus1p5.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Apertus1p5ProcessorTest` (L28), `Apertus1p5ProcessorIntegrationTest` (L140). |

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
