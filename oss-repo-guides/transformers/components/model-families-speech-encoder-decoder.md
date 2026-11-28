# Speech Encoder Decoder model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/speech-encoder-decoder.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/speech-encoder-decoder.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Speech Encoder Decoder Models` (L18), `Randomly initializing `SpeechEncoderDecoderModel` from model configurations` (L35), `Initialising `SpeechEncoderDecoderModel` from a pretrained encoder and a pretrained decoder` (L51), `Loading an existing `SpeechEncoderDecoderModel` checkpoint and perform inference` (L67), `load a fine-tuned speech translation model and corresponding processor` (L78), `let's perform inference on a piece of English speech (which we'll translate to German)` (L82). |
| [`src/transformers/models/speech_encoder_decoder/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/speech_encoder_decoder/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/speech_encoder_decoder/configuration_speech_encoder_decoder.py`#L29](../../../../OSS/transformers/src/transformers/models/speech_encoder_decoder/configuration_speech_encoder_decoder.py#L29) | Examples:

```python
>>> from transformers import BertConfig, Wav2Vec2Config, SpeechEncoderDecoderConfig, SpeechEncoderDecoderModel

>>> # Initializing a Wav2Vec2 & BERT style configuration
>>> config_encoder = Wav2Vec2C; key declarations: SpeechEncoderDecoderConfig **Declarations:** `SpeechEncoderDecoderConfig` (L29). |
| [`src/transformers/models/speech_encoder_decoder/convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py`#L67](../../../../OSS/transformers/src/transformers/models/speech_encoder_decoder/convert_mbart_wav2vec2_seq2seq_original_to_pytorch.py#L67) | Convert Wav2Vec2 checkpoint.; key declarations: set_recursively, recursively_load_weights_wav2vec2, load_conv_layer, load_adapter, make_linear_from_emb, convert_wav2vec2_checkpoint **Declarations:** `set_recursively` (L67), `recursively_load_weights_wav2vec2` (L95), `load_conv_layer` (L141), `load_adapter` (L181), `make_linear_from_emb` (L235), `convert_wav2vec2_checkpoint` (L243). |
| [`src/transformers/models/speech_encoder_decoder/convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py`#L69](../../../../OSS/transformers/src/transformers/models/speech_encoder_decoder/convert_speech_to_text_wav2vec2_seq2seq_original_to_pytorch.py#L69) | Convert Wav2Vec2 checkpoint.; key declarations: set_recursively, recursively_load_weights_wav2vec2, load_conv_layer, make_linear_from_emb, create_vocab_dict, convert_wav2vec2_checkpoint **Declarations:** `set_recursively` (L69), `recursively_load_weights_wav2vec2` (L97), `load_conv_layer` (L147), `make_linear_from_emb` (L187), `create_vocab_dict` (L194), `convert_wav2vec2_checkpoint` (L213). |
| [`src/transformers/models/speech_encoder_decoder/modeling_speech_encoder_decoder.py`#L36](../../../../OSS/transformers/src/transformers/models/speech_encoder_decoder/modeling_speech_encoder_decoder.py#L36) | Generated/copy-linked implementation from `transformers.models.encoder_decoder.modeling_encoder_decoder.shift_tokens_right`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.encoder_decoder.modeling_encoder_decoder.shift_tokens_right`. **Declarations:** `shift_tokens_right` (L36), `SpeechEncoderDecoderModel` (L55). |
| [`tests/models/speech_encoder_decoder/__init__.py`](../../../../OSS/transformers/tests/models/speech_encoder_decoder/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/speech_encoder_decoder/test_modeling_speech_encoder_decoder.py`#L48](../../../../OSS/transformers/tests/models/speech_encoder_decoder/test_modeling_speech_encoder_decoder.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EncoderDecoderMixin` (L48), `Wav2Vec2BertModelTest` (L511), `Speech2TextBertModelTest` (L575). |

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
