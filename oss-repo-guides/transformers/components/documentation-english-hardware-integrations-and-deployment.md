# English docs: Hardware Integrations And Deployment

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 15

## Component responsibility

These top-level English documentation pages form a learner-facing topic cluster. Each page’s heading and first paragraph are indexed in the file map; trace its code examples to the matching implementation and test suites.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/amd_gpu.md`#L17](../../../../OSS/transformers/docs/source/en/amd_gpu.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `AMD GPU` (L17), `Installation` (L21), `Select and order GPUs` (L55), `Run inference` (L67), `Choose an attention backend` (L88), `Use Hub kernels` (L117). |
| [`docs/source/en/apple_silicon.md`#L17](../../../../OSS/transformers/docs/source/en/apple_silicon.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Apple Silicon` (L17), `Choose an attention backend` (L31), `Run inference` (L46), `Serve a model` (L63), `Quantize models` (L91), `Train with Trainer` (L101). |
| [`docs/source/en/aws_trainium.md`#L17](../../../../OSS/transformers/docs/source/en/aws_trainium.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `AWS Trainium` (L17), `Installation` (L21), `Run inference` (L33), `leave the inputs on CPU` (L47), `Train with Trainer` (L61), `Compile the model` (L74). |
| [`docs/source/en/community.md`#L5](../../../../OSS/transformers/docs/source/en/community.md#L5) | rendered properly in your Markdown viewer. **Headings:** `Community` (L5), `Community resources` (L9), `Community notebooks` (L15). |
| [`docs/source/en/cpu.md`#L16](../../../../OSS/transformers/docs/source/en/cpu.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `CPU` (L16), `Run inference` (L20), `Train with Trainer` (L31), `Tune CPU performance` (L108), `Next steps` (L114). |
| [`docs/source/en/deepspeed.md`#L17](../../../../OSS/transformers/docs/source/en/deepspeed.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DeepSpeed ZeRO` (L17), `Installation` (L43), `Configure` (L54), `DeepSpeed launcher` (L97), `torchrun` (L100), `Accelerate` (L103). |
| [`docs/source/en/deepspeed_alst.md`#L17](../../../../OSS/transformers/docs/source/en/deepspeed_alst.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Ulysses sequence parallelism` (L17), `Configure` (L42), `Combining with data parallelism` (L136), `Next steps` (L154). |
| [`docs/source/en/google_tpu.md`#L17](../../../../OSS/transformers/docs/source/en/google_tpu.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Google TPU` (L17), `Installation` (L21), `Run inference` (L33), `leave the inputs on CPU` (L47), `Tensor parallelism` (L61), `leave the inputs on CPU` (L76). |
| [`docs/source/en/hardware.md`#L17](../../../../OSS/transformers/docs/source/en/hardware.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Hardware` (L17), `Find your hardware` (L24), `How Transformers picks a device` (L46), `Training` (L50), `Inference` (L54). |
| [`docs/source/en/intel_gaudi.md`#L17](../../../../OSS/transformers/docs/source/en/intel_gaudi.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Intel Gaudi` (L17), `Installation` (L21), `Select devices` (L41), `Run inference` (L51), `Quantize models` (L66), `Train with Trainer` (L72). |
| [`docs/source/en/intel_gpu.md`#L17](../../../../OSS/transformers/docs/source/en/intel_gpu.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Intel GPU` (L17), `Installation` (L21), `Select and order XPUs` (L41), `Choose an attention backend` (L59), `Run inference` (L80), `Use Hub kernels` (L97). |
| [`docs/source/en/nvidia_gpu.md`#L17](../../../../OSS/transformers/docs/source/en/nvidia_gpu.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `NVIDIA GPU` (L17), `Installation` (L21), `Select and order GPUs` (L39), `Choose an attention backend` (L67), `Run inference` (L88), `Use Hub kernels` (L105). |
| [`docs/source/en/perf_infer_gpu_multi.md`#L16](../../../../OSS/transformers/docs/source/en/perf_infer_gpu_multi.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Tensor parallelism for inference` (L16), `Partitioning a model` (L31), `model_id = "meta-llama/Llama-4-Scout-17B-16E-Instruct" # better to visualize all the possible strategies` (L47), `distributed run` (L60), `Partitioning strategies` (L102), `Packed strategies` (L144). |
| [`docs/source/en/perf_train_gpu_many.md`#L16](../../../../OSS/transformers/docs/source/en/perf_train_gpu_many.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Parallelism methods` (L16), `Scalability strategy` (L24), `Data parallelism` (L36), `DataParallel` (L44), `DistributedDataParallel` (L54), `ZeRO data parallelism` (L64). |
| [`docs/source/en/pipeline_gradio.md`#L17](../../../../OSS/transformers/docs/source/en/pipeline_gradio.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Machine learning apps` (L17). |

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

**Coverage note:** these 15 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
