# Model docs without a same-named implementation folder

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 18

## Component responsibility

These model pages use legacy checkpoint or paper names, while implementation lives in a differently named family or the docs describe a model variant without a dedicated module. For each page, inspect its cited model/config and search the Auto mapping before assuming it owns code.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/deplot.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/deplot.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DePlot` (L18), `Overview` (L21), `Usage example` (L32), `Fine-tuning` (L55). |
| [`docs/source/en/model_doc/depth_anything_v2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/depth_anything_v2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Depth Anything V2` (L18), `Overview` (L20), `Usage example` (L36), `Pipeline API` (L40), `load pipe` (L51), `load image` (L54). |
| [`docs/source/en/model_doc/dinov3.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/dinov3.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `DINOv3` (L21), `pip install torchao` (L83), `Notes` (L113), `DINOv3ViTConfig` (L158), `DINOv3ConvNextConfig` (L162), `DINOv3ViTModel` (L166). |
| [`docs/source/en/model_doc/falcon3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/falcon3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Falcon3` (L18), `Overview` (L21), `Resources` (L29). |
| [`docs/source/en/model_doc/flan-t5.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/flan-t5.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `FLAN-T5` (L18), `Overview` (L21). |
| [`docs/source/en/model_doc/flan-ul2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/flan-ul2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `FLAN-UL2` (L18), `Overview` (L21), `Running on low resource devices` (L35). |
| [`docs/source/en/model_doc/granitevision.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/granitevision.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Granite Vision` (L18), `Overview` (L20), `prepare image and text prompt, using the appropriate prompt template` (L45), `autoregressively complete prompt` (L66), `LlavaNextConfig` (L74), `LlavaNextImageProcessor` (L78). |
| [`docs/source/en/model_doc/llama2.md`#L24](../../../../OSS/transformers/docs/source/en/model_doc/llama2.md#L24) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Llama 2` (L24), `pip install torchao` (L88), `Notes` (L120), `LlamaConfig` (L140), `LlamaTokenizer` (L144), `LlamaModel` (L151). |
| [`docs/source/en/model_doc/llama3.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/llama3.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Llama3` (L18), `Overview` (L36), `Usage tips` (L47), `Resources` (L87). |
| [`docs/source/en/model_doc/madlad-400.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/madlad-400.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MADLAD-400` (L18), `Overview` (L21). |
| [`docs/source/en/model_doc/matcha.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/matcha.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MatCha` (L18), `Overview` (L21), `Model description` (L29), `Usage` (L34), `Fine-tuning` (L66). |
| [`docs/source/en/model_doc/mms.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/mms.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MMS` (L18), `Overview` (L21), `Automatic Speech Recognition (ASR)` (L41), `Loading` (L53), `Inference` (L97), `English` (L106). |
| [`docs/source/en/model_doc/openai-gpt.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/openai-gpt.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GPT` (L25), `Notes` (L68), `OpenAIGPTConfig` (L72), `OpenAIGPTModel` (L76), `OpenAIGPTLMHeadModel` (L81), `OpenAIGPTDoubleHeadsModel` (L86). |
| [`docs/source/en/model_doc/t5v1.1.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/t5v1.1.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `T5v1.1` (L18), `Overview` (L21), `Usage tips` (L28). |
| [`docs/source/en/model_doc/ul2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/ul2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `UL2` (L18), `Overview` (L21), `Usage tips` (L31). |
| [`docs/source/en/model_doc/xlm-v.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/xlm-v.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `XLM-V` (L18), `Overview` (L21), `Usage tips` (L43). |
| [`docs/source/en/model_doc/xls_r.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/xls_r.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `XLS-R` (L18), `Overview` (L21), `Usage tips` (L43). |
| [`docs/source/en/model_doc/xlsr_wav2vec2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/xlsr_wav2vec2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `XLSR-Wav2Vec2` (L18), `Overview` (L21), `Usage tips` (L43). |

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
