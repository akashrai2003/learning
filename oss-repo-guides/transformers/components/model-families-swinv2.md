# Swinv2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/swinv2.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/swinv2.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Swin Transformer V2` (L19), `Notes` (L78), `Swinv2Config` (L83), `Swinv2Model` (L87), `Swinv2ForMaskedImageModeling` (L92), `Swinv2ForImageClassification` (L97). |
| [`src/transformers/models/swinv2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/swinv2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/swinv2/configuration_swinv2.py`#L25](../../../../OSS/transformers/src/transformers/models/swinv2/configuration_swinv2.py#L25) | Swinv2 Transformer model configuration; key declarations: Swinv2Config **Declarations:** `Swinv2Config` (L25). |
| [`src/transformers/models/swinv2/convert_swinv2_timm_to_pytorch.py`#L29](../../../../OSS/transformers/src/transformers/models/swinv2/convert_swinv2_timm_to_pytorch.py#L29) | Convert Swinv2 checkpoints from the timm library.; key declarations: get_swinv2_config, rename_key, convert_state_dict, convert_swinv2_checkpoint **Declarations:** `get_swinv2_config` (L29), `rename_key` (L91), `convert_state_dict` (L131), `convert_swinv2_checkpoint` (L169). |
| [`src/transformers/models/swinv2/modeling_swinv2.py`#L47](../../../../OSS/transformers/src/transformers/models/swinv2/modeling_swinv2.py#L47) | Generated/copy-linked implementation from `transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->Swinv2`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.swin.modeling_swin.SwinEncoderOutput with Swin->Swinv2`. **Declarations:** `Swinv2EncoderOutput` (L47), `Swinv2ModelOutput` (L70), `Swinv2MaskedImageModelingOutput` (L96), `Swinv2ImageClassifierOutput` (L124), `window_partition` (L146), `window_reverse` (L159), `Swinv2Embeddings` (L170), `Swinv2PatchEmbeddings` (L263), `Swinv2PatchMerging` (L305), `Swinv2SelfAttention` (L359), `Swinv2SelfOutput` (L496), `Swinv2Attention` (L509) … 11 more top-level declarations. |
| [`tests/models/swinv2/__init__.py`](../../../../OSS/transformers/tests/models/swinv2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/swinv2/test_modeling_swinv2.py`#L44](../../../../OSS/transformers/tests/models/swinv2/test_modeling_swinv2.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Swinv2ModelTester` (L44), `Swinv2ModelTest` (L188), `Swinv2ModelIntegrationTest` (L422), `Swinv2BackboneTest` (L493). |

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
