# Llama4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/llama4.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/llama4.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Llama4` (L18), `Efficiency; how to get the best out of llama 4` (L248), `The Attention methods` (L250), `Quantization` (L314), `Offloading` (L384), `Llama4Config` (L403). |
| [`src/transformers/models/llama4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/llama4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/llama4/configuration_llama4.py`#L29](../../../../OSS/transformers/src/transformers/models/llama4/configuration_llama4.py#L29) | vision_output_dim (`int`, *optional*, defaults to 7680):
    Dimensionality of the vision model output. Includes output of transformer
    encoder with intermediate layers and global transformer encoder.
pixel_shuffle_ra; key declarations: Llama4VisionConfig, Llama4TextConfig, Llama4Config **Declarations:** `Llama4VisionConfig` (L29), `Llama4TextConfig` (L79), `Llama4Config` (L198). |
| [`src/transformers/models/llama4/convert_llama4_weights_to_hf.py`#L93](../../../../OSS/transformers/src/transformers/models/llama4/convert_llama4_weights_to_hf.py#L93) | This function should be applied only once, on the concatenated keys to efficiently rename using
the key mappings.; key declarations: convert_old_keys_to_new_keys, permute_for_rope, is_param_same_across_shards, get_concat_dim, compute_intermediate_size, safe_load, preprocess_keys, max_context_length **Declarations:** `convert_old_keys_to_new_keys` (L93), `permute_for_rope` (L111), `is_param_same_across_shards` (L121), `get_concat_dim` (L146), `compute_intermediate_size` (L169), `safe_load` (L177), `preprocess_keys` (L185), `max_context_length` (L198), `write_model` (L212), `get_reserved_special_tokens` (L564), `Llama4Converter` (L618), `write_tokenizer` (L666). |
| [`src/transformers/models/llama4/image_processing_llama4.py`#L31](../../../../OSS/transformers/src/transformers/models/llama4/image_processing_llama4.py#L31) | Image processor class for Llama4.; key declarations: get_factors, get_max_res_without_distortion, find_supported_resolutions, pad_to_best_fit, get_best_fit, Llama4ImageProcessorKwargs, Llama4ImageProcessor **Declarations:** `get_factors` (L31), `get_max_res_without_distortion` (L51), `find_supported_resolutions` (L88), `pad_to_best_fit` (L144), `get_best_fit` (L180), `Llama4ImageProcessorKwargs` (L279), `Llama4ImageProcessor` (L296). |
| [`src/transformers/models/llama4/modeling_llama4.py`#L55](../../../../OSS/transformers/src/transformers/models/llama4/modeling_llama4.py#L55) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: Llama4TextExperts, Llama4TextMLP, Llama4TextWeightlessRMSNorm, Llama4TextRMSNorm, Llama4Router, Llama4TextMoe, Llama4TextRotaryEmbedding, apply_rotary_emb **Declarations:** `Llama4TextExperts` (L55), `Llama4TextMLP` (L88), `Llama4TextWeightlessRMSNorm` (L106), `Llama4TextRMSNorm` (L125), `Llama4Router` (L145), `Llama4TextMoe` (L160), `Llama4TextRotaryEmbedding` (L182), `apply_rotary_emb` (L229), `repeat_kv` (L241), `eager_attention_forward` (L254), `vision_eager_attention_forward` (L280), `Llama4TextAttention` (L305) … 12 more top-level declarations. |
| [`src/transformers/models/llama4/processing_llama4.py`#L27](../../../../OSS/transformers/src/transformers/models/llama4/processing_llama4.py#L27) | Python implementation/support module; key declarations: Llama4Processor **Declarations:** `Llama4Processor` (L27). |
| [`tests/models/llama4/__init__.py`](../../../../OSS/transformers/tests/models/llama4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/llama4/test_image_processing_llama4.py`#L23](../../../../OSS/transformers/tests/models/llama4/test_image_processing_llama4.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Llama4ImageProcessingTester` (L23), `Llama4ImageProcessingTest` (L35). |
| [`tests/models/llama4/test_modeling_llama4.py`#L45](../../../../OSS/transformers/tests/models/llama4/test_modeling_llama4.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Llama4VisionText2TextModelTester` (L45), `Llama4ForConditionalGenerationModelTest` (L81), `Llama4IntegrationTest` (L178). |
| [`tests/models/llama4/test_processing_llama4.py`#L24](../../../../OSS/transformers/tests/models/llama4/test_processing_llama4.py#L24) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Llama4ProcessorTest` (L24). |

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
