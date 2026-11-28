# Mistral Large4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mistral_large4.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/mistral_large4.md#L26) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Mistral Large 4` (L26), `Overview` (L28), `Usage examples` (L54), `Keep the special tokens to see the reasoning between [THINK] and [/THINK]` (L114), `Notes` (L121), `MistralLarge4Config` (L128). |
| [`src/transformers/models/mistral_large4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mistral_large4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mistral_large4/configuration_mistral_large4.py`#L31](../../../../OSS/transformers/src/transformers/models/mistral_large4/configuration_mistral_large4.py#L31) | n_group (`int`, *optional*, defaults to 1):
    Number of groups for routed experts.
mlp_layer_types (`list`, *optional*):
    MLP type pattern for each layer (`"dense"` or `"sparse"`). Defaults to 1 dense + rest sparse.; key declarations: MistralLarge4TextConfig, MistralLarge4Config **Declarations:** `MistralLarge4TextConfig` (L31), `MistralLarge4Config` (L219). |
| [`src/transformers/models/mistral_large4/convert_mistral_large4_to_hf.py`#L87](../../../../OSS/transformers/src/transformers/models/mistral_large4/convert_mistral_large4_to_hf.py#L87) | Tokenizer (tekken.json -> fast tokenizer), chat template and image processor, saved as a PixtralProcessor.; key declarations: recursive_get, recursive_set, format_quantization_config, convert_config, convert_and_write_processor **Declarations:** `recursive_get` (L87), `recursive_set` (L99), `format_quantization_config` (L113), `convert_config` (L144), `convert_and_write_processor` (L191). |
| [`src/transformers/models/mistral_large4/modeling_mistral_large4.py`#L57](../../../../OSS/transformers/src/transformers/models/mistral_large4/modeling_mistral_large4.py#L57) | Model family source; read the linked implementation and follow its callers and tests. |
| [`src/transformers/models/mistral_large4/modular_mistral_large4.py`#L57](../../../../OSS/transformers/src/transformers/models/mistral_large4/modular_mistral_large4.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MistralLarge4TextConfig` (L57), `MistralLarge4Config` (L196), `MistralLarge4RMSNorm` (L219), `MistralLarge4TextRotaryEmbedding` (L223), `apply_rotary_pos_emb_interleave` (L250), `MistralLarge4TextSoftmaxScaling` (L293), `MistralLarge4TextIndexer` (L309), `MistralLarge4TextAttention` (L389), `MistralLarge4TextMLP` (L516), `MistralLarge4TextTopkRouter` (L520), `MistralLarge4TextExperts` (L554), `MistralLarge4TextMoE` (L558) … 7 more top-level declarations. |
| [`tests/models/mistral_large4/__init__.py`](../../../../OSS/transformers/tests/models/mistral_large4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mistral_large4/test_modeling_mistral_large4.py`#L45](../../../../OSS/transformers/tests/models/mistral_large4/test_modeling_mistral_large4.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `indexer_leaky_relu` (L45), `MistralLarge4VisionText2TextModelTester` (L61), `MistralLarge4ModelTest` (L107). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
