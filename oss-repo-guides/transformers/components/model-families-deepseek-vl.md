# Deepseek Vl model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deepseek_vl.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/deepseek_vl.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DeepseekVL` (L25), `Notes` (L140), `DeepseekVLConfig` (L200), `DeepseekVLProcessor` (L204), `DeepseekVLImageProcessor` (L209), `DeepseekVLImageProcessorPil` (L214). |
| [`src/transformers/models/deepseek_vl/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/deepseek_vl/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/deepseek_vl/configuration_deepseek_vl.py`#L31](../../../../OSS/transformers/src/transformers/models/deepseek_vl/configuration_deepseek_vl.py#L31) | Example:

```python
>>> from transformers import DeepseekVLConfig, DeepseekVLModel

>>> # Initializing a DeepseekVL deepseek-community/deepseek-vl-1.3b-chat style configuration
>>> configuration = DeepseekVLConfig()

>>>; key declarations: DeepseekVLConfig **Declarations:** `DeepseekVLConfig` (L31). |
| [`src/transformers/models/deepseek_vl/convert_deepseek_vl_weights_to_hf.py`#L112](../../../../OSS/transformers/src/transformers/models/deepseek_vl/convert_deepseek_vl_weights_to_hf.py#L112) | new key which looks like this
xxxx.(q\\|k\\|v).xxx    (m, n)

is converted to
xxxx.q.xxxx         (m//3, n)
xxxx.k.xxxx         (m//3, n)
xxxx.v.xxxx         (m//3, n); key declarations: convert_old_keys_to_new_keys, get_qkv_state_dict, update_state_dict, load_model_state_dict, convert_model, main **Declarations:** `convert_old_keys_to_new_keys` (L112), `get_qkv_state_dict` (L127), `update_state_dict` (L148), `load_model_state_dict` (L173), `convert_model` (L206), `main` (L321). |
| [`src/transformers/models/deepseek_vl/image_processing_deepseek_vl.py`#L33](../../../../OSS/transformers/src/transformers/models/deepseek_vl/image_processing_deepseek_vl.py#L33) | min_size (`int`, *optional*, defaults to 14):
    The minimum allowed size for the resized image. Ensures that neither the height nor width
    falls below this value after resizing.; key declarations: DeepseekVLImageProcessorKwargs, DeepseekVLImageProcessor **Declarations:** `DeepseekVLImageProcessorKwargs` (L33), `DeepseekVLImageProcessor` (L44). |
| [`src/transformers/models/deepseek_vl/image_processing_pil_deepseek_vl.py`#L39](../../../../OSS/transformers/src/transformers/models/deepseek_vl/image_processing_pil_deepseek_vl.py#L39) | min_size (`int`, *optional*, defaults to 14):
    The minimum allowed size for the resized image. Ensures that neither the height nor width
    falls below this value after resizing.; key declarations: DeepseekVLImageProcessorKwargs, DeepseekVLImageProcessorPil **Declarations:** `DeepseekVLImageProcessorKwargs` (L39), `DeepseekVLImageProcessorPil` (L50). |
| [`src/transformers/models/deepseek_vl/modeling_deepseek_vl.py`#L47](../../../../OSS/transformers/src/transformers/models/deepseek_vl/modeling_deepseek_vl.py#L47) | Python implementation/support module; key declarations: DeepseekVLBaseModelOutputWithPast, DeepseekVLCausalLMOutputWithPast, DeepseekVLAligner, DeepseekVLPreTrainedModel, DeepseekVLModel, DeepseekVLForConditionalGeneration **Declarations:** `DeepseekVLBaseModelOutputWithPast` (L47), `DeepseekVLCausalLMOutputWithPast` (L59), `DeepseekVLAligner` (L69), `DeepseekVLPreTrainedModel` (L89), `DeepseekVLModel` (L101), `DeepseekVLForConditionalGeneration` (L199). |
| [`src/transformers/models/deepseek_vl/modular_deepseek_vl.py`#L39](../../../../OSS/transformers/src/transformers/models/deepseek_vl/modular_deepseek_vl.py#L39) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DeepseekVLConfig` (L39), `DeepseekVLBaseModelOutputWithPast` (L68), `DeepseekVLCausalLMOutputWithPast` (L72), `DeepseekVLAligner` (L76), `DeepseekVLPreTrainedModel` (L95), `DeepseekVLModel` (L103), `DeepseekVLForConditionalGeneration` (L123), `DeepseekVLImageProcessorPil` (L136), `DeepseekVLImageProcessor` (L144), `DeepseekVLProcessor` (L150). |
| [`src/transformers/models/deepseek_vl/processing_deepseek_vl.py`#L28](../../../../OSS/transformers/src/transformers/models/deepseek_vl/processing_deepseek_vl.py#L28) | Python implementation/support module; key declarations: DeepseekVLProcessor **Declarations:** `DeepseekVLProcessor` (L28). |
| [`tests/models/deepseek_vl/__init__.py`](../../../../OSS/transformers/tests/models/deepseek_vl/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/deepseek_vl/test_image_processing_deepseek_vl.py`#L24](../../../../OSS/transformers/tests/models/deepseek_vl/test_image_processing_deepseek_vl.py#L24) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekVLImageProcessingTester` (L24), `DeepseekVLImageProcessingTest` (L41). |
| [`tests/models/deepseek_vl/test_modeling_deepseek_vl.py`#L35](../../../../OSS/transformers/tests/models/deepseek_vl/test_modeling_deepseek_vl.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekVLVisionText2TextModelTester` (L35), `DeepseekVLModelTest` (L47), `DeepseekVLIntegrationTest` (L63). |
| [`tests/models/deepseek_vl/test_processing_deepseek_vl.py`#L25](../../../../OSS/transformers/tests/models/deepseek_vl/test_processing_deepseek_vl.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DeepseekVLProcessorTest` (L25). |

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
