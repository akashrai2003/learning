# Omdet Turbo model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/omdet-turbo.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/omdet-turbo.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `OmDet-Turbo` (L18), `Overview` (L21), `Usage tips` (L36), `Usage example` (L42), `Single image inference` (L44), `convert outputs (bounding boxes and class logits)` (L66). |
| [`src/transformers/models/omdet_turbo/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/omdet_turbo/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/omdet_turbo/configuration_omdet_turbo.py`#L30](../../../../OSS/transformers/src/transformers/models/omdet_turbo/configuration_omdet_turbo.py#L30) | OmDet-Turbo model configuration; key declarations: OmDetTurboConfig **Declarations:** `OmDetTurboConfig` (L30). |
| [`src/transformers/models/omdet_turbo/convert_omdet_turbo_to_hf.py`#L38](../../../../OSS/transformers/src/transformers/models/omdet_turbo/convert_omdet_turbo_to_hf.py#L38) | Convert OmDet-Turbo checkpoints from the original repository.

URL: https://github.com/om-ai-lab/OmDet; key declarations: get_omdet_turbo_config, create_rename_keys_vision, create_rename_keys_language, rename_key, read_in_q_k_v_vision, read_in_q_k_v_text, read_in_q_k_v_encoder, read_in_q_k_v_decoder **Declarations:** `get_omdet_turbo_config` (L38), `create_rename_keys_vision` (L65), `create_rename_keys_language` (L136), `rename_key` (L155), `read_in_q_k_v_vision` (L161), `read_in_q_k_v_text` (L183), `read_in_q_k_v_encoder` (L208), `read_in_q_k_v_decoder` (L222), `run_test` (L237), `convert_omdet_turbo_checkpoint` (L260). |
| [`src/transformers/models/omdet_turbo/modeling_omdet_turbo.py`#L54](../../../../OSS/transformers/src/transformers/models/omdet_turbo/modeling_omdet_turbo.py#L54) | PyTorch OmDet-Turbo model.; key declarations: OmDetTurboEncoderOutput, OmDetTurboDecoderOutput, OmDetTurboObjectDetectionOutput, MultiScaleDeformableAttention, OmDetTurboLRUCache, OmDetTurboLanguageBackbone, OmDetTurboVisionBackbone, OmDetTurboMultiscaleDeformableAttention **Declarations:** `OmDetTurboEncoderOutput` (L54), `OmDetTurboDecoderOutput` (L74), `OmDetTurboObjectDetectionOutput` (L109), `MultiScaleDeformableAttention` (L164), `OmDetTurboLRUCache` (L218), `OmDetTurboLanguageBackbone` (L253), `OmDetTurboVisionBackbone` (L277), `OmDetTurboMultiscaleDeformableAttention` (L298), `OmDetTurboConvNormLayer` (L407), `OmDetTurboRepVggBlock` (L429), `OmDetTurboCSPRepLayer` (L449), `OmDetTurboMultiheadAttention` (L478) … 12 more top-level declarations. |
| [`src/transformers/models/omdet_turbo/processing_omdet_turbo.py`#L50](../../../../OSS/transformers/src/transformers/models/omdet_turbo/processing_omdet_turbo.py#L50) | Processor class for OmDet-Turbo.; key declarations: DeprecatedOmDetTurboTextKwargs, DeprecatedOmDetTurboProcessorKwargs, clip_boxes, compute_score, _post_process_boxes_for_image, OmDetTurboProcessor **Declarations:** `DeprecatedOmDetTurboTextKwargs` (L50), `DeprecatedOmDetTurboProcessorKwargs` (L62), `clip_boxes` (L66), `compute_score` (L86), `_post_process_boxes_for_image` (L100), `OmDetTurboProcessor` (L179). |
| [`tests/models/omdet_turbo/__init__.py`](../../../../OSS/transformers/tests/models/omdet_turbo/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/omdet_turbo/test_modeling_omdet_turbo.py`#L54](../../../../OSS/transformers/tests/models/omdet_turbo/test_modeling_omdet_turbo.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OmDetTurboModelTester` (L54), `OmDetTurboModelTest` (L197), `prepare_img` (L606), `prepare_text` (L612), `prepare_img_batched` (L618), `prepare_text_batched` (L626), `OmDetTurboModelIntegrationTests` (L640). |
| [`tests/models/omdet_turbo/test_processing_omdet_turbo.py`#L36](../../../../OSS/transformers/tests/models/omdet_turbo/test_processing_omdet_turbo.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OmDetTurboProcessorTest` (L36). |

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
