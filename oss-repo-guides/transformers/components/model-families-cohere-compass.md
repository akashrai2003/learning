# Cohere Compass model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/cohere_compass.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/cohere_compass.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `CohereCompass` (L18), `Overview` (L25), `Usage examples` (L29), `CohereCompassConfig` (L78), `CohereCompassTextConfig` (L82), `CohereCompassVisionConfig` (L86). |
| [`src/transformers/models/cohere_compass/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/cohere_compass/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/cohere_compass/configuration_cohere_compass.py`#L29](../../../../OSS/transformers/src/transformers/models/cohere_compass/configuration_cohere_compass.py#L29) | out_hidden_size (`int`, *optional*, defaults to 3584):
    The output hidden size of the vision model.
num_position_embeddings (`int`, *optional*, defaults to 2304):
    The maximum sequence length that this model might ; key declarations: CohereCompassVisionConfig, CohereCompassTextConfig, CohereCompassConfig **Declarations:** `CohereCompassVisionConfig` (L29), `CohereCompassTextConfig` (L62), `CohereCompassConfig` (L146). |
| [`src/transformers/models/cohere_compass/image_processing_cohere_compass.py`#L36](../../../../OSS/transformers/src/transformers/models/cohere_compass/image_processing_cohere_compass.py#L36) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: CohereCompassImageProcessorKwargs, smart_resize, CohereCompassImageProcessor **Declarations:** `CohereCompassImageProcessorKwargs` (L36), `smart_resize` (L57), `CohereCompassImageProcessor` (L87). |
| [`src/transformers/models/cohere_compass/image_processing_pil_cohere_compass.py`#L33](../../../../OSS/transformers/src/transformers/models/cohere_compass/image_processing_pil_cohere_compass.py#L33) | min_pixels (`int`, *optional*, defaults to `56 * 56`):
    The min pixels of the image to resize the image.
max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`):
    The max pixels of the image to resize the imag; key declarations: CohereCompassImageProcessorKwargs, smart_resize, CohereCompassImageProcessorPil **Declarations:** `CohereCompassImageProcessorKwargs` (L33), `smart_resize` (L54), `CohereCompassImageProcessorPil` (L84). |
| [`src/transformers/models/cohere_compass/modeling_cohere_compass.py`#L70](../../../../OSS/transformers/src/transformers/models/cohere_compass/modeling_cohere_compass.py#L70) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: CohereCompassRotaryEmbedding, CohereCompassMLP, CohereCompassLayerNorm, repeat_kv, eager_attention_forward, rotate_half, apply_rotary_pos_emb, CohereCompassAttention **Declarations:** `CohereCompassRotaryEmbedding` (L70), `CohereCompassMLP` (L149), `CohereCompassLayerNorm` (L165), `repeat_kv` (L182), `eager_attention_forward` (L194), `rotate_half` (L219), `apply_rotary_pos_emb` (L227), `CohereCompassAttention` (L252), `CohereCompassDecoderLayer` (L323), `CohereCompassPreTrainedModel` (L375), `CohereCompassTextModel` (L407), `CohereCompassForCausalLM` (L529) … 12 more top-level declarations. |
| [`src/transformers/models/cohere_compass/modular_cohere_compass.py`#L68](../../../../OSS/transformers/src/transformers/models/cohere_compass/modular_cohere_compass.py#L68) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `CohereCompassVisionConfig` (L68), `CohereCompassTextConfig` (L75), `CohereCompassConfig` (L111), `CohereCompassImageProcessor` (L136), `CohereCompassImageProcessorPil` (L141), `CohereCompassVideoProcessor` (L146), `CohereCompassProcessor` (L152), `CohereCompassRotaryEmbedding` (L171), `CohereCompassMLP` (L248), `CohereCompassLayerNorm` (L252), `CohereCompassAttention` (L256), `CohereCompassDecoderLayer` (L304) … 7 more top-level declarations. |
| [`src/transformers/models/cohere_compass/processing_cohere_compass.py`#L31](../../../../OSS/transformers/src/transformers/models/cohere_compass/processing_cohere_compass.py#L31) | Python implementation/support module; key declarations: CohereCompassProcessor **Declarations:** `CohereCompassProcessor` (L31). |
| [`src/transformers/models/cohere_compass/video_processing_cohere_compass.py`#L38](../../../../OSS/transformers/src/transformers/models/cohere_compass/video_processing_cohere_compass.py#L38) | patch_size (`int`, *optional*, defaults to 16):
    The spatial patch size of the vision encoder.
temporal_patch_size (`int`, *optional*, defaults to 2):
    The temporal patch size of the vision encoder.
merge_size (`in; key declarations: CohereCompassVideoProcessorInitKwargs, smart_resize, CohereCompassVideoProcessor **Declarations:** `CohereCompassVideoProcessorInitKwargs` (L38), `smart_resize` (L72), `CohereCompassVideoProcessor` (L109). |
| [`tests/models/cohere_compass/__init__.py`#L1](../../../../OSS/transformers/tests/models/cohere_compass/__init__.py#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/cohere_compass/test_image_processing_cohere_compass.py`#L41](../../../../OSS/transformers/tests/models/cohere_compass/test_image_processing_cohere_compass.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CohereCompassImageProcessingTester` (L41), `CohereCompassImageProcessingTest` (L97). |
| [`tests/models/cohere_compass/test_modeling_cohere_compass.py`#L46](../../../../OSS/transformers/tests/models/cohere_compass/test_modeling_cohere_compass.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CohereCompassTextModelTester` (L46), `CohereCompassTextModelTest` (L74), `CohereCompassModelTester` (L153), `CohereCompassModelTest` (L265), `CohereCompassIntegrationTest` (L309). |
| [`tests/models/cohere_compass/test_processing_cohere_compass.py`#L31](../../../../OSS/transformers/tests/models/cohere_compass/test_processing_cohere_compass.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CohereCompassProcessorTest` (L31). |
| [`tests/models/cohere_compass/test_video_processing_cohere_compass.py`#L34](../../../../OSS/transformers/tests/models/cohere_compass/test_video_processing_cohere_compass.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CohereCompassVideoProcessingTester` (L34), `CohereCompassVideoProcessingTest` (L152). |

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

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
