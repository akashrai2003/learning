# Superglue model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/superglue.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/superglue.md#L22) | Licensed under the MIT License; you may not use this file except in compliance with **Headings:** `SuperGlue` (L22), `{'keypoint_image_0': {'x': ..., 'y': ...}, 'keypoint_image_1': {'x': ..., 'y': ...}, 'score': ...}` (L49), `Post-process to get keypoints and matches` (L77), `Notes` (L85), `Resources` (L138), `SuperGlueConfig` (L142). |
| [`src/transformers/models/superglue/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/superglue/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/superglue/configuration_superglue.py`#L24](../../../../OSS/transformers/src/transformers/models/superglue/configuration_superglue.py#L24) | keypoint_detector_config (`Union[AutoConfig, dict]`,  *optional*, defaults to `SuperPointConfig`):
    The config object or dictionary of the keypoint detector.
keypoint_encoder_sizes (`list[int]`, *optional*, defaults t; key declarations: SuperGlueConfig **Declarations:** `SuperGlueConfig` (L24). |
| [`src/transformers/models/superglue/convert_superglue_to_hf.py`#L30](../../../../OSS/transformers/src/transformers/models/superglue/convert_superglue_to_hf.py#L30) | This function should be applied only once, on the concatenated keys to efficiently rename using
the key mappings.; key declarations: prepare_imgs, verify_model_outputs, convert_old_keys_to_new_keys, replace_state_dict_keys, convert_state_dict, add_keypoint_detector_state_dict, write_model, write_image_processor **Declarations:** `prepare_imgs` (L30), `verify_model_outputs` (L38), `convert_old_keys_to_new_keys` (L100), `replace_state_dict_keys` (L118), `convert_state_dict` (L126), `add_keypoint_detector_state_dict` (L214), `write_model` (L223), `write_image_processor` (L302). |
| [`src/transformers/models/superglue/image_processing_pil_superglue.py`#L44](../../../../OSS/transformers/src/transformers/models/superglue/image_processing_pil_superglue.py#L44) | Image processor class for SuperGlue.; key declarations: is_grayscale, convert_to_grayscale, validate_and_format_image_pairs, SuperGlueImageProcessorKwargs, SuperGlueImageProcessorPil **Declarations:** `is_grayscale` (L44), `convert_to_grayscale` (L50), `validate_and_format_image_pairs` (L79), `SuperGlueImageProcessorKwargs` (L107), `SuperGlueImageProcessorPil` (L117). |
| [`src/transformers/models/superglue/image_processing_superglue.py`#L50](../../../../OSS/transformers/src/transformers/models/superglue/image_processing_superglue.py#L50) | Image processor class for SuperGlue.; key declarations: _is_valid_image, validate_and_format_image_pairs, is_grayscale, convert_to_grayscale, SuperGlueImageProcessorKwargs, SuperGlueImageProcessor **Declarations:** `_is_valid_image` (L50), `validate_and_format_image_pairs` (L56), `is_grayscale` (L84), `convert_to_grayscale` (L95), `SuperGlueImageProcessorKwargs` (L114), `SuperGlueImageProcessor` (L124). |
| [`src/transformers/models/superglue/modeling_superglue.py`#L34](../../../../OSS/transformers/src/transformers/models/superglue/modeling_superglue.py#L34) | PyTorch SuperGlue model.; key declarations: concat_pairs, normalize_keypoints, log_sinkhorn_iterations, log_optimal_transport, arange_like, SuperGlueKeypointMatchingOutput, SuperGlueMultiLayerPerceptron, SuperGlueKeypointEncoder **Declarations:** `concat_pairs` (L34), `normalize_keypoints` (L50), `log_sinkhorn_iterations` (L71), `log_optimal_transport` (L100), `arange_like` (L145), `SuperGlueKeypointMatchingOutput` (L159), `SuperGlueMultiLayerPerceptron` (L189), `SuperGlueKeypointEncoder` (L205), `SuperGlueSelfAttention` (L236), `SuperGlueSelfOutput` (L317), `SuperGlueAttention` (L332), `SuperGlueAttentionalPropagation` (L358) … 4 more top-level declarations. |
| [`tests/models/superglue/__init__.py`](../../../../OSS/transformers/tests/models/superglue/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/superglue/test_image_processing_superglue.py`#L38](../../../../OSS/transformers/tests/models/superglue/test_image_processing_superglue.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `random_array` (L38), `random_tensor` (L42), `SuperGlueImageProcessingTester` (L46), `SuperGlueImageProcessingTest` (L100). |
| [`tests/models/superglue/test_modeling_superglue.py`#L37](../../../../OSS/transformers/tests/models/superglue/test_modeling_superglue.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SuperGlueModelTester` (L37), `SuperGlueModelTest` (L120), `prepare_imgs` (L364), `SuperGlueModelIntegrationTest` (L374). |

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
