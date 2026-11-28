# Git model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/git.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/git.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GIT` (L18), `Overview` (L21), `Usage tips` (L40), `Resources` (L44), `GitVisionConfig` (L54), `GitVisionModel` (L58). |
| [`src/transformers/models/git/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/git/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/git/configuration_git.py`#L27](../../../../OSS/transformers/src/transformers/models/git/configuration_git.py#L27) | Example:

```python
>>> from transformers import GitVisionConfig, GitVisionModel

>>> # Initializing a GitVisionConfig with microsoft/git-base style configuration
>>> configuration = GitVisionConfig()

>>> # Initializing; key declarations: GitVisionConfig, GitConfig **Declarations:** `GitVisionConfig` (L27), `GitConfig` (L62). |
| [`src/transformers/models/git/convert_git_to_pytorch.py`#L46](../../../../OSS/transformers/src/transformers/models/git/convert_git_to_pytorch.py#L46) | Convert GIT checkpoints from the original repository.

URL: https://github.com/microsoft/GenerativeImage2Text/tree/main; key declarations: get_git_config, create_rename_keys, rename_key, read_in_q_k_v, prepare_img, prepare_video, convert_git_checkpoint **Declarations:** `get_git_config` (L46), `create_rename_keys` (L71), `rename_key` (L155), `read_in_q_k_v` (L161), `prepare_img` (L185), `prepare_video` (L197), `convert_git_checkpoint` (L255). |
| [`src/transformers/models/git/modeling_git.py`#L62](../../../../OSS/transformers/src/transformers/models/git/modeling_git.py#L62) | Generated/copy-linked implementation from `transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Git`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.clip.modeling_clip.CLIPVisionModelOutput with CLIP->Git`. **Declarations:** `GitVisionModelOutput` (L62), `GitEmbeddings` (L74), `GitSelfAttention` (L117), `GitSelfOutput` (L188), `GitAttention` (L207), `GitIntermediate` (L232), `GitOutput` (L248), `GitLayer` (L262), `GitEncoder` (L297), `GitPreTrainedModel` (L328), `GitVisionEmbeddings` (L347), `GitVisionMLP` (L430) … 9 more top-level declarations. |
| [`src/transformers/models/git/processing_git.py`#L23](../../../../OSS/transformers/src/transformers/models/git/processing_git.py#L23) | Image/Text processor class for GIT; key declarations: GitProcessor **Declarations:** `GitProcessor` (L23). |
| [`tests/models/git/__init__.py`](../../../../OSS/transformers/tests/models/git/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/git/test_modeling_git.py`#L43](../../../../OSS/transformers/tests/models/git/test_modeling_git.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GitVisionModelTester` (L43), `GitVisionModelTest` (L117), `GitModelTester` (L188), `GitModelTest` (L351), `GitModelIntegrationTest` (L481). |
| [`tests/models/git/test_processing_git.py`#L27](../../../../OSS/transformers/tests/models/git/test_processing_git.py#L27) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GitProcessorTest` (L27). |

## Trace the architecture and its checkpoint contract

1. Begin with the family configuration class. Record `model_type`, defaults, derived fields, accepted config keys, and backward-compatibility behavior; compare with a real checkpoint `config.json` or processor/tokenizer metadata.
2. Follow the public Auto mapping from model type/architecture to class. Then follow the model class constructor, nested layer structure, `forward`, output dataclass, and cache/attention path. The common Auto selection path is in [`configuration_auto.py`](../../../../OSS/transformers/src/transformers/models/auto/configuration_auto.py#L288-L334) and [`auto_factory.py`](../../../../OSS/transformers/src/transformers/models/auto/auto_factory.py#L250-L330).
3. Trace checkpoint loading into parameter names and tensor transforms. Write down tied weights, shape/layout conversions, missing/unexpected keys, dtype/device placement, and whether the family uses a tokenizer, processor, image/audio/video processor, or multiple modalities.
4. Compare one test from this family with the model test harness. Identify its tiny config, fake inputs, expected output shapes, and which shared mixins add coverage. Model docs in this component describe the supported tasks, checkpoint examples and limitations.
5. If `modular_*.py` is assigned here, treat it as a generator source. The repository `AGENTS.md` says generated standalone model files may be rewritten by `make fix-repo`; inspect every generated file changed by the converter. `# Copied from` blocks similarly point to a source of truth.

### Contribution drills

- Draw the input/output tensor shapes for embedding, one transformer block, normalization and task head. State which dimensions are config-derived and which are checkpoint-derived.
- Map one checkpoint key to the destination module parameter, including any transpose/concatenation/sharding conversion. Find the test that protects this mapping.
- Change one config default on paper and list affected Auto mappings, docs, serialization, tests, generation/cache semantics and model variants before editing.
- For a modular model, modify a tiny behavior in the modular source on a scratch branch and predict every generated file that should change; never edit the clone for this learning guide.

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
