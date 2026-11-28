# Pp Lcnet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pp_lcnet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/pp_lcnet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PP-LCNet` (L18), `Overview` (L21), `Model Architecture` (L25), `Usage` (L34), `Single input inference` (L36), `Batched inference` (L83). |
| [`src/transformers/models/pp_lcnet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pp_lcnet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pp_lcnet/configuration_pp_lcnet.py`#L30](../../../../OSS/transformers/src/transformers/models/pp_lcnet/configuration_pp_lcnet.py#L30) | scale (`float`, *optional*, defaults to 1.0):
    The scaling factor for the model's channel dimensions, used to adjust the model size and computational cost
    without changing the overall architecture (e.g., 0.25, 0.5; key declarations: PPLCNetConfig **Declarations:** `PPLCNetConfig` (L30). |
| [`src/transformers/models/pp_lcnet/image_processing_pp_lcnet.py`#L35](../../../../OSS/transformers/src/transformers/models/pp_lcnet/image_processing_pp_lcnet.py#L35) | resize_short (`int`, *optional*, defaults to 256):
    target_short_edge (Union[int, None]): Desired length for the shorter edge of the image.
size_divisor (`int`, *optional*, defaults to 1):
    Divisor to align image d; key declarations: PPLCNetImageProcessorKwargs, PPLCNetImageProcessor **Declarations:** `PPLCNetImageProcessorKwargs` (L35), `PPLCNetImageProcessor` (L48). |
| [`src/transformers/models/pp_lcnet/modeling_pp_lcnet.py`#L37](../../../../OSS/transformers/src/transformers/models/pp_lcnet/modeling_pp_lcnet.py#L37) | Depthwise Separable Convolution Layer: Depthwise Conv -> SE Module (optional) -> Pointwise Conv
Core component of lightweight models (e.g., MobileNet, PP-LCNet) that significantly reduces
the number of parameters and com; key declarations: PPLCNetConvLayer, PPLCNetDepthwiseSeparableConvLayer, PPLCNetSqueezeExcitationModule, make_divisible, PPLCNetBlock, PPLCNetPreTrainedModel, PPLCNetEncoder, PPLCNetBackbone **Declarations:** `PPLCNetConvLayer` (L37), `PPLCNetDepthwiseSeparableConvLayer` (L70), `PPLCNetSqueezeExcitationModule` (L114), `make_divisible` (L151), `PPLCNetBlock` (L164), `PPLCNetPreTrainedModel` (L193), `PPLCNetEncoder` (L211), `PPLCNetBackbone` (L247), `PPLCNetForImageClassification` (L300). |
| [`src/transformers/models/pp_lcnet/modular_pp_lcnet.py`#L49](../../../../OSS/transformers/src/transformers/models/pp_lcnet/modular_pp_lcnet.py#L49) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PPLCNetConfig` (L49), `PPLCNetImageProcessorKwargs` (L127), `PPLCNetImageProcessor` (L140), `PPLCNetConvLayer` (L223), `PPLCNetDepthwiseSeparableConvLayer` (L248), `PPLCNetSqueezeExcitationModule` (L292), `PPLCNetBlock` (L329), `PPLCNetPreTrainedModel` (L358), `PPLCNetEncoder` (L373), `PPLCNetBackbone` (L409), `PPLCNetForImageClassification` (L462). |
| [`tests/models/pp_lcnet/__init__.py`](../../../../OSS/transformers/tests/models/pp_lcnet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pp_lcnet/test_image_processing_pp_lcnet.py`#L23](../../../../OSS/transformers/tests/models/pp_lcnet/test_image_processing_pp_lcnet.py#L23) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPLCNetImageProcessingTester` (L23), `PPLCNetImageProcessingTest` (L37). |
| [`tests/models/pp_lcnet/test_modeling_pp_lcnet.py`#L51](../../../../OSS/transformers/tests/models/pp_lcnet/test_modeling_pp_lcnet.py#L51) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPLCNetModelTester` (L51), `PPLCNetBackboneTest` (L120), `PPLCNetModelTest` (L138), `PPLCNetModelIntegrationTest` (L271). |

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
