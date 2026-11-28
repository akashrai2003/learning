# Vits model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/vits.md`#L14](../../../../OSS/transformers/docs/source/en/model_doc/vits.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `VITS` (L14), `Extract audio data and sampling rate` (L44), `Save as WAV file` (L48), `display in Colab notebook` (L75), `Notes` (L82), `VitsConfig` (L97). |
| [`src/transformers/models/vits/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/vits/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/vits/configuration_vits.py`#L24](../../../../OSS/transformers/src/transformers/models/vits/configuration_vits.py#L24) | VITS model configuration; key declarations: VitsConfig **Declarations:** `VitsConfig` (L24). |
| [`src/transformers/models/vits/convert_original_checkpoint.py`#L155](../../../../OSS/transformers/src/transformers/models/vits/convert_original_checkpoint.py#L155) | Convert VITS checkpoint.; key declarations: set_recursively, should_ignore, recursively_load_weights, convert_checkpoint **Declarations:** `set_recursively` (L155), `should_ignore` (L194), `recursively_load_weights` (L208), `convert_checkpoint` (L265). |
| [`src/transformers/models/vits/modeling_vits.py`#L45](../../../../OSS/transformers/src/transformers/models/vits/modeling_vits.py#L45) | PyTorch VITS model.; key declarations: VitsModelOutput, VitsTextEncoderOutput, fused_add_tanh_sigmoid_multiply, _unconstrained_rational_quadratic_spline, _rational_quadratic_spline, VitsWaveNet, VitsPosteriorEncoder, HifiGanResidualBlock **Declarations:** `VitsModelOutput` (L45), `VitsTextEncoderOutput` (L69), `fused_add_tanh_sigmoid_multiply` (L84), `_unconstrained_rational_quadratic_spline` (L92), `_rational_quadratic_spline` (L166), `VitsWaveNet` (L304), `VitsPosteriorEncoder` (L384), `HifiGanResidualBlock` (L403), `VitsHifiGan` (L465), `VitsResidualCouplingLayer` (L551), `VitsResidualCouplingBlock` (L578), `VitsDilatedDepthSeparableConv` (L597) … 11 more top-level declarations. |
| [`src/transformers/models/vits/tokenization_vits.py`#L36](../../../../OSS/transformers/src/transformers/models/vits/tokenization_vits.py#L36) | Tokenization class for VITS.; key declarations: has_non_roman_characters, VitsTokenizer **Declarations:** `has_non_roman_characters` (L36), `VitsTokenizer` (L46). |
| [`tests/models/vits/__init__.py`](../../../../OSS/transformers/tests/models/vits/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/vits/test_modeling_vits.py`#L57](../../../../OSS/transformers/tests/models/vits/test_modeling_vits.py#L57) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_config_zero_init` (L57), `VitsModelTester` (L69), `VitsModelTest` (L144), `VitsModelIntegrationTests` (L325). |
| [`tests/models/vits/test_tokenization_vits.py`#L29](../../../../OSS/transformers/tests/models/vits/test_tokenization_vits.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VitsTokenizerTest` (L29). |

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
