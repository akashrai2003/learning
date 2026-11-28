# English docs: Core Guides And User Workflows

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

These top-level English documentation pages form a learner-facing topic cluster. Each page’s heading and first paragraph are indexed in the file map; trace its code examples to the matching implementation and test suites.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/accelerate.md`#L17](../../../../OSS/transformers/docs/source/en/accelerate.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Accelerate` (L17), `Accelerate config file` (L25), `TrainingArguments` (L66), `Next steps` (L119). |
| [`docs/source/en/add_new_pipeline.md`#L16](../../../../OSS/transformers/docs/source/en/add_new_pipeline.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Adding a new pipeline` (L16), `Design choices` (L22), `Create a pipeline` (L30), `returns 3 most likely labels` (L93), `returns 5 most likely labels by default` (L95), `Register a pipeline` (L99). |
| [`docs/source/en/experts_interface.md`#L16](../../../../OSS/transformers/docs/source/en/experts_interface.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Experts backends` (L16), `Decode-stage switching` (L34), `Set an experts backend` (L40), `{"": "grouped_mm", "text_config": "grouped_mm", "vision_config": "eager"}` (L64), `Backbone-specific experts backend` (L67), `DeepGEMM` (L96). |
| [`docs/source/en/model_sharing.md`#L17](../../../../OSS/transformers/docs/source/en/model_sharing.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Sharing` (L17), `Set up` (L23), `Repository features` (L46), `Uploading a model` (L80), `Trainer` (L86), `PushToHubMixin` (L112). |
| [`docs/source/en/monkey_patching.md`#L17](../../../../OSS/transformers/docs/source/en/monkey_patching.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Monkey patching (experimental feature)` (L17), `Quick start` (L24), `Define your replacement class (must inherit from nn.Module)` (L34), `Register the patch globally (only applies to transformers modeling modules)` (L42), `Load a model - the patch is automatically applied during initialization` (L45), `All LlamaAttention layers in the model are now CustomLlamaAttention instances` (L48). |
| [`docs/source/en/padding_free.md`#L17](../../../../OSS/transformers/docs/source/en/padding_free.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Padding-free training` (L17), `Prepare boundaries with a data collator` (L31), `return_flash_attn_kwargs=True precomputes the sequence boundaries` (L61), `Infer boundaries from position_ids` (L73), `Linear attention and convolution models` (L82), `Next steps` (L107). |
| [`docs/source/en/pipeline_tutorial.md`#L17](../../../../OSS/transformers/docs/source/en/pipeline_tutorial.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Pipeline` (L17), `Tasks` (L55), `Parameters` (L113), `Device` (L119), `Batch inference` (L166), `KeyDataset is a utility that returns the item in the dict returned by the dataset` (L196). |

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

**Coverage note:** these 7 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
