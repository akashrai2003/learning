# English docs: Authoring And Model Architecture

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

These top-level English documentation pages form a learner-facing topic cluster. Each page’s heading and first paragraph are indexed in the file map; trace its code examples to the matching implementation and test suites.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/add_new_model.md`#L16](../../../../OSS/transformers/docs/source/en/add_new_model.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Legacy model contribution` (L16), `Transformers overview` (L35), `Model and configuration` (L52), `Code style` (L75), `New model addition issue` (L87), `Dev environment` (L111). |
| [`docs/source/en/auto_docstring.md`#L17](../../../../OSS/transformers/docs/source/en/auto_docstring.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Auto-generating docstrings` (L17), `@auto_docstring` (L21), `Usage` (L42), `Model classes` (L46), `Config classes` (L116), `Processor classes` (L156). |
| [`docs/source/en/backbones.md`#L17](../../../../OSS/transformers/docs/source/en/backbones.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Backbones` (L17), `Backbone classes` (L35), `instantiate backbone configuration` (L87), `load backbone in model` (L89), `attach backbone to model head` (L91), `timm backbones` (L98). |
| [`docs/source/en/custom_models.md`#L17](../../../../OSS/transformers/docs/source/en/custom_models.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Customizing models` (L17), `Configuration` (L26), `Model` (L84), `AutoClass` (L194), `Upload` (L213). |
| [`docs/source/en/fusion_mapping.md`#L17](../../../../OSS/transformers/docs/source/en/fusion_mapping.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Fusion mapping (experimental feature)` (L17), `Quick start` (L29), `How it works` (L46), `Current fusion families` (L61), `Extending fusion mapping` (L75), `Internal API` (L91). |
| [`docs/source/en/how_to_hack_models.md`#L16](../../../../OSS/transformers/docs/source/en/how_to_hack_models.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Customizing model components` (L16), `Attention class` (L37), `replace the attention class the vision layers instantiate` (L114), `load the pretrained SAM model, the hook splits the qkv weights during loading` (L117), `LoRA` (L121). |
| [`docs/source/en/model_memory_anatomy.md`#L17](../../../../OSS/transformers/docs/source/en/model_memory_anatomy.md#L17) | Copyright 2023 The HuggingFace Team. All rights reserved. **Headings:** `GPU memory usage` (L17), `Tensors` (L50), `Ops` (L68), `Next steps` (L78). |
| [`docs/source/en/model_output_tracing.md`#L1](../../../../OSS/transformers/docs/source/en/model_output_tracing.md#L1) | Every model's `forward()` method used to manually resolve `None` flags like `output_attentions` from config defaults, accumulate per-layer attention weights and hidden states into tuples, and convert [`ModelOutput`] data **Headings:** `Tracing model intermediate outputs` (L1), `Capture only the hidden states you need` (L10), `29` (L23), `[0, 27]` (L25), `Declare which submodules to capture` (L37), `Map output fields to submodules` (L47). |
| [`docs/source/en/modeling_rules.md`#L14](../../../../OSS/transformers/docs/source/en/modeling_rules.md#L14) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Model structure rules` (L14), `Running the checker` (L23), `Fixing a violation` (L36), `Rules reference` (L56), `TRF002` (L62), `TRF003` (L72). |
| [`docs/source/en/models.md`#L17](../../../../OSS/transformers/docs/source/en/models.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Loading models` (L17), `Models and configurations` (L34), `Model classes` (L48), `use the same API for 3 different tasks` (L68), `use the same API to load 3 different models` (L79), `Large models` (L101). |
| [`docs/source/en/models_timeline.md`#L16](../../../../OSS/transformers/docs/source/en/models_timeline.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Models timeline` (L16). |
| [`docs/source/en/modular_transformers.md`#L16](../../../../OSS/transformers/docs/source/en/modular_transformers.md#L16) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Headings:** `Add a model with modular transformers` (L16), `Implementing a modular file` (L27), `Config` (L49), `Norm` (L112), `Attention` (L138), `DecoderLayer` (L165). |
| [`docs/source/en/serialization.md`#L17](../../../../OSS/transformers/docs/source/en/serialization.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Exporting to production` (L17), `ExecuTorch` (L21), `ONNX` (L53), `optimum-cli` (L65), `optimum.onnxruntime` (L98). |
| [`docs/source/en/weightconverter.md`#L17](../../../../OSS/transformers/docs/source/en/weightconverter.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Dynamic weight loading` (L17), `Full loading pipeline` (L31), `Dense models (e.g., Llama)` (L59), `MoE models (e.g., Mixtral)` (L80), `Composite models (e.g., vision-language)` (L93), `Architecture` (L106). |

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

**Coverage note:** these 14 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
