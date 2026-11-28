# Janus model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/janus.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/janus.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Janus` (L18), `Overview` (L20), `Usage Example` (L38), `Single image inference` (L40), `Prepare Input for generation.` (L53), `Set generation mode to `text` to perform text generation.` (L64). |
| [`src/transformers/models/janus/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/janus/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/janus/configuration_janus.py`#L30](../../../../OSS/transformers/src/transformers/models/janus/configuration_janus.py#L30) | projection_dropout (`float`, *optional*, defaults to 0.0):
    Dropout probability for the projection layer.
num_image_tokens (`int`, *optional*, defaults to 576):
    Number of image tokens.; key declarations: JanusVisionConfig, JanusVQVAEConfig, JanusConfig **Declarations:** `JanusVisionConfig` (L30), `JanusVQVAEConfig` (L63), `JanusConfig` (L102). |
| [`src/transformers/models/janus/convert_janus_weights_to_hf.py`#L117](../../../../OSS/transformers/src/transformers/models/janus/convert_janus_weights_to_hf.py#L117) | Example of run command (run from root):

python src/transformers/models/janus/convert_janus_weights_to_hf.py --repo_id deepseek-ai/Janus-Pro-1B --local_dir tmp/hub_code_in --output_dir tmp/hub_code_out
Using provided loc; key declarations: convert_old_keys_to_new_keys, split_tensor, convert_state_dict_to_hf, ensure_model_downloaded, load_model_state_dict, convert_model, main **Declarations:** `convert_old_keys_to_new_keys` (L117), `split_tensor` (L129), `convert_state_dict_to_hf` (L148), `ensure_model_downloaded` (L168), `load_model_state_dict` (L206), `convert_model` (L239), `main` (L446). |
| [`src/transformers/models/janus/image_processing_janus.py`#L36](../../../../OSS/transformers/src/transformers/models/janus/image_processing_janus.py#L36) | min_size (`int`, *optional*, defaults to 14):
    The minimum allowed size for the resized image. Ensures that neither the height nor width
    falls below this value after resizing.; key declarations: JanusImageProcessorKwargs, JanusImageProcessor **Declarations:** `JanusImageProcessorKwargs` (L36), `JanusImageProcessor` (L47). |
| [`src/transformers/models/janus/image_processing_pil_janus.py`#L44](../../../../OSS/transformers/src/transformers/models/janus/image_processing_pil_janus.py#L44) | PIL Image processor class for Janus.; key declarations: JanusImageProcessorKwargs, JanusImageProcessorPil **Declarations:** `JanusImageProcessorKwargs` (L44), `JanusImageProcessorPil` (L55). |
| [`src/transformers/models/janus/modeling_janus.py`#L55](../../../../OSS/transformers/src/transformers/models/janus/modeling_janus.py#L55) | decoded_pixel_values (`torch.Tensor` of shape `(batch_size, num_channels, image_size, image_size)`):
    Reconstructed pixel values after encoding and decoding the input.
embedding_loss (`torch.Tensor`):
    Embedding lo; key declarations: JanusPreTrainedModel, JanusVQVAEOutput, JanusBaseModelOutputWithPast, JanusCausalLMOutputWithPast, JanusVisionEmbeddings, repeat_kv, eager_attention_forward, JanusVisionAttention **Declarations:** `JanusPreTrainedModel` (L55), `JanusVQVAEOutput` (L78), `JanusBaseModelOutputWithPast` (L92), `JanusCausalLMOutputWithPast` (L104), `JanusVisionEmbeddings` (L114), `repeat_kv` (L189), `eager_attention_forward` (L201), `JanusVisionAttention` (L226), `JanusVisionMLP` (L302), `JanusVisionEncoderLayer` (L322), `JanusVisionEncoder` (L357), `JanusVisionModel` (L392) … 12 more top-level declarations. |
| [`src/transformers/models/janus/modular_janus.py`#L63](../../../../OSS/transformers/src/transformers/models/janus/modular_janus.py#L63) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `JanusVisionConfig` (L63), `JanusVQVAEConfig` (L91), `JanusConfig` (L131), `JanusPreTrainedModel` (L177), `JanusVQVAEOutput` (L200), `JanusBaseModelOutputWithPast` (L212), `JanusCausalLMOutputWithPast` (L216), `JanusVisionEmbeddings` (L220), `JanusVisionAttention` (L237), `JanusVisionMLP` (L313), `JanusVisionEncoderLayer` (L333), `JanusVisionEncoder` (L344) … 12 more top-level declarations. |
| [`src/transformers/models/janus/processing_janus.py`#L35](../../../../OSS/transformers/src/transformers/models/janus/processing_janus.py#L35) | Processor class for Janus.; key declarations: DeprecatedJanusTextKwargs, JanusProcessorKwargs, JanusProcessor **Declarations:** `DeprecatedJanusTextKwargs` (L35), `JanusProcessorKwargs` (L47), `JanusProcessor` (L61). |
| [`tests/models/janus/__init__.py`](../../../../OSS/transformers/tests/models/janus/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/janus/test_image_processing_janus.py`#L34](../../../../OSS/transformers/tests/models/janus/test_image_processing_janus.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `JanusImageProcessingTester` (L34), `JanusImageProcessingTest` (L51). |
| [`tests/models/janus/test_modeling_janus.py`#L58](../../../../OSS/transformers/tests/models/janus/test_modeling_janus.py#L58) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `JanusVisionText2TextModelTester` (L58), `JanusVisionText2TextModelTest` (L190), `JanusVQModelTester` (L313), `JanusVQModelTest` (L365), `JanusIntegrationTest` (L418). |
| [`tests/models/janus/test_processing_janus.py`#L25](../../../../OSS/transformers/tests/models/janus/test_processing_janus.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `JanusProcessorTest` (L25). |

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
