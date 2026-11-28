# Glm Image model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glm_image.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/glm_image.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `GlmImage` (L21), `Overview` (L23), `Usage examples` (L46), `Case1 T2I` (L66), `Case2` (L72), `prompt = "Replace the background of the snow forest with an underground station featuring an automatic escalator."` (L73). |
| [`src/transformers/models/glm_image/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glm_image/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glm_image/configuration_glm_image.py`#L30](../../../../OSS/transformers/src/transformers/models/glm_image/configuration_glm_image.py#L30) | Example:

```python
>>> from transformers import GlmImageVisionConfig, GlmImageVisionModel

>>> # Initializing a GlmImageVisionConfig GLM-Image style configuration
>>> configuration = GlmImageVisionConfig()

>>> # Initia; key declarations: GlmImageVQVAEConfig, GlmImageVisionConfig, GlmImageTextConfig, GlmImageConfig **Declarations:** `GlmImageVQVAEConfig` (L30), `GlmImageVisionConfig` (L43), `GlmImageTextConfig` (L82), `GlmImageConfig` (L148). |
| [`src/transformers/models/glm_image/image_processing_glm_image.py`#L36](../../../../OSS/transformers/src/transformers/models/glm_image/image_processing_glm_image.py#L36) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: GlmImageImageProcessorKwargs, smart_resize, GlmImageImageProcessor **Declarations:** `GlmImageImageProcessorKwargs` (L36), `smart_resize` (L57), `GlmImageImageProcessor` (L99). |
| [`src/transformers/models/glm_image/image_processing_pil_glm_image.py`#L34](../../../../OSS/transformers/src/transformers/models/glm_image/image_processing_pil_glm_image.py#L34) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: GlmImageImageProcessorKwargs, smart_resize, GlmImageImageProcessorPil **Declarations:** `GlmImageImageProcessorKwargs` (L34), `smart_resize` (L55), `GlmImageImageProcessorPil` (L97). |
| [`src/transformers/models/glm_image/modeling_glm_image.py`#L57](../../../../OSS/transformers/src/transformers/models/glm_image/modeling_glm_image.py#L57) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: GlmImageTextRotaryEmbedding, GlmImageVisionMLP, repeat_kv, eager_attention_forward, GlmImageVisionAttention, GlmImageVisionPatchEmbed, GlmImageVisionEmbeddings, GlmImageVisionBlock **Declarations:** `GlmImageTextRotaryEmbedding` (L57), `GlmImageVisionMLP` (L117), `repeat_kv` (L132), `eager_attention_forward` (L144), `GlmImageVisionAttention` (L169), `GlmImageVisionPatchEmbed` (L248), `GlmImageVisionEmbeddings` (L264), `GlmImageVisionBlock` (L338), `rotate_half` (L375), `apply_rotary_pos_emb` (L382), `GlmImageTextAttention` (L418), `GlmImagePreTrainedModel` (L490) … 10 more top-level declarations. |
| [`src/transformers/models/glm_image/modular_glm_image.py`#L69](../../../../OSS/transformers/src/transformers/models/glm_image/modular_glm_image.py#L69) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GlmImageVQVAEConfig` (L69), `GlmImageVisionConfig` (L82), `GlmImageTextConfig` (L120), `GlmImageConfig` (L151), `GlmImageTextRotaryEmbedding` (L187), `GlmImageVisionMLP` (L191), `GlmImageVisionAttention` (L195), `GlmImageVisionPatchEmbed` (L266), `GlmImageVisionEmbeddings` (L281), `GlmImageVisionBlock` (L287), `GlmImageTextAttention` (L323), `GlmImagePreTrainedModel` (L327) … 12 more top-level declarations. |
| [`src/transformers/models/glm_image/processing_glm_image.py`#L37](../../../../OSS/transformers/src/transformers/models/glm_image/processing_glm_image.py#L37) | target_h (`int`):
    Deprecated, use [`GlmImageProcessorKwargs.target_h`] instead.
    Height of the target image to be generated.
target_w (`int`):
    Deprecated, use [`GlmImageProcessorKwargs.target_w`] instead.
    ; key declarations: DeprecatedGlmImageImagesKwargs, GlmImageProcessorKwargs, GlmImageProcessor **Declarations:** `DeprecatedGlmImageImagesKwargs` (L37), `GlmImageProcessorKwargs` (L51), `GlmImageProcessor` (L66). |
| [`tests/models/glm_image/__init__.py`](../../../../OSS/transformers/tests/models/glm_image/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glm_image/test_modeling_glm_image.py`#L59](../../../../OSS/transformers/tests/models/glm_image/test_modeling_glm_image.py#L59) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GlmImageVisionText2TextModelTester` (L59), `GlmImageModelTest` (L201), `GlmImageIntegrationTest` (L386). |
| [`tests/models/glm_image/test_processing_glm_image.py`#L33](../../../../OSS/transformers/tests/models/glm_image/test_processing_glm_image.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GlmImageProcessorTest` (L33). |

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
