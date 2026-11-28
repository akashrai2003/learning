# Convnextv2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/convnextv2.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/convnextv2.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `ConvNeXt V2` (L18), `Overview` (L21), `Resources` (L37), `ConvNextV2Config` (L47), `ConvNextV2Model` (L51), `ConvNextV2ForImageClassification` (L56). |
| [`src/transformers/models/convnextv2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/convnextv2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/convnextv2/configuration_convnextv2.py`#L25](../../../../OSS/transformers/src/transformers/models/convnextv2/configuration_convnextv2.py#L25) | ConvNeXTV2 model configuration; key declarations: ConvNextV2Config **Declarations:** `ConvNextV2Config` (L25). |
| [`src/transformers/models/convnextv2/convert_convnextv2_to_pytorch.py`#L37](../../../../OSS/transformers/src/transformers/models/convnextv2/convert_convnextv2_to_pytorch.py#L37) | Convert ConvNeXTV2 checkpoints from the original repository.

URL: https://github.com/facebookresearch/ConvNeXt; key declarations: get_convnextv2_config, rename_key, prepare_img, convert_preprocessor, convert_convnextv2_checkpoint **Declarations:** `get_convnextv2_config` (L37), `rename_key` (L82), `prepare_img` (L117), `convert_preprocessor` (L124), `convert_convnextv2_checkpoint` (L145). |
| [`src/transformers/models/convnextv2/modeling_convnextv2.py`#L39](../../../../OSS/transformers/src/transformers/models/convnextv2/modeling_convnextv2.py#L39) | Generated/copy-linked implementation from `transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->ConvNextV2`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.convnext.modeling_convnext.ConvNextLayerNorm with ConvNext->ConvNextV2`. **Declarations:** `ConvNextV2GRN` (L39), `ConvNextV2LayerNorm` (L57), `ConvNextV2Embeddings` (L84), `ConvNextV2DropPath` (L109), `ConvNextV2Layer` (L133), `ConvNextV2Stage` (L177), `ConvNextV2PreTrainedModel` (L214), `ConvNextV2Encoder` (L230), `ConvNextV2Model` (L272), `ConvNextV2ForImageClassification` (L315), `ConvNextV2Backbone` (L359). |
| [`tests/models/convnextv2/__init__.py`](../../../../OSS/transformers/tests/models/convnextv2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/convnextv2/test_modeling_convnextv2.py`#L44](../../../../OSS/transformers/tests/models/convnextv2/test_modeling_convnextv2.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ConvNextV2ModelTester` (L44), `ConvNextV2ModelTest` (L126), `prepare_img` (L270), `ConvNextV2ModelIntegrationTest` (L277), `ConvNextV2BackboneTest` (L311). |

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
