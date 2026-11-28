# Deepseek Vl Hybrid model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deepseek_vl_hybrid.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/deepseek_vl_hybrid.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DeepseekVLHybrid` (L24), `Notes` (L139), `DeepseekVLHybridConfig` (L199), `DeepseekVLHybridProcessor` (L203), `DeepseekVLHybridImageProcessor` (L208), `DeepseekVLHybridImageProcessorPil` (L213). |
| [`src/transformers/models/deepseek_vl_hybrid/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deepseek_vl_hybrid/configuration_deepseek_vl_hybrid.py`#L30](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/configuration_deepseek_vl_hybrid.py#L30) | high_res_vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults to `SamVisionConfig`):
    The config object or dictionary of the high resolution vision backbone.

Example:

```python
>>> from transformers impor; key declarations: DeepseekVLHybridConfig **Declarations:** `DeepseekVLHybridConfig` (L30). |
| [`src/transformers/models/deepseek_vl_hybrid/convert_deepseek_vl_hybrid_weights_to_hf.py`#L139](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/convert_deepseek_vl_hybrid_weights_to_hf.py#L139) | new key which looks like this
xxxx.(q\\|k\\|v).xxx    (m, n)

is converted to
xxxx.q.xxxx         (m//3, n)
xxxx.k.xxxx         (m//3, n)
xxxx.v.xxxx         (m//3, n); key declarations: convert_old_keys_to_new_keys, get_qkv_state_dict, update_state_dict, load_model_state_dict, convert_model, main **Declarations:** `convert_old_keys_to_new_keys` (L139), `get_qkv_state_dict` (L154), `update_state_dict` (L175), `load_model_state_dict` (L200), `convert_model` (L233), `main` (L359). |
| [`src/transformers/models/deepseek_vl_hybrid/image_processing_deepseek_vl_hybrid.py`#L35](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/image_processing_deepseek_vl_hybrid.py#L35) | min_size (`int`, *optional*, defaults to 14):
    The minimum allowed size for the resized image. Ensures that neither the height nor width
    falls below this value after resizing.
high_res_size (`dict`, *optional*, de; key declarations: DeepseekVLHybridImageProcessorKwargs, DeepseekVLHybridImageProcessor **Declarations:** `DeepseekVLHybridImageProcessorKwargs` (L35), `DeepseekVLHybridImageProcessor` (L62). |
| [`src/transformers/models/deepseek_vl_hybrid/image_processing_pil_deepseek_vl_hybrid.py`#L41](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/image_processing_pil_deepseek_vl_hybrid.py#L41) | min_size (`int`, *optional*, defaults to 14):
    The minimum allowed size for the resized image. Ensures that neither the height nor width
    falls below this value after resizing.
high_res_size (`dict`, *optional*, de; key declarations: DeepseekVLHybridImageProcessorKwargs, DeepseekVLHybridImageProcessorPil **Declarations:** `DeepseekVLHybridImageProcessorKwargs` (L41), `DeepseekVLHybridImageProcessorPil` (L68). |
| [`src/transformers/models/deepseek_vl_hybrid/modeling_deepseek_vl_hybrid.py`#L48](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/modeling_deepseek_vl_hybrid.py#L48) | high_res_vision_last_hidden_state (`torch.Tensor` of shape `(batch_size, sequence_length, hidden_size)`):
    Sequence of hidden-states at the output of the last layer of the high resolution vision model.
high_res_vision; key declarations: BaseModelOutputWithHighResVisionEncodings, DeepseekVLHybridBaseModelOutputWithPast, DeepseekVLHybridCausalLMOutputWithPast, DeepseekVLHybridLayerNorm, DeepseekVLSamVisionNeck, DeepseekVLSamVisionProj, DeepseekVLHybridAligner, DeepseekVLHybridPreTrainedModel **Declarations:** `BaseModelOutputWithHighResVisionEncodings` (L48), `DeepseekVLHybridBaseModelOutputWithPast` (L72), `DeepseekVLHybridCausalLMOutputWithPast` (L84), `DeepseekVLHybridLayerNorm` (L94), `DeepseekVLSamVisionNeck` (L120), `DeepseekVLSamVisionProj` (L140), `DeepseekVLHybridAligner` (L166), `DeepseekVLHybridPreTrainedModel` (L196), `DeepseekVLHybridModel` (L225), `DeepseekVLHybridForConditionalGeneration` (L380). |
| [`src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py`#L75](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py#L75) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DeepseekVLHybridConfig` (L75), `BaseModelOutputWithHighResVisionEncodings` (L107), `DeepseekVLHybridBaseModelOutputWithPast` (L129), `DeepseekVLHybridCausalLMOutputWithPast` (L133), `DeepseekVLHybridLayerNorm` (L137), `DeepseekVLSamVisionNeck` (L141), `DeepseekVLSamVisionProj` (L146), `DeepseekVLHybridAligner` (L172), `DeepseekVLHybridPreTrainedModel` (L201), `DeepseekVLHybridModel` (L213), `DeepseekVLHybridForConditionalGeneration` (L335), `DeepseekVLHybridImageProcessorKwargs` (L386) … 3 more top-level declarations. |
| [`src/transformers/models/deepseek_vl_hybrid/processing_deepseek_vl_hybrid.py`#L27](../../../../OSS/transformers/src/transformers/models/deepseek_vl_hybrid/processing_deepseek_vl_hybrid.py#L27) | Python implementation/support module; key declarations: DeepseekVLHybridProcessor **Declarations:** `DeepseekVLHybridProcessor` (L27). |
| [`tests/models/deepseek_vl_hybrid/__init__.py`](../../../../OSS/transformers/tests/models/deepseek_vl_hybrid/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deepseek_vl_hybrid/test_image_processing_deepseek_vl_hybrid.py`#L38](../../../../OSS/transformers/tests/models/deepseek_vl_hybrid/test_image_processing_deepseek_vl_hybrid.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekVLHybridImageProcessingTester` (L38), `DeepseekVLHybridImageProcessingTest` (L60). |
| [`tests/models/deepseek_vl_hybrid/test_modeling_deepseek_vl_hybrid.py`#L43](../../../../OSS/transformers/tests/models/deepseek_vl_hybrid/test_modeling_deepseek_vl_hybrid.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekVLHybridModelTester` (L43), `DeepseekVLHybridModelTest` (L155), `DeepseekVLHybridIntegrationTest` (L241). |
| [`tests/models/deepseek_vl_hybrid/test_processing_deepseek_vl_hybrid.py`#L25](../../../../OSS/transformers/tests/models/deepseek_vl_hybrid/test_processing_deepseek_vl_hybrid.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekVLHybridProcessorTest` (L25). |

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
