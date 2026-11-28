# Docs / Source / En / Community Integrations

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 16

## Component responsibility

This documentation component describes public or contributor-facing behavior. Trace examples and API names to the implementation and tests; note version, hardware, task and model assumptions in the documented workflow.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/community_integrations/axolotl.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/axolotl.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Axolotl` (L17), `Transformers integration` (L46), `Resources` (L58). |
| [`docs/source/en/community_integrations/candle.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/candle.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Candle` (L17), `Transformers integration` (L35), `Resources` (L41). |
| [`docs/source/en/community_integrations/executorch.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/executorch.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ExecuTorch` (L17), `Transformers integration` (L52), `include <executorch/extension/llm/runner/text_llm_runner.h>` (L62), `Resources` (L88). |
| [`docs/source/en/community_integrations/litert.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/litert.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LiteRT` (L17), `Transformers integration` (L63), `Resources` (L73). |
| [`docs/source/en/community_integrations/llama_cpp.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/llama_cpp.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `llama.cpp` (L17), `Transformers integration` (L50), `Resources` (L58). |
| [`docs/source/en/community_integrations/mlx.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/mlx.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MLX` (L17), `Transformers integration` (L42), `Resources` (L50). |
| [`docs/source/en/community_integrations/nanotron.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/nanotron.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Nanotron` (L17), `Transformers integration` (L29), `Resources` (L37). |
| [`docs/source/en/community_integrations/nemo_automodel_finetuning.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/nemo_automodel_finetuning.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `NeMo Automodel` (L17), `Instantiate a Nemotron V3 Nano model` (L24), `Run SFT on HellaSwag` (L29), `Train PEFT adapters` (L35), `Use EP + FSDP2 for training` (L43), `... other parameters` (L51). |
| [`docs/source/en/community_integrations/nemo_automodel_pretraining.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/nemo_automodel_pretraining.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `NeMo Automodel` (L17), `Instantiating Nemotron V3 Nano with Expert Parallelism, FSDP2, and TransformerEngine + DeepEP kernels.` (L22), `Transformers integration` (L55), `Resources` (L62). |
| [`docs/source/en/community_integrations/sglang.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/sglang.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SGLang` (L17), `Transformers integration` (L40), `Resources` (L55). |
| [`docs/source/en/community_integrations/tensorrt-llm.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/tensorrt-llm.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TensorRT-LLM` (L17), `Resources` (L38). |
| [`docs/source/en/community_integrations/torchtitan.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/torchtitan.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `torchtitan` (L17), `Transformers integration` (L52), `Resources` (L58). |
| [`docs/source/en/community_integrations/transformers_as_backend.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/transformers_as_backend.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Building a compatible model backend for inference` (L17), `Model implementation` (L23), `Multimodal models` (L93), `Resources` (L138). |
| [`docs/source/en/community_integrations/trl.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/trl.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `TRL` (L17), `Transformers integration` (L36), `Resources` (L44). |
| [`docs/source/en/community_integrations/unsloth.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/unsloth.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Unsloth` (L17), `Transformers integration` (L59), `Resources` (L67). |
| [`docs/source/en/community_integrations/vllm.md`#L17](../../../../OSS/transformers/docs/source/en/community_integrations/vllm.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `vLLM` (L17), `Transformers integration` (L38), `Resources` (L47). |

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

**Coverage note:** these 16 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
