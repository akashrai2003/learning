# Nougat model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nougat.md`#L17](../../../../OSS/transformers/docs/source/en/model_doc/nougat.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with the **Headings:** `Nougat` (L17), `Overview` (L20), `Usage tips` (L38), `Inference` (L45), `prepare PDF image for the model` (L70), `generate transcription (here we only generate 30 tokens)` (L75). |
| [`src/transformers/models/nougat/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nougat/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nougat/configuration_nougat.py`#L28](../../../../OSS/transformers/src/transformers/models/nougat/configuration_nougat.py#L28) | Examples:

```python
>>> from transformers import NougatConfig, VisionEncoderDecoderModel

>>> # Initializing a Nougat configuration
>>> config = NougatConfig()

>>> # Initializing a VisionEncoderDecoder model (with rand; key declarations: NougatConfig **Declarations:** `NougatConfig` (L28). |
| [`src/transformers/models/nougat/convert_nougat_to_hf.py`#L38](../../../../OSS/transformers/src/transformers/models/nougat/convert_nougat_to_hf.py#L38) | Generated/copy-linked implementation from `transformers.models.donut.convert_donut_to_pytorch.rename_key`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.donut.convert_donut_to_pytorch.rename_key`. **Declarations:** `get_configs` (L38), `rename_key` (L67), `convert_state_dict` (L101), `convert_nougat_checkpoint` (L141). |
| [`src/transformers/models/nougat/image_processing_nougat.py`#L41](../../../../OSS/transformers/src/transformers/models/nougat/image_processing_nougat.py#L41) | Image processor class for Nougat.; key declarations: NougatImageProcessorKwargs, NougatImageProcessor **Declarations:** `NougatImageProcessorKwargs` (L41), `NougatImageProcessor` (L57). |
| [`src/transformers/models/nougat/image_processing_pil_nougat.py`#L43](../../../../OSS/transformers/src/transformers/models/nougat/image_processing_pil_nougat.py#L43) | Image processor class for Nougat.; key declarations: NougatImageProcessorKwargs, NougatImageProcessorPil **Declarations:** `NougatImageProcessorKwargs` (L43), `NougatImageProcessorPil` (L59). |
| [`src/transformers/models/nougat/processing_nougat.py`#L24](../../../../OSS/transformers/src/transformers/models/nougat/processing_nougat.py#L24) | Processor class for Nougat.; key declarations: NougatProcessor **Declarations:** `NougatProcessor` (L24). |
| [`src/transformers/models/nougat/tokenization_nougat.py`#L42](../../../../OSS/transformers/src/transformers/models/nougat/tokenization_nougat.py#L42) | Tokenizer class for Nougat.; key declarations: markdown_compatible, normalize_list_like_lines, find_next_punctuation, truncate_repetitions, remove_numbers, get_slices, remove_slice_from_lines, NougatTokenizer **Declarations:** `markdown_compatible` (L42), `normalize_list_like_lines` (L84), `find_next_punctuation` (L135), `truncate_repetitions` (L153), `remove_numbers` (L221), `get_slices` (L233), `remove_slice_from_lines` (L282), `NougatTokenizer` (L347). |
| [`tests/models/nougat/__init__.py`](../../../../OSS/transformers/tests/models/nougat/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nougat/test_image_processing_nougat.py`#L36](../../../../OSS/transformers/tests/models/nougat/test_image_processing_nougat.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NougatImageProcessingTester` (L36), `NougatImageProcessingTest` (L61). |
| [`tests/models/nougat/test_tokenization_nougat.py`#L25](../../../../OSS/transformers/tests/models/nougat/test_tokenization_nougat.py#L25) | Test/support module; exercises TestNormalizeListLikeLines **Declarations:** `NougatTokenizationTest` (L25), `MarkdownCompatibleTest` (L35), `TestNormalizeListLikeLines` (L72), `NougatPostProcessingTest` (L90). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
