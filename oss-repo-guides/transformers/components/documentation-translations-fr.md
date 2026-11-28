# French documentation translation

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This locale mirrors English documentation structure. Follow a translated page to its English counterpart in docs/source/en and then to the implementation/test it describes; translation metadata and navigation files define the published locale surface.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/fr/_config.py`#L1](../../../../OSS/transformers/docs/source/fr/_config.py#L1) | Documentation page; connect the user/contributor promise to its implementation and tests. |
| [`docs/source/fr/_toctree.yml`#L1](../../../../OSS/transformers/docs/source/fr/_toctree.yml#L1) | Documentation page; connect the user/contributor promise to its implementation and tests. |
| [`docs/source/fr/autoclass_tutorial.md`#L17](../../../../OSS/transformers/docs/source/fr/autoclass_tutorial.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Chargement d'instances pré-entraînées avec une AutoClass` (L17), `AutoTokenizer` (L35), `AutoImageProcessor` (L57), `AutoBackbone` (L67), `AutoFeatureExtractor` (L111), `AutoProcessor` (L125). |
| [`docs/source/fr/in_translation.md`#L5](../../../../OSS/transformers/docs/source/fr/in_translation.md#L5) | rendered properly in your Markdown viewer. **Headings:** `Traduction en cours.` (L5). |
| [`docs/source/fr/index.md`#L17](../../../../OSS/transformers/docs/source/fr/index.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `🤗 Transformers` (L17), `Si vous cherchez un support personnalisé de l'équipe Hugging Face` (L32), `Contenu` (L38), `Modèles supportés` (L52), `Frameworks compatibles` (L238). |
| [`docs/source/fr/installation.md`#L17](../../../../OSS/transformers/docs/source/fr/installation.md#L17) | Copyright 2022 The HuggingFace Team. All rights reserved. **Headings:** `Installation` (L17), `Installation avec pip` (L26), `Installation depuis le code source` (L75), `Installation modifiable` (L91), `Installation avec conda` (L123), `Configuration du cache` (L131). |
| [`docs/source/fr/quicktour.md`#L17](../../../../OSS/transformers/docs/source/fr/quicktour.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Visite rapide` (L17), `Pipeline` (L36), `Utiliser une autre modèle et tokenizer dans le pipeline` (L115), `AutoClass` (L142), `AutoTokenizer` (L150), `AutoModel` (L197). |
| [`docs/source/fr/task_summary.md`#L17](../../../../OSS/transformers/docs/source/fr/task_summary.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Ce que 🤗 Transformers peut faire` (L17), `Audio` (L23), `Classification audio` (L29), `Reconnaissance vocale` (L51), `Vision par ordinateur` (L65), `Classification d'images` (L74). |
| [`docs/source/fr/tasks_explained.md`#L17](../../../../OSS/transformers/docs/source/fr/tasks_explained.md#L17) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Comment 🤗 Transformers résout ces tâches` (L17), `Paroles et audio` (L38), `Classification audio` (L58), `Reconnaissance vocale` (L64), `Vision par ordinateur` (L70), `Classification d'images` (L85). |
| [`docs/source/fr/tutoriel_pipeline.md`#L5](../../../../OSS/transformers/docs/source/fr/tutoriel_pipeline.md#L5) | rendered properly in your Markdown viewer. **Headings:** `Pipelines pour l'inférence` (L5), `Utilisation du pipeline` (L19), `Paramètres` (L72), `Device` (L87), `Batch size` (L110), `Paramètres spécifiques à la tâche` (L127). |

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
