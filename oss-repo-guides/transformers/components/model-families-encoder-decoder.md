# Encoder Decoder model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 6

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/encoder-decoder.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/encoder-decoder.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Encoder Decoder Models` (L24), `Notes` (L56), `the forward function automatically creates the correct decoder_input_ids` (L95), `Load a pre-trained translation model` (L118), `Input sentence to translate` (L123), `Encode the input text` (L126). |
| [`src/transformers/models/encoder_decoder/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/encoder_decoder/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/encoder_decoder/configuration_encoder_decoder.py`#L29](../../../../OSS/transformers/src/transformers/models/encoder_decoder/configuration_encoder_decoder.py#L29) | Examples:

```python
>>> from transformers import BertConfig, EncoderDecoderConfig, EncoderDecoderModel

>>> # Initializing a BERT google-bert/bert-base-uncased style configuration
>>> config_encoder = BertConfig()
>>> c; key declarations: EncoderDecoderConfig **Declarations:** `EncoderDecoderConfig` (L29). |
| [`src/transformers/models/encoder_decoder/modeling_encoder_decoder.py`#L47](../../../../OSS/transformers/src/transformers/models/encoder_decoder/modeling_encoder_decoder.py#L47) | Classes to support Encoder-Decoder architectures; key declarations: shift_tokens_right, EncoderDecoderModel **Declarations:** `shift_tokens_right` (L47), `EncoderDecoderModel` (L66). |
| [`tests/models/encoder_decoder/__init__.py`](../../../../OSS/transformers/tests/models/encoder_decoder/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/encoder_decoder/test_modeling_encoder_decoder.py`#L62](../../../../OSS/transformers/tests/models/encoder_decoder/test_modeling_encoder_decoder.py#L62) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EncoderDecoderMixin` (L62), `BertEncoderDecoderModelTest` (L666), `BertGenerationEncoderDecoderModelTest` (L798), `RoBertaEncoderDecoderModelTest` (L888), `GPT2EncoderDecoderModelTest` (L943), `ProphetNetEncoderDecoderModelTest` (L1038), `BartEncoderDecoderModelTest` (L1095), `EncoderDecoderModelTest` (L1152). |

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

**Coverage note:** these 6 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
