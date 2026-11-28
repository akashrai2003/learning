# Depth Anything model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/depth_anything.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/depth_anything.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Depth Anything` (L19), `Notes` (L74), `DepthAnythingConfig` (L78), `DepthAnythingForDepthEstimation` (L82). |
| [`src/transformers/models/depth_anything/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/depth_anything/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/depth_anything/configuration_depth_anything.py`#L25](../../../../OSS/transformers/src/transformers/models/depth_anything/configuration_depth_anything.py#L25) | DepthAnything model configuration; key declarations: DepthAnythingConfig **Declarations:** `DepthAnythingConfig` (L25). |
| [`src/transformers/models/depth_anything/convert_depth_anything_to_hf.py`#L34](../../../../OSS/transformers/src/transformers/models/depth_anything/convert_depth_anything_to_hf.py#L34) | Convert Depth Anything checkpoints from the original repository. URL:
https://github.com/LiheYoung/Depth-Anything; key declarations: get_dpt_config, create_rename_keys, read_in_q_k_v, rename_key, prepare_img, convert_dpt_checkpoint **Declarations:** `get_dpt_config` (L34), `create_rename_keys` (L79), `read_in_q_k_v` (L152), `rename_key` (L171), `prepare_img` (L177), `convert_dpt_checkpoint` (L202). |
| [`src/transformers/models/depth_anything/convert_distill_any_depth_to_hf.py`#L57](../../../../OSS/transformers/src/transformers/models/depth_anything/convert_distill_any_depth_to_hf.py#L57) | Convert Distill Any Depth checkpoints from the original repository. URL:
https://github.com/Westlake-AGI-Lab/Distill-Any-Depth; key declarations: get_dpt_config, convert_key_pattern, convert_keys, prepare_img, convert_dpt_checkpoint **Declarations:** `get_dpt_config` (L57), `convert_key_pattern` (L98), `convert_keys` (L108), `prepare_img` (L134), `convert_dpt_checkpoint` (L149). |
| [`src/transformers/models/depth_anything/modeling_depth_anything.py`#L33](../../../../OSS/transformers/src/transformers/models/depth_anything/modeling_depth_anything.py#L33) | Generated/copy-linked implementation from `transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.dpt.modeling_dpt.DPTReassembleLayer.forward`. **Declarations:** `DepthAnythingReassembleLayer` (L33), `DepthAnythingReassembleStage` (L55), `DepthAnythingPreActResidualLayer` (L98), `DepthAnythingFeatureFusionLayer` (L140), `DepthAnythingFeatureFusionStage` (L179), `DepthAnythingPreTrainedModel` (L211), `DepthAnythingNeck` (L219), `DepthAnythingDepthEstimationHead` (L267), `DepthAnythingForDepthEstimation` (L318). |
| [`tests/models/depth_anything/__init__.py`](../../../../OSS/transformers/tests/models/depth_anything/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/depth_anything/test_modeling_depth_anything.py`#L39](../../../../OSS/transformers/tests/models/depth_anything/test_modeling_depth_anything.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `tests.models.dpt.test_modeling_dpt_auto_backbone.DPTModelTester.__init__`. **Declarations:** `DepthAnythingModelTester` (L39), `DepthAnythingModelTest` (L135), `prepare_img` (L229), `DepthAnythingModelIntegrationTest` (L237). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
