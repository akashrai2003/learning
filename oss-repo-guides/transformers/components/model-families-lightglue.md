# Lightglue model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lightglue.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/lightglue.md#L22) | Licensed under the MIT License; you may not use this file except in compliance with **Headings:** `LightGlue` (L22), `{'keypoint_image_0': {'x': ..., 'y': ...}, 'keypoint_image_1': {'x': ..., 'y': ...}, 'score': ...}` (L49), `Post-process to get keypoints and matches` (L77), `Notes` (L85), `Resources` (L138), `LightGlueConfig` (L142). |
| [`src/transformers/models/lightglue/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lightglue/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lightglue/configuration_lightglue.py`#L30](../../../../OSS/transformers/src/transformers/models/lightglue/configuration_lightglue.py#L30) | keypoint_detector_config (`Union[AutoConfig, dict]`,  *optional*, defaults to `SuperPointConfig`):
    The config object or dictionary of the keypoint detector.
descriptor_dim (`int`, *optional*, defaults to 256):
    Th; key declarations: LightGlueConfig **Declarations:** `LightGlueConfig` (L30). |
| [`src/transformers/models/lightglue/convert_lightglue_to_hf.py`#L33](../../../../OSS/transformers/src/transformers/models/lightglue/convert_lightglue_to_hf.py#L33) | This function should be applied only once, on the concatenated keys to efficiently rename using
the key mappings.; key declarations: prepare_imgs, verify_model_outputs, convert_old_keys_to_new_keys, add_keypoint_detector_state_dict, split_weights, write_model, write_image_processor **Declarations:** `prepare_imgs` (L33), `verify_model_outputs` (L42), `convert_old_keys_to_new_keys` (L92), `add_keypoint_detector_state_dict` (L110), `split_weights` (L118), `write_model` (L149), `write_image_processor` (L228). |
| [`src/transformers/models/lightglue/image_processing_lightglue.py`#L47](../../../../OSS/transformers/src/transformers/models/lightglue/image_processing_lightglue.py#L47) | do_grayscale (`bool`, *optional*, defaults to `self.do_grayscale`):
    Whether to convert the image to grayscale. Can be overridden by `do_grayscale` in the `preprocess` method.; key declarations: LightGlueImageProcessorKwargs, _is_valid_image, validate_and_format_image_pairs, is_grayscale, convert_to_grayscale, LightGlueImageProcessor **Declarations:** `LightGlueImageProcessorKwargs` (L47), `_is_valid_image` (L56), `validate_and_format_image_pairs` (L62), `is_grayscale` (L90), `convert_to_grayscale` (L101), `LightGlueImageProcessor` (L121). |
| [`src/transformers/models/lightglue/image_processing_pil_lightglue.py`#L49](../../../../OSS/transformers/src/transformers/models/lightglue/image_processing_pil_lightglue.py#L49) | do_grayscale (`bool`, *optional*, defaults to `self.do_grayscale`):
    Whether to convert the image to grayscale. Can be overridden by `do_grayscale` in the `preprocess` method.; key declarations: LightGlueImageProcessorKwargs, is_grayscale, convert_to_grayscale, validate_and_format_image_pairs, LightGlueImageProcessorPil **Declarations:** `LightGlueImageProcessorKwargs` (L49), `is_grayscale` (L58), `convert_to_grayscale` (L64), `validate_and_format_image_pairs` (L93), `LightGlueImageProcessorPil` (L122). |
| [`src/transformers/models/lightglue/modeling_lightglue.py`#L49](../../../../OSS/transformers/src/transformers/models/lightglue/modeling_lightglue.py#L49) | loss (`torch.Tensor` of shape `(1,)`, *optional*):
    Loss computed during training.
matches (`torch.Tensor` of shape `(batch_size, 2, num_matches)`):
    Index of keypoint matched in the other image.
matching_scores (`; key declarations: LightGlueKeypointMatchingOutput, LightGluePositionalEncoder, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, LightGlueAttention, LightGlueMLP **Declarations:** `LightGlueKeypointMatchingOutput` (L49), `LightGluePositionalEncoder` (L84), `rotate_half` (L101), `apply_rotary_pos_emb` (L109), `repeat_kv` (L137), `eager_attention_forward` (L149), `LightGlueAttention` (L174), `LightGlueMLP` (L246), `LightGlueTransformerLayer` (L263), `sigmoid_log_double_softmax` (L346), `LightGlueMatchAssignmentLayer` (L361), `LightGlueTokenConfidenceLayer` (L402) … 4 more top-level declarations. |
| [`src/transformers/models/lightglue/modular_lightglue.py`#L44](../../../../OSS/transformers/src/transformers/models/lightglue/modular_lightglue.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LightGlueConfig` (L44), `LightGlueKeypointMatchingOutput` (L118), `LightGlueImageProcessorKwargs` (L153), `LightGlueImageProcessor` (L157), `LightGlueImageProcessorPil` (L161), `LightGluePositionalEncoder` (L165), `LightGlueAttention` (L183), `LightGlueMLP` (L233), `LightGlueTransformerLayer` (L247), `sigmoid_log_double_softmax` (L330), `LightGlueMatchAssignmentLayer` (L345), `LightGlueTokenConfidenceLayer` (L386) … 4 more top-level declarations. |
| [`tests/models/lightglue/__init__.py`](../../../../OSS/transformers/tests/models/lightglue/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lightglue/test_image_processing_lightglue.py`#L31](../../../../OSS/transformers/tests/models/lightglue/test_image_processing_lightglue.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `random_array` (L31), `random_tensor` (L35), `LightGlueImageProcessingTester` (L39), `LightGlueImageProcessingTest` (L75). |
| [`tests/models/lightglue/test_modeling_lightglue.py`#L37](../../../../OSS/transformers/tests/models/lightglue/test_modeling_lightglue.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LightGlueModelTester` (L37), `LightGlueModelTest` (L126), `prepare_imgs` (L300), `LightGlueModelIntegrationTest` (L311). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
