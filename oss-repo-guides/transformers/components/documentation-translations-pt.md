# Portuguese documentation translation

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 14

## Component responsibility

This locale mirrors English documentation structure. Follow a translated page to its English counterpart in docs/source/en and then to the implementation/test it describes; translation metadata and navigation files define the published locale surface.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/pt/_config.py`#L1](../../../../OSS/transformers/docs/source/pt/_config.py#L1) | Documentation page; connect the user/contributor promise to its implementation and tests. |
| [`docs/source/pt/_toctree.yml`#L1](../../../../OSS/transformers/docs/source/pt/_toctree.yml#L1) | Documentation page; connect the user/contributor promise to its implementation and tests. |
| [`docs/source/pt/accelerate.md`#L17](../../../../OSS/transformers/docs/source/pt/accelerate.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Treinamento distribuído com o 🤗 Accelerate` (L17), `Configuração` (L25), `Preparando a aceleração` (L43), `Backward` (L54), `Treinamento` (L116), `Treinamento em um Script` (L120). |
| [`docs/source/pt/create_a_model.md`#L17](../../../../OSS/transformers/docs/source/pt/create_a_model.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Criar uma arquitetura customizada` (L17), `configuration` (L27), `Modelo` (L110), `Heads do modelo` (L137), `Tokenizer` (L157), `Extrator de features` (L202). |
| [`docs/source/pt/custom_models.md`#L17](../../../../OSS/transformers/docs/source/pt/custom_models.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Compartilhando modelos customizados` (L17), `Escrevendo uma configuração customizada` (L29), `Escrevendo um modelo customizado` (L108), `Enviando o código para o Hub` (L220), `Usando um modelo com código customizado` (L311), `Registrando um modelo com código customizado para as classes automáticas` (L338). |
| [`docs/source/pt/fast_tokenizers.md`#L17](../../../../OSS/transformers/docs/source/pt/fast_tokenizers.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Usando os Tokenizers do 🤗 Tokenizers` (L17), `Carregando diretamente de um objeto tokenizer` (L39), `Carregando de um arquivo JSON` (L50). |
| [`docs/source/pt/index.md`#L17](../../../../OSS/transformers/docs/source/pt/index.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `🤗 Transformers` (L17), `Se você estiver procurando suporte do time da Hugging Face, acesse` (L38), `Conteúdo` (L44), `Modelos atuais` (L62), `Frameworks aceitos` (L183). |
| [`docs/source/pt/installation.md`#L21](../../../../OSS/transformers/docs/source/pt/installation.md#L21) | Copyright 2022 The HuggingFace Team. All rights reserved. **Headings:** `Guia de Instalação` (L21), `Instalação pelo Pip` (L32), `Instalação usando a fonte` (L76), `Instalação editável` (L97), `Instalação usando o Conda` (L131), `Configuração do Cachê` (L139). |
| [`docs/source/pt/multilingual.md`#L17](../../../../OSS/transformers/docs/source/pt/multilingual.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Modelos multilinguísticos para inferência` (L17), `XLM` (L27), `XLM com language embeddings` (L33), `XLM sem language embeddings` (L89), `BERT` (L98), `XLM-RoBERTa` (L108). |
| [`docs/source/pt/pipeline_tutorial.md`#L17](../../../../OSS/transformers/docs/source/pt/pipeline_tutorial.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Pipelines para inferência` (L17), `Uso do pipeline` (L34), `Selecionando um modelo e um tokenizador` (L78), `Pipeline de audio` (L107), `Pipeline de visão computacional` (L135). |
| [`docs/source/pt/quicktour.md`#L17](../../../../OSS/transformers/docs/source/pt/quicktour.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Tour rápido` (L17), `Pipeline` (L29), `Uso da pipeline` (L62), `Use outro modelo e tokenizer na pipeline` (L138), `AutoClass` (L165), `AutoTokenizer` (L173). |
| [`docs/source/pt/tasks/sequence_classification.md`#L17](../../../../OSS/transformers/docs/source/pt/tasks/sequence_classification.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Classificação de texto` (L17), `Carregue o conjunto de dados IMDb` (L31), `Pré-processamento dos dados` (L56), `Train` (L87). |
| [`docs/source/pt/tasks/token_classification.md`#L17](../../../../OSS/transformers/docs/source/pt/tasks/token_classification.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Classificação de tokens` (L17), `Carregando o conjunto de dados WNUT 17` (L31), `Pré-processamento` (L79), `Treinamento` (L145). |
| [`docs/source/pt/training.md`#L17](../../../../OSS/transformers/docs/source/pt/training.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Fine-tuning de um modelo pré-treinado` (L17), `Preparando um dataset` (L34), `Fine-tuning com o `Trainer`` (L80), `Hiperparâmetros de treinamento` (L109), `Métricas` (L124), `Trainer` (L158). |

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
