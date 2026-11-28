# Nemotron3 5 Asr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nemotron3_5_asr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/nemotron3_5_asr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Nemotron 3.5 ASR` (L18), `Overview` (L20), `Usage` (L24), `Offline transcription` (L26), `Condition on a known language ...` (L63), `... or let the model detect it and keep the emitted <xx-XX> language tag.` (L69). |
| [`src/transformers/models/nemotron3_5_asr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nemotron3_5_asr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nemotron3_5_asr/configuration_nemotron3_5_asr.py`#L23](../../../../OSS/transformers/src/transformers/models/nemotron3_5_asr/configuration_nemotron3_5_asr.py#L23) | vocab_size (`int`, *optional*, defaults to 13088):
    Vocabulary size of the joint network output (including the blank token).
decoder_hidden_size (`int`, *optional*, defaults to 640):
    Hidden size of the LSTM predic; key declarations: Nemotron3_5AsrConfig **Declarations:** `Nemotron3_5AsrConfig` (L23). |
| [`src/transformers/models/nemotron3_5_asr/convert_nemotron3_5_asr_to_hf.py`#L86](../../../../OSS/transformers/src/transformers/models/nemotron3_5_asr/convert_nemotron3_5_asr_to_hf.py#L86) | Convert a NeMo multilingual, prompt-conditioned cache-aware streaming RNN-T checkpoint
(e.g. `nvidia/nemotron-3.5-asr-streaming-0.6b`) to the HuggingFace `Nemotron3_5Asr` format.

Adapted from `convert_nemotron_asr_to_hf; key declarations: convert_key, extract_nemo_archive, _resolve_prompt_conditioning, write_processor, convert_encoder_config, _resolve_transducer_labels, convert_rnnt_config, load_and_convert_rnnt_state_dict **Declarations:** `convert_key` (L86), `extract_nemo_archive` (L92), `_resolve_prompt_conditioning` (L168), `write_processor` (L184), `convert_encoder_config` (L283), `_resolve_transducer_labels` (L359), `convert_rnnt_config` (L377), `load_and_convert_rnnt_state_dict` (L420), `write_rnnt_model` (L441), `main` (L487). |
| [`src/transformers/models/nemotron3_5_asr/generation_nemotron3_5_asr.py`#L22](../../../../OSS/transformers/src/transformers/models/nemotron3_5_asr/generation_nemotron3_5_asr.py#L22) | Python implementation/support module; key declarations: Nemotron3_5AsrRNNTDecoderCache, Nemotron3_5AsrGenerationMixin **Declarations:** `Nemotron3_5AsrRNNTDecoderCache` (L22), `Nemotron3_5AsrGenerationMixin` (L25). |
| [`src/transformers/models/nemotron3_5_asr/modeling_nemotron3_5_asr.py`#L46](../../../../OSS/transformers/src/transformers/models/nemotron3_5_asr/modeling_nemotron3_5_asr.py#L46) | loss (`torch.Tensor`, *optional*, returned when `labels` is provided):
    RNN-T transducer loss.
logits (`torch.Tensor` of shape `(batch_size, encoder_length, decoder_length, vocab_size + 1)`):
    Joint-network scores ; key declarations: Nemotron3_5AsrRNNTOutput, Nemotron3_5AsrPreTrainedModel, Nemotron3_5AsrPromptProjector, Nemotron3_5AsrRNNTDecoder, Nemotron3_5AsrRNNTJointNetwork, Nemotron3_5AsrForRNNT **Declarations:** `Nemotron3_5AsrRNNTOutput` (L46), `Nemotron3_5AsrPreTrainedModel` (L71), `Nemotron3_5AsrPromptProjector` (L123), `Nemotron3_5AsrRNNTDecoder` (L139), `Nemotron3_5AsrRNNTJointNetwork` (L187), `Nemotron3_5AsrForRNNT` (L211). |
| [`src/transformers/models/nemotron3_5_asr/modular_nemotron3_5_asr.py`#L170](../../../../OSS/transformers/src/transformers/models/nemotron3_5_asr/modular_nemotron3_5_asr.py#L170) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Nemotron3_5AsrProcessor` (L170), `Nemotron3_5AsrRNNTOutput` (L312), `Nemotron3_5AsrPreTrainedModel` (L336), `Nemotron3_5AsrPromptProjector` (L344), `Nemotron3_5AsrForRNNT` (L366). |
| [`src/transformers/models/nemotron3_5_asr/processing_nemotron3_5_asr.py`#L171](../../../../OSS/transformers/src/transformers/models/nemotron3_5_asr/processing_nemotron3_5_asr.py#L171) | Python implementation/support module; key declarations: Nemotron3_5AsrProcessor **Declarations:** `Nemotron3_5AsrProcessor` (L171). |
| [`tests/models/nemotron3_5_asr/__init__.py`](../../../../OSS/transformers/tests/models/nemotron3_5_asr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nemotron3_5_asr/test_modeling_nemotron3_5_asr.py`#L49](../../../../OSS/transformers/tests/models/nemotron3_5_asr/test_modeling_nemotron3_5_asr.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Nemotron3_5AsrForRNNTModelTester` (L49), `Nemotron3_5AsrForRNNTModelTest` (L145), `Nemotron3_5AsrForRNNTIntegrationTest` (L266). |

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
