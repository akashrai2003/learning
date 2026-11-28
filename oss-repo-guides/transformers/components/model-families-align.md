# Align model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/align.md`#L23](../../../../OSS/transformers/docs/source/en/model_doc/align.md#L23) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ALIGN` (L23), `Notes` (L98), `Resources` (L150), `AlignConfig` (L154), `AlignTextConfig` (L158), `AlignVisionConfig` (L162). |
| [`src/transformers/models/align/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/align/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/align/configuration_align.py`#L29](../../../../OSS/transformers/src/transformers/models/align/configuration_align.py#L29) | ALIGN model configuration; key declarations: AlignTextConfig, AlignVisionConfig, AlignConfig **Declarations:** `AlignTextConfig` (L29), `AlignVisionConfig` (L68), `AlignConfig` (L160). |
| [`src/transformers/models/align/convert_align_tf_to_hf.py`#L44](../../../../OSS/transformers/src/transformers/models/align/convert_align_tf_to_hf.py#L44) | Convert ALIGN checkpoints from the original repository.; key declarations: preprocess, get_align_config, prepare_img, get_processor, rename_keys, replace_params, convert_align_checkpoint **Declarations:** `preprocess` (L44), `get_align_config` (L50), `prepare_img` (L64), `get_processor` (L71), `rename_keys` (L87), `replace_params` (L259), `convert_align_checkpoint` (L287). |
| [`src/transformers/models/align/modeling_align.py`#L52](../../../../OSS/transformers/src/transformers/models/align/modeling_align.py#L52) | PyTorch ALIGN model.; key declarations: AlignVisionModelOutput, AlignTextModelOutput, AlignOutput, contrastive_loss, align_loss, round_filters, correct_pad, AlignVisionEmbeddings **Declarations:** `AlignVisionModelOutput` (L52), `AlignTextModelOutput` (L69), `AlignOutput` (L83), `contrastive_loss` (L120), `align_loss` (L124), `round_filters` (L131), `correct_pad` (L147), `AlignVisionEmbeddings` (L168), `AlignVisionDepthwiseConv2d` (L194), `AlignVisionExpansionLayer` (L221), `AlignVisionDepthwiseLayer` (L248), `AlignVisionSqueezeExciteLayer` (L288) … 12 more top-level declarations. |
| [`src/transformers/models/align/processing_align.py`#L24](../../../../OSS/transformers/src/transformers/models/align/processing_align.py#L24) | Image/Text processor class for ALIGN; key declarations: AlignProcessor **Declarations:** `AlignProcessor` (L24). |
| [`tests/models/align/__init__.py`](../../../../OSS/transformers/tests/models/align/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/align/test_modeling_align.py`#L51](../../../../OSS/transformers/tests/models/align/test_modeling_align.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AlignVisionModelTester` (L51), `AlignVisionModelTest` (L125), `AlignTextModelTester` (L234), `AlignTextModelTest` (L332), `AlignModelTester` (L377), `AlignModelTest` (L430), `prepare_img` (L507), `AlignModelIntegrationTest` (L515). |
| [`tests/models/align/test_processing_align.py`#L28](../../../../OSS/transformers/tests/models/align/test_processing_align.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AlignProcessorTest` (L28). |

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
