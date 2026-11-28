# Dpr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/dpr.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/dpr.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DPR` (L18), `Overview` (L24), `Usage tips` (L42), `DPRConfig` (L50), `DPRContextEncoderTokenizer` (L54), `DPRContextEncoderTokenizerFast` (L58). |
| [`src/transformers/models/dpr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/dpr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/dpr/configuration_dpr.py`#L24](../../../../OSS/transformers/src/transformers/models/dpr/configuration_dpr.py#L24) | DPR model configuration; key declarations: DPRConfig **Declarations:** `DPRConfig` (L24). |
| [`src/transformers/models/dpr/convert_dpr_original_checkpoint_to_pytorch.py`#L30](../../../../OSS/transformers/src/transformers/models/dpr/convert_dpr_original_checkpoint_to_pytorch.py#L30) | Python implementation/support module; key declarations: load_states_from_checkpoint, DPRState, DPRContextEncoderState, DPRQuestionEncoderState, DPRReaderState, convert **Declarations:** `load_states_from_checkpoint` (L30), `DPRState` (L38), `DPRContextEncoderState` (L57), `DPRQuestionEncoderState` (L75), `DPRReaderState` (L93), `convert` (L110). |
| [`src/transformers/models/dpr/modeling_dpr.py`#L46](../../../../OSS/transformers/src/transformers/models/dpr/modeling_dpr.py#L46) | PyTorch DPR model for Open Domain Question Answering.; key declarations: DPRContextEncoderOutput, DPRQuestionEncoderOutput, DPRReaderOutput, DPRPreTrainedModel, DPREncoder, DPRSpanPredictor, DPRPretrainedContextEncoder, DPRPretrainedQuestionEncoder **Declarations:** `DPRContextEncoderOutput` (L46), `DPRQuestionEncoderOutput` (L65), `DPRReaderOutput` (L84), `DPRPreTrainedModel` (L103), `DPREncoder` (L108), `DPRSpanPredictor` (L165), `DPRPretrainedContextEncoder` (L228), `DPRPretrainedQuestionEncoder` (L237), `DPRPretrainedReader` (L246), `DPRContextEncoder` (L265), `DPRQuestionEncoder` (L371), `DPRReader` (L478). |
| [`src/transformers/models/dpr/tokenization_dpr.py`#L28](../../../../OSS/transformers/src/transformers/models/dpr/tokenization_dpr.py#L28) | Tokenization classes for DPR.; key declarations: DPRContextEncoderTokenizer, DPRQuestionEncoderTokenizer, CustomDPRReaderTokenizerMixin, DPRReaderTokenizer **Declarations:** `DPRContextEncoderTokenizer` (L28), `DPRQuestionEncoderTokenizer` (L45), `CustomDPRReaderTokenizerMixin` (L138), `DPRReaderTokenizer` (L311). |
| [`src/transformers/models/dpr/tokenization_dpr_fast.py`#L29](../../../../OSS/transformers/src/transformers/models/dpr/tokenization_dpr_fast.py#L29) | Tokenization classes for DPR.; key declarations: DPRContextEncoderTokenizerFast, DPRQuestionEncoderTokenizerFast, CustomDPRReaderTokenizerMixin, DPRReaderTokenizerFast **Declarations:** `DPRContextEncoderTokenizerFast` (L29), `DPRQuestionEncoderTokenizerFast` (L43), `CustomDPRReaderTokenizerMixin` (L131), `DPRReaderTokenizerFast` (L301). |
| [`tests/models/dpr/__init__.py`](../../../../OSS/transformers/tests/models/dpr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/dpr/test_modeling_dpr.py`#L34](../../../../OSS/transformers/tests/models/dpr/test_modeling_dpr.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DPRModelTester` (L34), `DPRModelTest` (L159), `DPRModelIntegrationTest` (L234). |
| [`tests/models/dpr/test_tokenization_dpr.py`#L32](../../../../OSS/transformers/tests/models/dpr/test_tokenization_dpr.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DPREncoderTokenizationTesterMixin` (L32), `DPRContextEncoderTokenizationTest` (L44), `DPRQuestionEncoderTokenizationTest` (L50), `DPRReaderTokenizationTest` (L56). |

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
