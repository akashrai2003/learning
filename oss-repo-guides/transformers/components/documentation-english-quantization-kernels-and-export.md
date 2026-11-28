# English docs: Quantization Kernels And Export

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

These top-level English documentation pages form a learner-facing topic cluster. Each page’s heading and first paragraph are indexed in the file map; trace its code examples to the matching implementation and test suites.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/exporters.md`#L17](../../../../OSS/transformers/docs/source/en/exporters.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Exporters` (L17), `Installation` (L84), `Export a model` (L142), `run the exported graph directly` (L163), `save, then load and run on ONNX Runtime` (L182), `save for on-device deployment` (L210). |
| [`docs/source/en/exporters_extend.md`#L17](../../../../OSS/transformers/docs/source/en/exporters_extend.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Extending the exporters` (L17), `Patches and fixes` (L26), `Add a patch` (L48), `Stage reference` (L76), `DynamoExporter` (L81), `OnnxExporter` (L98). |
| [`docs/source/en/exporters_quantization.md`#L17](../../../../OSS/transformers/docs/source/en/exporters_quantization.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Quantizing exports` (L17), `PT2E` (L60), `ONNX Runtime` (L114), `NNCF` (L130), `OpenVINO: int8 activations and weights, or weight-only int4` (L153), `ONNX: weight-only int4, as ONNX Runtime's `MatMulNBits`` (L156). |
| [`docs/source/en/kernels.md`#L17](../../../../OSS/transformers/docs/source/en/kernels.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Kernels for training` (L17), `Hub kernels` (L21), `Liger` (L40), `Next steps` (L79). |
| [`docs/source/en/perf_torch_compile.md`#L16](../../../../OSS/transformers/docs/source/en/perf_torch_compile.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `torch.compile for inference` (L16), `Modes` (L34), `Fullgraph` (L49), `Benchmarks` (L60), `Next steps` (L73). |
| [`docs/source/en/perplexity.md`#L17](../../../../OSS/transformers/docs/source/en/perplexity.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Perplexity of fixed-length models` (L17), `Calculating PPL with fixed-length models` (L36), `Example: Calculating perplexity with GPT-2 in 🤗 Transformers` (L70). |
| [`docs/source/en/torch_compile.md`#L16](../../../../OSS/transformers/docs/source/en/torch_compile.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `torch.compile for training` (L16), `Backend` (L33), `Compile mode` (L39), `Next steps` (L50). |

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
