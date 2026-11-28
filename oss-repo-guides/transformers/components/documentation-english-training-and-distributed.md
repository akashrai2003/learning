# English docs: Training And Distributed

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 18

## Component responsibility

These top-level English documentation pages form a learner-facing topic cluster. Each page’s heading and first paragraph are indexed in the file map; trace its code examples to the matching implementation and test suites.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/data_collators.md`#L17](../../../../OSS/transformers/docs/source/en/data_collators.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Data collators` (L17), `DataCollatorWithPadding` (L39), `DataCollatorMixin` (L74), `Next steps` (L121). |
| [`docs/source/en/ddp.md`#L17](../../../../OSS/transformers/docs/source/en/ddp.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DDP` (L17), `4 GPUs on one machine` (L49), `Configure DDP` (L53), `Next steps` (L78). |
| [`docs/source/en/expert_parallelism.md`#L16](../../../../OSS/transformers/docs/source/en/expert_parallelism.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Expert parallelism` (L16), `DistributedConfig` (L20), `Choosing an implementation` (L49), `Adding an implementation` (L63), `Overriding the plans` (L92), `Token dispatch` (L113). |
| [`docs/source/en/fsdp.md`#L17](../../../../OSS/transformers/docs/source/en/fsdp.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `FSDP2` (L17), `Sharding strategies` (L51), `Configure FSDP` (L62), `Evaluate with context parallelism` (L127), `Next steps` (L141). |
| [`docs/source/en/grad_accumulation.md`#L16](../../../../OSS/transformers/docs/source/en/grad_accumulation.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Gradient accumulation` (L16), `Loss scaling` (L45), `Next steps` (L71). |
| [`docs/source/en/grad_checkpointing.md`#L16](../../../../OSS/transformers/docs/source/en/grad_checkpointing.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Gradient checkpointing` (L16), `Partial checkpointing` (L47), `Offloading the saved activations` (L94), `Next steps` (L113). |
| [`docs/source/en/heterogeneous_configurations.md`#L17](../../../../OSS/transformers/docs/source/en/heterogeneous_configurations.md#L17) | Copyright (c) 2026, NVIDIA CORPORATION. All rights reserved. **Headings:** `Per-layer configurations` (L17), `Define per-layer overrides` (L40), `Layer 0 does not define overrides, so it inherits the global values.` (L87), `14336` (L89), `8` (L92), `Layer 5 overrides the MLP intermediate size.` (L94). |
| [`docs/source/en/hpo_train.md`#L16](../../../../OSS/transformers/docs/source/en/hpo_train.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Hyperparameter search` (L16), `Initializing a model` (L22), `Define the search space` (L42), `install one of these hyperparam search backends` (L48), `Run the search` (L102). |
| [`docs/source/en/mixed_precision_training.md`#L16](../../../../OSS/transformers/docs/source/en/mixed_precision_training.md#L16) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Mixed precision training` (L16), `tf32` (L56), `Next steps` (L66). |
| [`docs/source/en/optimization_overview.md`#L17](../../../../OSS/transformers/docs/source/en/optimization_overview.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Overview` (L17), `Compilation` (L48), `Attention backends` (L69), `Kernels` (L81), `Quantization` (L96), `Caching` (L113). |
| [`docs/source/en/optimizers.md`#L17](../../../../OSS/transformers/docs/source/en/optimizers.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Optimizers and schedulers` (L17), `Metric-based schedulers` (L75), `Optimizer integrations` (L98), `Customizing optimizer and scheduler` (L273), `Pass a class and kwargs` (L277), `Pass prebuilt instances` (L295). |
| [`docs/source/en/peft.md`#L12](../../../../OSS/transformers/docs/source/en/peft.md#L12) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Parameter-efficient fine-tuning` (L12), `Add an adapter` (L24), `Fully fine-tuning specific layers` (L45), `Choosing which layers to adapt` (L57), `Training` (L69), `Resuming from a checkpoint` (L99). |
| [`docs/source/en/tensor_parallelism.md`#L17](../../../../OSS/transformers/docs/source/en/tensor_parallelism.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Tensor parallelism for training` (L17), `ParallelismConfig` (L78), `PEFT adapters` (L104), `Next steps` (L108). |
| [`docs/source/en/trainer.md`#L17](../../../../OSS/transformers/docs/source/en/trainer.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Trainer` (L17), `Next steps` (L25). |
| [`docs/source/en/trainer_callbacks.md`#L17](../../../../OSS/transformers/docs/source/en/trainer_callbacks.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Callbacks` (L17), `Creating a callback` (L46), `Built-in callbacks` (L85), `DefaultFlowCallback` (L89), `ProgressCallback and PrinterCallback` (L95), `EarlyStoppingCallback` (L112). |
| [`docs/source/en/trainer_customize.md`#L17](../../../../OSS/transformers/docs/source/en/trainer_customize.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Subclassing Trainer methods` (L17), `get_train_dataloader` (L26), `Compute loss` (L50), `Next steps` (L96). |
| [`docs/source/en/trainer_recipes.md`#L17](../../../../OSS/transformers/docs/source/en/trainer_recipes.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Trainer features` (L17), `Custom loss function` (L24), `Evaluating on start` (L56), `Memory-efficient evals` (L81), `eval_accumulation_steps` (L85), `preprocess_logits_for_metrics` (L105). |
| [`docs/source/en/training.md`#L17](../../../../OSS/transformers/docs/source/en/training.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Fine-tuning` (L17), `Tokenization` (L39), `Loading a model` (L82), `Training configuration` (L95), `Training` (L144), `Next steps` (L164). |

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

**Coverage note:** these 18 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
