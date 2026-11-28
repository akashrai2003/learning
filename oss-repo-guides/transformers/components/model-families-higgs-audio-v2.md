# Higgs Audio V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/higgs_audio_v2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/higgs_audio_v2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Higgs Audio V2` (L18), `Overview` (L27), `Usage` (L43), `Single-speaker smart voice` (L47), `Multi-speaker smart voice` (L101), `Zero-shot voice cloning` (L172). |
| [`src/transformers/models/higgs_audio_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/higgs_audio_v2/configuration_higgs_audio_v2.py`#L32](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2/configuration_higgs_audio_v2.py#L32) | audio_bos_token_id (`int`, *optional*, defaults to 128013):
    The token ID for the beginning-of-sequence token for audio output.
audio_delay_token_id (`int`, *optional*, defaults to 128014):
    The token ID used for a; key declarations: HiggsAudioV2Config **Declarations:** `HiggsAudioV2Config` (L32). |
| [`src/transformers/models/higgs_audio_v2/convert_higgs_audio_v2_to_hf.py`#L50](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2/convert_higgs_audio_v2_to_hf.py#L50) | Python implementation/support module; key declarations: convert_key, convert_model, create_processor, main **Declarations:** `convert_key` (L50), `convert_model` (L56), `create_processor` (L134), `main` (L167). |
| [`src/transformers/models/higgs_audio_v2/generation_higgs_audio_v2.py`#L58](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2/generation_higgs_audio_v2.py#L58) | [`LogitsProcessor`] for Higgs Audio V2 text-to-speech model to handle codebook delay pattern.

<Tip warning={true}>

This logits processor is exclusively compatible with
[Higgs Audio V2](https://huggingface.co/docs/trans; key declarations: HiggsAudioV2DelayPatternLogitsProcessor, HiggsAudioV2GenerationOutput, HiggsAudioV2GenerationMixin **Declarations:** `HiggsAudioV2DelayPatternLogitsProcessor` (L58), `HiggsAudioV2GenerationOutput` (L164), `HiggsAudioV2GenerationMixin` (L200). |
| [`src/transformers/models/higgs_audio_v2/modeling_higgs_audio_v2.py`#L47](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2/modeling_higgs_audio_v2.py#L47) | Rotates half the hidden dims of the input.; key declarations: HiggsAudioV2MLP, HiggsAudioV2RMSNorm, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, HiggsAudioV2Attention, HiggsAudioV2DecoderLayer **Declarations:** `HiggsAudioV2MLP` (L47), `HiggsAudioV2RMSNorm` (L64), `rotate_half` (L84), `apply_rotary_pos_emb` (L92), `repeat_kv` (L117), `eager_attention_forward` (L129), `HiggsAudioV2Attention` (L155), `HiggsAudioV2DecoderLayer` (L223), `HiggsAudioV2Embeddings` (L294), `HiggsAudioV2PreTrainedModel` (L309), `HiggsAudioV2RotaryEmbedding` (L334), `HiggsAudioV2Model` (L381) … 1 more top-level declarations. |
| [`src/transformers/models/higgs_audio_v2/modular_higgs_audio_v2.py`#L45](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2/modular_higgs_audio_v2.py#L45) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `HiggsAudioV2Config` (L45), `HiggsAudioV2MLP` (L102), `HiggsAudioV2RMSNorm` (L106), `HiggsAudioV2DecoderLayer` (L110), `HiggsAudioV2Embeddings` (L174), `HiggsAudioV2PreTrainedModel` (L181), `HiggsAudioV2Model` (L191), `HiggsAudioV2ForConditionalGeneration` (L378). |
| [`src/transformers/models/higgs_audio_v2/processing_higgs_audio_v2.py`#L41](../../../../OSS/transformers/src/transformers/models/higgs_audio_v2/processing_higgs_audio_v2.py#L41) | Constructs a Higgs Audio processor which wraps a [`DacFeatureExtractor`], a [`AutoTokenizer`],
and a [`HiggsAudioV2TokenizerModel`] into a single processor. It inherits, the audio feature extraction, tokenizer,
and audio; key declarations: HiggsAudioV2Processor **Declarations:** `HiggsAudioV2Processor` (L41). |
| [`tests/models/higgs_audio_v2/__init__.py`](../../../../OSS/transformers/tests/models/higgs_audio_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/higgs_audio_v2/test_modeling_higgs_audio_v2.py`#L49](../../../../OSS/transformers/tests/models/higgs_audio_v2/test_modeling_higgs_audio_v2.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `HiggsAudioV2ModelTester` (L49), `HiggsAudioV2ModelTest` (L196), `HiggsAudioV2ForConditionalGenerationIntegrationTest` (L494). |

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
