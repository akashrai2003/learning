# Glpn model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glpn.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/glpn.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `GLPN` (L18), `Overview` (L28), `Resources` (L45), `GLPNConfig` (L52), `GLPNImageProcessor` (L56), `GLPNImageProcessorPil` (L61). |
| [`src/transformers/models/glpn/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glpn/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glpn/configuration_glpn.py`#L24](../../../../OSS/transformers/src/transformers/models/glpn/configuration_glpn.py#L24) | GLPN model configuration; key declarations: GLPNConfig **Declarations:** `GLPNConfig` (L24). |
| [`src/transformers/models/glpn/convert_glpn_to_pytorch.py`#L32](../../../../OSS/transformers/src/transformers/models/glpn/convert_glpn_to_pytorch.py#L32) | Convert GLPN checkpoints.; key declarations: rename_keys, read_in_k_v, prepare_img, convert_glpn_checkpoint **Declarations:** `rename_keys` (L32), `read_in_k_v` (L97), `prepare_img` (L116), `convert_glpn_checkpoint` (L125). |
| [`src/transformers/models/glpn/image_processing_glpn.py`#L40](../../../../OSS/transformers/src/transformers/models/glpn/image_processing_glpn.py#L40) | Image processor class for GLPN.; key declarations: GLPNImageProcessorKwargs, GLPNImageProcessor **Declarations:** `GLPNImageProcessorKwargs` (L40), `GLPNImageProcessor` (L51). |
| [`src/transformers/models/glpn/image_processing_pil_glpn.py`#L35](../../../../OSS/transformers/src/transformers/models/glpn/image_processing_pil_glpn.py#L35) | Image processor class for GLPN.; key declarations: GLPNImageProcessorKwargs, GLPNImageProcessorPil **Declarations:** `GLPNImageProcessorKwargs` (L35), `GLPNImageProcessorPil` (L46). |
| [`src/transformers/models/glpn/modeling_glpn.py`#L32](../../../../OSS/transformers/src/transformers/models/glpn/modeling_glpn.py#L32) | PyTorch GLPN model.; key declarations: GLPNOverlapPatchEmbeddings, GLPNEfficientSelfAttention, GLPNSelfOutput, GLPNAttention, GLPNDepthWiseConv, GLPNMixFFN, GlpnDropPath, GLPNLayer **Declarations:** `GLPNOverlapPatchEmbeddings` (L32), `GLPNEfficientSelfAttention` (L58), `GLPNSelfOutput` (L138), `GLPNAttention` (L151), `GLPNDepthWiseConv` (L171), `GLPNMixFFN` (L187), `GlpnDropPath` (L211), `GLPNLayer` (L236), `GLPNEncoder` (L279), `GLPNPreTrainedModel` (L368), `GLPNModel` (L377), `GLPNSelectiveFeatureFusion` (L423) … 5 more top-level declarations. |
| [`tests/models/glpn/__init__.py`](../../../../OSS/transformers/tests/models/glpn/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glpn/test_image_processing_glpn.py`#L33](../../../../OSS/transformers/tests/models/glpn/test_image_processing_glpn.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GLPNImageProcessingTester` (L33), `GLPNImageProcessingTest` (L83). |
| [`tests/models/glpn/test_modeling_glpn.py`#L40](../../../../OSS/transformers/tests/models/glpn/test_modeling_glpn.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GLPNConfigTester` (L40), `GLPNModelTester` (L48), `GLPNModelTest` (L129), `prepare_img` (L304), `GLPNModelIntegrationTest` (L312). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
