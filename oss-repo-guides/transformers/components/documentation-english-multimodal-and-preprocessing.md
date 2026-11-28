# English docs: Multimodal And Preprocessing

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

These top-level English documentation pages form a learner-facing topic cluster. Each page’s heading and first paragraph are indexed in the file map; trace its code examples to the matching implementation and test suites.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/add_audio_processing_components.md`#L17](../../../../OSS/transformers/docs/source/en/add_audio_processing_components.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Add audio processing components` (L17), `Feature extractor` (L24), `Register the classes` (L57), `Testing` (L69), `Next steps` (L104). |
| [`docs/source/en/add_vision_processing_components.md`#L17](../../../../OSS/transformers/docs/source/en/add_vision_processing_components.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Add vision processing components` (L17), `Image processors` (L24), `torchvision` (L30), `PIL` (L61), `Adapted from transformers.models.my_model.image_processing_my_model.MyModelImageProcessorKwargs` (L71), `Add post-processing methods` (L93). |
| [`docs/source/en/custom_tokenizers.md`#L17](../../../../OSS/transformers/docs/source/en/custom_tokenizers.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Customizing tokenizers` (L17), `Training a tokenizer` (L31), `Custom vocabulary` (L70), `Subclassing TokenizersBackend` (L121), `train on new corpus` (L179), `save tokenizer` (L182). |
| [`docs/source/en/fast_tokenizers.md`#L16](../../../../OSS/transformers/docs/source/en/fast_tokenizers.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance **Headings:** `Tokenizers` (L16), `Load a tokenizer` (L33), `Encode and decode` (L72), `Special tokens` (L111), `Batch processing` (L133), `Padding` (L153). |
| [`docs/source/en/feature_extractors.md`#L17](../../../../OSS/transformers/docs/source/en/feature_extractors.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Feature extractors` (L17), `Feature extractor classes` (L40), `Preprocess` (L78), `Padding` (L115), `Truncation` (L147), `Resampling` (L172). |
| [`docs/source/en/image_processors.md`#L17](../../../../OSS/transformers/docs/source/en/image_processors.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Image processors` (L17), `Image processor classes` (L47), `Default: picks torchvision if available, otherwise pil` (L73), `Explicitly request the torchvision backend` (L76), `Explicitly request the PIL backend (only for models that support it)` (L79), `Torchvision backend processors` (L107). |
| [`docs/source/en/multimodal_processing.md`#L16](../../../../OSS/transformers/docs/source/en/multimodal_processing.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Multimodal processors` (L16), `Adding a new processor` (L23), `Adding custom arguments` (L79), `Testing` (L132), `tests/models/my_model_name/test_processor_<my_model_name>.py` (L137). |
| [`docs/source/en/processors.md`#L17](../../../../OSS/transformers/docs/source/en/processors.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Processors` (L17), `Processor classes` (L42), `Save and load a processor` (L85), `Preprocess` (L136). |
| [`docs/source/en/tokenizer_summary.md`#L17](../../../../OSS/transformers/docs/source/en/tokenizer_summary.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Tokenization algorithms` (L17), `Byte pair encoding (BPE)` (L28), `Byte-level BPE` (L62), `Unigram` (L66), `SentencePiece` (L94), `WordPiece` (L108). |
| [`docs/source/en/video_processors.md`#L17](../../../../OSS/transformers/docs/source/en/video_processors.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Video Processor` (L17), `Usage Example` (L27), `Frame sampling` (L54). |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
