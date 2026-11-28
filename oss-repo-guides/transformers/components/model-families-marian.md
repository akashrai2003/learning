# Marian model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/marian.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/marian.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MarianMT` (L25), `Notes` (L65), `Model trained on multiple source languages → multiple target languages` (L76), `Example: multilingual to Arabic (arb)` (L77), `Prepend the desired output language code (3-letter ISO 639-3)` (L82), `Tokenize and translate` (L85). |
| [`src/transformers/models/marian/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/marian/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/marian/configuration_marian.py`#L24](../../../../OSS/transformers/src/transformers/models/marian/configuration_marian.py#L24) | Marian model configuration; key declarations: MarianConfig **Declarations:** `MarianConfig` (L24). |
| [`src/transformers/models/marian/convert_marian_tatoeba_to_pytorch.py`#L42](../../../../OSS/transformers/src/transformers/models/marian/convert_marian_tatoeba_to_pytorch.py#L42) | Convert Tatoeba-Challenge models to huggingface format.

Steps:

    1. Convert numpy state dict to hf format (same code as OPUS-MT-Train conversion).
    2. Rename opus model to huggingface format. This means replace ea; key declarations: TatoebaConverter, l2front_matter, dedup **Declarations:** `TatoebaConverter` (L42), `l2front_matter` (L1303), `dedup` (L1307). |
| [`src/transformers/models/marian/convert_marian_to_pytorch.py`#L33](../../../../OSS/transformers/src/transformers/models/marian/convert_marian_to_pytorch.py#L33) | Find models that can accept src_lang as input and return tgt_lang as output.; key declarations: remove_suffix, remove_prefix, convert_encoder_layer, load_layers_, find_pretrained_model, add_emb_entries, _cast_yaml_str, cast_marian_config **Declarations:** `remove_suffix` (L33), `remove_prefix` (L39), `convert_encoder_layer` (L45), `load_layers_` (L56), `find_pretrained_model` (L63), `add_emb_entries` (L75), `_cast_yaml_str` (L84), `cast_marian_config` (L96), `load_config_from_state_dict` (L103), `find_model_file` (L111), `convert_opus_name_to_hf_name` (L165), `convert_hf_name_to_opus_name` (L172) … 12 more top-level declarations. |
| [`src/transformers/models/marian/modeling_marian.py`#L57](../../../../OSS/transformers/src/transformers/models/marian/modeling_marian.py#L57) | Generated/copy-linked implementation from `transformers.models.bart.modeling_bart.shift_tokens_right`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.bart.modeling_bart.shift_tokens_right`. **Declarations:** `shift_tokens_right` (L57), `MarianSinusoidalPositionalEmbedding` (L73), `eager_attention_forward` (L107), `MarianAttention` (L136), `MarianEncoderLayer` (L255), `MarianDecoderLayer` (L307), `MarianPreTrainedModel` (L391), `MarianEncoder` (L420), `MarianDecoder` (L503), `MarianModel` (L621), `MarianMTModel` (L798), `MarianDecoderWrapper` (L999) … 1 more top-level declarations. |
| [`src/transformers/models/marian/tokenization_marian.py`#L45](../../../../OSS/transformers/src/transformers/models/marian/tokenization_marian.py#L45) | Construct a Marian tokenizer. Based on [SentencePiece](https://github.com/google/sentencepiece).

This tokenizer inherits from [`PreTrainedTokenizer`] which contains most of the main methods. Users should refer to
this s; key declarations: MarianTokenizer, load_spm, save_json, load_json **Declarations:** `MarianTokenizer` (L45), `load_spm` (L410), `save_json` (L416), `load_json` (L421). |
| [`tests/models/marian/__init__.py`](../../../../OSS/transformers/tests/models/marian/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/marian/test_modeling_marian.py`#L56](../../../../OSS/transformers/tests/models/marian/test_modeling_marian.py#L56) | Test/support module; exercises TestMarian_EN_DE_More, TestMarian_EN_FR, TestMarian_FR_EN, TestMarian_RU_FR, TestMarian_MT_EN, TestMarian_en_zh, TestMarian_en_ROMANCE **Declarations:** `prepare_marian_inputs_dict` (L56), `MarianModelTester` (L76), `MarianModelTest` (L203), `assert_tensors_close` (L330), `_long_tensor` (L349), `MarianIntegrationTest` (L356), `TestMarian_EN_DE_More` (L426), `TestMarian_EN_FR` (L475), `TestMarian_FR_EN` (L494), `TestMarian_RU_FR` (L513), `TestMarian_MT_EN` (L526), `TestMarian_en_zh` (L541) … 4 more top-level declarations. |
| [`tests/models/marian/test_tokenization_marian.py`#L39](../../../../OSS/transformers/tests/models/marian/test_tokenization_marian.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MarianTokenizationTest` (L39). |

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
