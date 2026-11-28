# Pp Doclayout V4 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pp_doclayout_v4.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/pp_doclayout_v4.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PP-DocLayoutV4` (L18), `Overview` (L20), `Model Architecture` (L25), `Usage` (L46), `Batched inference` (L103), `PPDocLayoutV4ForObjectDetection` (L128). |
| [`src/transformers/models/pp_doclayout_v4/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v4/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pp_doclayout_v4/configuration_pp_doclayout_v4.py`#L30](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v4/configuration_pp_doclayout_v4.py#L30) | initializer_bias_prior_prob (`float`, *optional*):
    The prior probability used by the bias initializer to initialize biases for `enc_score_head` and `class_embed`.
    If `None`, it defaults to `1 / (num_labels + 1)`.; key declarations: PPDocLayoutV4Config **Declarations:** `PPDocLayoutV4Config` (L30). |
| [`src/transformers/models/pp_doclayout_v4/convert_pp_doclayout_v4_to_hf.py`#L150](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v4/convert_pp_doclayout_v4_to_hf.py#L150) | Convert a PP-DocLayoutV4 PaddlePaddle checkpoint to the Transformers format.

The `.pdparams` file written by PaddleDetection is a plain pickle of numpy arrays, so this script only needs `torch`
and `numpy` -- do not imp; key declarations: rename_key, convert_state_dict, main **Declarations:** `rename_key` (L150), `convert_state_dict` (L162), `main` (L220). |
| [`src/transformers/models/pp_doclayout_v4/image_processing_pp_doclayout_v4.py`#L36](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v4/image_processing_pp_doclayout_v4.py#L36) | Constructs a PP-DocLayoutV4 image processor.

Images are resized to a fixed 800x800 square with bicubic interpolation and rescaled to `[0, 1]` without further
normalization, matching the reference `cv2.resize` based prep; key declarations: PPDocLayoutV4ImageProcessor **Declarations:** `PPDocLayoutV4ImageProcessor` (L36). |
| [`src/transformers/models/pp_doclayout_v4/modeling_pp_doclayout_v4.py`#L45](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v4/modeling_pp_doclayout_v4.py#L45) | Multiscale deformable attention as proposed in Deformable DETR.; key declarations: MultiScaleDeformableAttention, PPDocLayoutV4MultiscaleDeformableAttention, PPDocLayoutV4FrozenBatchNorm2d, replace_batch_norm, PPDocLayoutV4ConvEncoder, PPDocLayoutV4MLPPredictionHead, PPDocLayoutV4GlobalPointer, PPDocLayoutV4S2RFusion **Declarations:** `MultiScaleDeformableAttention` (L45), `PPDocLayoutV4MultiscaleDeformableAttention` (L99), `PPDocLayoutV4FrozenBatchNorm2d` (L206), `replace_batch_norm` (L245), `PPDocLayoutV4ConvEncoder` (L269), `PPDocLayoutV4MLPPredictionHead` (L301), `PPDocLayoutV4GlobalPointer` (L320), `PPDocLayoutV4S2RFusion` (L351), `PPDocLayoutV4SuccessorOrderHead` (L385), `PPDocLayoutV4RelativeOrderHead` (L395), `PPDocLayoutV4PreTrainedModel` (L408), `PPDocLayoutV4MLP` (L469) … 12 more top-level declarations. |
| [`src/transformers/models/pp_doclayout_v4/modular_pp_doclayout_v4.py`#L54](../../../../OSS/transformers/src/transformers/models/pp_doclayout_v4/modular_pp_doclayout_v4.py#L54) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PPDocLayoutV4Config` (L54), `quad_to_rect` (L194), `PPDocLayoutV4MultiscaleDeformableAttention` (L210), `PPDocLayoutV4ConvEncoder` (L214), `PPDocLayoutV4MLPPredictionHead` (L218), `PPDocLayoutV4GlobalPointer` (L222), `PPDocLayoutV4S2RFusion` (L253), `PPDocLayoutV4SuccessorOrderHead` (L287), `PPDocLayoutV4RelativeOrderHead` (L297), `PPDocLayoutV4PreTrainedModel` (L310), `PPDocLayoutV4HybridEncoder` (L361), `PPDocLayoutV4DecoderOutput` (L374) … 5 more top-level declarations. |
| [`tests/models/pp_doclayout_v4/__init__.py`](../../../../OSS/transformers/tests/models/pp_doclayout_v4/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pp_doclayout_v4/test_image_processing_pp_doclayout_v4.py`#L28](../../../../OSS/transformers/tests/models/pp_doclayout_v4/test_image_processing_pp_doclayout_v4.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPDocLayoutV4ImageProcessingTester` (L28), `_dummy_logits` (L42), `_dummy_outputs` (L58), `PPDocLayoutV4ImageProcessingTest` (L82). |
| [`tests/models/pp_doclayout_v4/test_modeling_pp_doclayout_v4.py`#L48](../../../../OSS/transformers/tests/models/pp_doclayout_v4/test_modeling_pp_doclayout_v4.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPDocLayoutV4ModelTester` (L48), `PPDocLayoutV4ModelTest` (L112), `PPDocLayoutV4ModelIntegrationTest` (L253). |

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
