# Shieldgemma2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/shieldgemma2.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/shieldgemma2.md#L26) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ShieldGemma 2` (L26), `Overview` (L28), `Usage Example` (L40), `Classification against Built-in Policies` (L46), `Classification against Custom Policies` (L68), `ShieldGemma2Processor` (L100). |
| [`src/transformers/models/shieldgemma2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/shieldgemma2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/shieldgemma2/configuration_shieldgemma2.py`#L26](../../../../OSS/transformers/src/transformers/models/shieldgemma2/configuration_shieldgemma2.py#L26) | mm_tokens_per_image (`int`, *optional*, defaults to 256):
    The number of tokens per image embedding.
boi_token_index (`int`, *optional*, defaults to 255999):
    The begin-of-image token index to wrap the image prompt; key declarations: ShieldGemma2Config **Declarations:** `ShieldGemma2Config` (L26). |
| [`src/transformers/models/shieldgemma2/convert_shieldgemma2_weights_orbax_to_hf.py`#L135](../../../../OSS/transformers/src/transformers/models/shieldgemma2/convert_shieldgemma2_weights_orbax_to_hf.py#L135) | Utility to convert Gemma models from Orbax to HF Transformers checkpoint.

python -m transformers.models.shieldgemma2.convert_shieldgemma2_weights_orbax_to_hf \
    --tokenizer_path="$HOME/gemma3/tokenizer/gemma3_cleaned; key declarations: convert_siglip_weight, convert_transformer_weights, transpose_reshape, ConversionResult, convert, main **Declarations:** `convert_siglip_weight` (L135), `convert_transformer_weights` (L224), `transpose_reshape` (L331), `ConversionResult` (L337), `convert` (L342), `main` (L380). |
| [`src/transformers/models/shieldgemma2/modeling_shieldgemma2.py`#L36](../../../../OSS/transformers/src/transformers/models/shieldgemma2/modeling_shieldgemma2.py#L36) | ShieldGemma2 classifies images as violative or not relative to a specific policy
Args:; key declarations: ShieldGemma2ImageClassifierOutputWithNoAttention, ShieldGemma2ForImageClassification **Declarations:** `ShieldGemma2ImageClassifierOutputWithNoAttention` (L36), `ShieldGemma2ForImageClassification` (L45). |
| [`src/transformers/models/shieldgemma2/modular_shieldgemma2.py`#L47](../../../../OSS/transformers/src/transformers/models/shieldgemma2/modular_shieldgemma2.py#L47) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `ShieldGemma2ProcessorKwargs` (L47), `ShieldGemma2Processor` (L62). |
| [`src/transformers/models/shieldgemma2/processing_shieldgemma2.py`#L33](../../../../OSS/transformers/src/transformers/models/shieldgemma2/processing_shieldgemma2.py#L33) | policies (`list[str]`, *optional*):
    Keys in the joint `self.policy_definitions \\| custom_policies` dictionary of specific interest
    for the provided images. If `None`, prompts will be generated for every key in the; key declarations: ShieldGemma2ProcessorKwargs, ShieldGemma2Processor **Declarations:** `ShieldGemma2ProcessorKwargs` (L33), `ShieldGemma2Processor` (L70). |
| [`tests/models/shieldgemma2/__init__.py`](../../../../OSS/transformers/tests/models/shieldgemma2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/shieldgemma2/test_modeling_shieldgemma2.py`#L48](../../../../OSS/transformers/tests/models/shieldgemma2/test_modeling_shieldgemma2.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ShieldGemma2ModelTester` (L48), `ShieldGemma2ModelTest` (L117), `ShieldGemma2IntegrationTest` (L209). |
| [`tests/models/shieldgemma2/test_processing_shieldgemma2.py`#L66](../../../../OSS/transformers/tests/models/shieldgemma2/test_processing_shieldgemma2.py#L66) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `_CHAT_TEMPLATE in src/transformers/models/shieldgemma2/convert_shieldgemma2_weights_orbax_to_hf.py`. **Declarations:** `ShieldGemma2ProcessorTest` (L66). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
