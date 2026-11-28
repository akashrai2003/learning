# Pp Lcnet V4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pp_lcnet_v4.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/pp_lcnet_v4.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PPLCNetV4` (L18), `PPLCNetV4Config` (L22), `PPLCNetV4Backbone` (L26). |
| [`src/transformers/models/pp_lcnet_v4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pp_lcnet_v4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pp_lcnet_v4/configuration_pp_lcnet_v4.py`#L33](../../../../OSS/transformers/src/transformers/models/pp_lcnet_v4/configuration_pp_lcnet_v4.py#L33) | scale (`float`, *optional*, defaults to 1.0):
    The scaling factor for the model's channel dimensions, used to adjust the model size and computational cost
    without changing the overall architecture (e.g., 0.25, 0.5; key declarations: PPLCNetV4Config **Declarations:** `PPLCNetV4Config` (L33). |
| [`src/transformers/models/pp_lcnet_v4/modeling_pp_lcnet_v4.py`#L38](../../../../OSS/transformers/src/transformers/models/pp_lcnet_v4/modeling_pp_lcnet_v4.py#L38) | Squeeze-and-Excitation (SE) Module: Adaptive feature recalibration
Enhances the model's ability to focus on important channels by learning channel-wise attention weights.; key declarations: PPLCNetV4LearnableAffineBlock, PPLCNetV4ConvLayer, PPLCNetV4SqueezeExcitationModule, PPLCNetV4LargeStem, PPLCNetV4SmallStem, PPLCNetV4DepthwiseSeparableConvLayer, PPLCNetV4Block, PPLCNetV4PreTrainedModel **Declarations:** `PPLCNetV4LearnableAffineBlock` (L38), `PPLCNetV4ConvLayer` (L49), `PPLCNetV4SqueezeExcitationModule` (L85), `PPLCNetV4LargeStem` (L122), `PPLCNetV4SmallStem` (L188), `PPLCNetV4DepthwiseSeparableConvLayer` (L215), `PPLCNetV4Block` (L276), `PPLCNetV4PreTrainedModel` (L303), `PPLCNetV4Encoder` (L321), `PPLCNetV4Backbone` (L351). |
| [`src/transformers/models/pp_lcnet_v4/modular_pp_lcnet_v4.py`#L39](../../../../OSS/transformers/src/transformers/models/pp_lcnet_v4/modular_pp_lcnet_v4.py#L39) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PPLCNetV4Config` (L39), `PPLCNetV4ConvLayer` (L127), `PPLCNetV4SqueezeExcitationModule` (L131), `PPLCNetV4LargeStem` (L135), `PPLCNetV4SmallStem` (L139), `PPLCNetV4DepthwiseSeparableConvLayer` (L166), `PPLCNetV4Block` (L227), `PPLCNetV4PreTrainedModel` (L253), `PPLCNetV4Encoder` (L257), `PPLCNetV4Backbone` (L266). |
| [`tests/models/pp_lcnet_v4/__init__.py`](../../../../OSS/transformers/tests/models/pp_lcnet_v4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pp_lcnet_v4/test_modeling_pp_lcnet_v4.py`#L33](../../../../OSS/transformers/tests/models/pp_lcnet_v4/test_modeling_pp_lcnet_v4.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPLCNetV4ModelTester` (L33), `PPLCNetBackboneTest` (L96). |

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

**Coverage note:** these 7 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
