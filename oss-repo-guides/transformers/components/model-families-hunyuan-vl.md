# Hunyuan Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/hunyuan_vl.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/hunyuan_vl.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `HunYuanVL` (L14), `Overview` (L16), `Recommended checkpoints` (L46), `Usage tips` (L50), `Usage` (L63), `HunYuanVLProcessor` (L100). |
| [`src/transformers/models/hunyuan_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/hunyuan_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/hunyuan_vl/configuration_hunyuan_vl.py`#L35](../../../../OSS/transformers/src/transformers/models/hunyuan_vl/configuration_hunyuan_vl.py#L35) | interpolate_mode (`str`, *optional*, defaults to `"bilinear"`):
    Interpolation mode used when resizing learned patch positional embeddings to match the current image grid.
out_hidden_size (`int`, *optional*, defaults ; key declarations: HunYuanVLVisionConfig, HunYuanVLTextConfig, HunYuanVLConfig **Declarations:** `HunYuanVLVisionConfig` (L35), `HunYuanVLTextConfig` (L106), `HunYuanVLConfig` (L237). |
| [`src/transformers/models/hunyuan_vl/image_processing_hunyuan_vl.py`#L37](../../../../OSS/transformers/src/transformers/models/hunyuan_vl/image_processing_hunyuan_vl.py#L37) | min_pixels (`int`, *optional*, defaults to `512 * 512`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `2048 * 2048`):
    The max pixels of the image to resize the image; key declarations: HunYuanVLImageProcessorKwargs, smart_resize, HunYuanVLImageProcessor **Declarations:** `HunYuanVLImageProcessorKwargs` (L37), `smart_resize` (L58), `HunYuanVLImageProcessor` (L88). |
| [`src/transformers/models/hunyuan_vl/image_processing_pil_hunyuan_vl.py`#L36](../../../../OSS/transformers/src/transformers/models/hunyuan_vl/image_processing_pil_hunyuan_vl.py#L36) | min_pixels (`int`, *optional*, defaults to `512 * 512`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `2048 * 2048`):
    The max pixels of the image to resize the image; key declarations: HunYuanVLImageProcessorKwargs, smart_resize, HunYuanVLImageProcessorPil **Declarations:** `HunYuanVLImageProcessorKwargs` (L36), `smart_resize` (L57), `HunYuanVLImageProcessorPil` (L87). |
| [`src/transformers/models/hunyuan_vl/modeling_hunyuan_vl.py`#L62](../../../../OSS/transformers/src/transformers/models/hunyuan_vl/modeling_hunyuan_vl.py#L62) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: HunYuanVLModelOutputWithPast, HynYuanVLCausalLMOutputWithPast, HunYuanVLRMSNorm, HunYuanVLRotaryEmbedding, HunYuanVLVisionMLP, HunYuanVLVisionPatchEmbed, HunYuanVLVisionPatchMerger, repeat_kv **Declarations:** `HunYuanVLModelOutputWithPast` (L62), `HynYuanVLCausalLMOutputWithPast` (L74), `HunYuanVLRMSNorm` (L85), `HunYuanVLRotaryEmbedding` (L105), `HunYuanVLVisionMLP` (L193), `HunYuanVLVisionPatchEmbed` (L208), `HunYuanVLVisionPatchMerger` (L261), `repeat_kv` (L322), `eager_attention_forward` (L334), `HunYuanVLVisionAttention` (L359), `HunYuanVLVisionBlock` (L439), `rotate_half` (L473) … 9 more top-level declarations. |
| [`src/transformers/models/hunyuan_vl/modular_hunyuan_vl.py`#L68](../../../../OSS/transformers/src/transformers/models/hunyuan_vl/modular_hunyuan_vl.py#L68) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HunYuanVLModelOutputWithPast` (L68), `HynYuanVLCausalLMOutputWithPast` (L71), `HunYuanVLVisionConfig` (L81), `HunYuanVLTextConfig` (L152), `HunYuanVLConfig` (L262), `HunYuanVLImageProcessorKwargs` (L319), `HunYuanVLImageProcessor` (L334), `HunYuanVLImageProcessorPil` (L440), `HunYuanVLRMSNorm` (L547), `HunYuanVLRotaryEmbedding` (L551), `HunYuanVLVisionMLP` (L579), `HunYuanVLVisionPatchEmbed` (L583) … 11 more top-level declarations. |
| [`src/transformers/models/hunyuan_vl/processing_hunyuan_vl.py`#L27](../../../../OSS/transformers/src/transformers/models/hunyuan_vl/processing_hunyuan_vl.py#L27) | HunYuanVL processor that wraps an image processor and a tokenizer for image-text-to-text generation.

The processor expands every `<image>` placeholder in the prompts into a span of placeholder tokens whose length is
inf; key declarations: HunYuanVLProcessor **Declarations:** `HunYuanVLProcessor` (L27). |
| [`tests/models/hunyuan_vl/__init__.py`](../../../../OSS/transformers/tests/models/hunyuan_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/hunyuan_vl/test_image_processing_hunyuan_vl.py`#L39](../../../../OSS/transformers/tests/models/hunyuan_vl/test_image_processing_hunyuan_vl.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HunYuanVLImageProcessingTester` (L39), `HunYuanVLImageProcessorTest` (L58), `HunYuanVLImageProcessorPilTest` (L169). |
| [`tests/models/hunyuan_vl/test_modeling_hunyuan_vl.py`#L52](../../../../OSS/transformers/tests/models/hunyuan_vl/test_modeling_hunyuan_vl.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HunYuanVLVisionText2TextModelTester` (L52), `HunYuanVLModelTest` (L127), `HunYuanVLForConditionalGenerationIntegrationTest` (L213). |
| [`tests/models/hunyuan_vl/test_processing_hunyuan_vl.py`#L45](../../../../OSS/transformers/tests/models/hunyuan_vl/test_processing_hunyuan_vl.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HunYuanVLProcessorTest` (L45). |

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
