# Encodec model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/encodec.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/encodec.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `EnCodec` (L18), `Overview` (L21), `Usage example` (L32), ``encoder_outputs.audio_codes` contains discrete codes` (L51), `or the equivalent with a forward pass` (L53), `EncodecConfig` (L57). |
| [`src/transformers/models/encodec/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/encodec/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/encodec/configuration_encodec.py`#L27](../../../../OSS/transformers/src/transformers/models/encodec/configuration_encodec.py#L27) | EnCodec model configuration; key declarations: EncodecConfig **Declarations:** `EncodecConfig` (L27). |
| [`src/transformers/models/encodec/convert_encodec_checkpoint_to_pytorch.py`#L141](../../../../OSS/transformers/src/transformers/models/encodec/convert_encodec_checkpoint_to_pytorch.py#L141) | Convert EnCodec checkpoints.; key declarations: set_recursively, should_ignore, recursively_load_weights, convert_checkpoint **Declarations:** `set_recursively` (L141), `should_ignore` (L192), `recursively_load_weights` (L206), `convert_checkpoint` (L278). |
| [`src/transformers/models/encodec/feature_extraction_encodec.py`#L26](../../../../OSS/transformers/src/transformers/models/encodec/feature_extraction_encodec.py#L26) | Feature extractor class for EnCodec.; key declarations: EncodecFeatureExtractor **Declarations:** `EncodecFeatureExtractor` (L26). |
| [`src/transformers/models/encodec/modeling_encodec.py`#L40](../../../../OSS/transformers/src/transformers/models/encodec/modeling_encodec.py#L40) | PyTorch EnCodec model.; key declarations: EncodecOutput, EncodecEncoderOutput, EncodecDecoderOutput, EncodecConv1d, EncodecConvTranspose1d, EncodecLSTM, EncodecResnetBlock, EncodecEncoder **Declarations:** `EncodecOutput` (L40), `EncodecEncoderOutput` (L54), `EncodecDecoderOutput` (L73), `EncodecConv1d` (L82), `EncodecConvTranspose1d` (L179), `EncodecLSTM` (L236), `EncodecResnetBlock` (L252), `EncodecEncoder` (L285), `EncodecDecoder` (L316), `EncodecEuclideanCodebook` (L350), `EncodecVectorQuantization` (L386), `EncodecResidualVectorQuantizer` (L406) … 2 more top-level declarations. |
| [`tests/models/encodec/__init__.py`](../../../../OSS/transformers/tests/models/encodec/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/encodec/test_feature_extraction_encodec.py`#L34](../../../../OSS/transformers/tests/models/encodec/test_feature_extraction_encodec.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EnCodecFeatureExtractionTester` (L34), `EnCodecFeatureExtractionTest` (L84). |
| [`tests/models/encodec/test_modeling_encodec.py`#L46](../../../../OSS/transformers/tests/models/encodec/test_modeling_encodec.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_inputs_dict` (L46), `EncodecModelTester` (L65), `EncodecModelTest` (L140), `EncodecIntegrationTest` (L1082). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
