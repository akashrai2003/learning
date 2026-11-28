# Emu3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/emu3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/emu3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Emu3` (L18), `Overview` (L25), `Usage example` (L49), `Text generation inference` (L51), `prepare image and text prompt` (L65), `autoregressively complete prompt` (L72). |
| [`src/transformers/models/emu3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/emu3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/emu3/configuration_emu3.py`#L26](../../../../OSS/transformers/src/transformers/models/emu3/configuration_emu3.py#L26) | embed_dim (`int`, *optional*, defaults to 4):
    Dimension of the quantized vector in codebook.
out_channels (`int`, *optional*, defaults to 3):
    Output channel of decoder.
temporal_downsample_factor (`int`, *optiona; key declarations: Emu3VQVAEConfig, Emu3TextConfig, Emu3Config **Declarations:** `Emu3VQVAEConfig` (L26), `Emu3TextConfig` (L78), `Emu3Config` (L123). |
| [`src/transformers/models/emu3/convert_emu3_weights_to_hf.py`#L63](../../../../OSS/transformers/src/transformers/models/emu3/convert_emu3_weights_to_hf.py#L63) | Python implementation/support module; key declarations: token_bytes_to_string, bpe, generate_vocab_and_merges, convert_tiktoken, convert_state_dict_to_hf, convert_model, main **Declarations:** `token_bytes_to_string` (L63), `bpe` (L68), `generate_vocab_and_merges` (L85), `convert_tiktoken` (L104), `convert_state_dict_to_hf` (L238), `convert_model` (L254), `main` (L408). |
| [`src/transformers/models/emu3/image_processing_emu3.py`#L53](../../../../OSS/transformers/src/transformers/models/emu3/image_processing_emu3.py#L53) | ratio (`str`, *optional*):
    Deprecated, use [`Emu3ProcessorKwargs.ratio`] instead.
    The ratio of the image to resize the image.
image_area (`int`, *optional*):
    Deprecated, use [`Emu3ProcessorKwargs.image_area`]; key declarations: Emu3ImageProcessorKwargs, smart_resize, Emu3ImageProcessor **Declarations:** `Emu3ImageProcessorKwargs` (L53), `smart_resize` (L67), `Emu3ImageProcessor` (L96). |
| [`src/transformers/models/emu3/modeling_emu3.py`#L51](../../../../OSS/transformers/src/transformers/models/emu3/modeling_emu3.py#L51) | image_tokens (`torch.LongTensor` of shape `(batch_size, config.vocab_size`):
    Indices of the image tokens predicted by the VQ-VAE model.; key declarations: Emu3VQVAEModelOutput, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, Emu3Attention, Emu3RMSNorm, Emu3MLP **Declarations:** `Emu3VQVAEModelOutput` (L51), `rotate_half` (L60), `apply_rotary_pos_emb` (L68), `repeat_kv` (L93), `eager_attention_forward` (L105), `Emu3Attention` (L131), `Emu3RMSNorm` (L200), `Emu3MLP` (L220), `Emu3DecoderLayer` (L236), `Emu3VQVAEVectorQuantizer` (L280), `Emu3VQVAEEncoderConvDownsample` (L314), `Emu3VQVAEEncoderConvUpsample` (L326) … 12 more top-level declarations. |
| [`src/transformers/models/emu3/modular_emu3.py`#L48](../../../../OSS/transformers/src/transformers/models/emu3/modular_emu3.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Emu3VQVAEModelOutput` (L48), `Emu3Attention` (L57), `Emu3DecoderLayer` (L62), `Emu3VQVAEVectorQuantizer` (L99), `Emu3VQVAEEncoderConvDownsample` (L133), `Emu3VQVAEEncoderConvUpsample` (L137), `Emu3VQVAEConv3d` (L148), `Emu3VQVAESpatialNorm` (L177), `Emu3VQVAETemporalUpsample` (L213), `Emu3VQVAETemporalDownsample` (L236), `Emu3VQVAETemporalResnetBlock` (L255), `Emu3VQVAEResnetBlock` (L304) … 12 more top-level declarations. |
| [`src/transformers/models/emu3/processing_emu3.py`#L32](../../../../OSS/transformers/src/transformers/models/emu3/processing_emu3.py#L32) | return_for_image_generation (`bool`, *optional*):
    Deprecated, use [`Emu3ProcessorKwargs.return_for_image_generation`] instead.
    Whether the processed text is intended for image generation tasks. When `True`, the p; key declarations: DeprecatedEmu3TextKwargs, Emu3ProcessorKwargs, Emu3Processor **Declarations:** `DeprecatedEmu3TextKwargs` (L32), `Emu3ProcessorKwargs` (L45), `Emu3Processor` (L68). |
| [`tests/models/emu3/__init__.py`](../../../../OSS/transformers/tests/models/emu3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/emu3/test_image_processing_emu3.py`#L40](../../../../OSS/transformers/tests/models/emu3/test_image_processing_emu3.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Emu3ImageProcessingTester` (L40), `Emu3ImageProcessingTest` (L68). |
| [`tests/models/emu3/test_modeling_emu3.py`#L52](../../../../OSS/transformers/tests/models/emu3/test_modeling_emu3.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Emu3Text2TextModelTester` (L52), `Emu3Text2TextModelTest` (L112), `Emu3Vision2TextModelTester` (L132), `Emu3Vision2TextModelTest` (L252), `Emu3IntegrationTest` (L317). |
| [`tests/models/emu3/test_processing_emu3.py`#L26](../../../../OSS/transformers/tests/models/emu3/test_processing_emu3.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.llava.test_processing_llava.LlavaProcessorTest.test_get_num_vision_tokens`. **Declarations:** `Emu3ProcessorTest` (L26). |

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
