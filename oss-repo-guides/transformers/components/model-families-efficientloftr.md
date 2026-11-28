# Efficientloftr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/efficientloftr.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/efficientloftr.md#L22) | Licensed under the MIT License; you may not use this file except in compliance with **Headings:** `EfficientLoFTR` (L22), `{'keypoint_image_0': {'x': ..., 'y': ...}, 'keypoint_image_1': {'x': ..., 'y': ...}, 'score': ...}` (L47), `Post-process to get keypoints and matches` (L75), `Notes` (L83), `Resources` (L138), `EfficientLoFTRConfig` (L143). |
| [`src/transformers/models/efficientloftr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/efficientloftr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/efficientloftr/configuration_efficientloftr.py`#L24](../../../../OSS/transformers/src/transformers/models/efficientloftr/configuration_efficientloftr.py#L24) | stage_num_blocks (`List`, *optional*, defaults to [1, 2, 4, 14]):
    The number of blocks in each stages
stage_stride (`List`, *optional*, defaults to [2, 1, 2, 2]):
    The stride used in each stage
q_aggregation_kerne; key declarations: EfficientLoFTRConfig **Declarations:** `EfficientLoFTRConfig` (L24). |
| [`src/transformers/models/efficientloftr/convert_efficientloftr_to_hf.py`#L34](../../../../OSS/transformers/src/transformers/models/efficientloftr/convert_efficientloftr_to_hf.py#L34) | This function should be applied only once, on the concatenated keys to efficiently rename using
the key mappings.; key declarations: prepare_imgs, verify_model_outputs, convert_old_keys_to_new_keys, write_model, write_image_processor **Declarations:** `prepare_imgs` (L34), `verify_model_outputs` (L41), `convert_old_keys_to_new_keys` (L109), `write_model` (L128), `write_image_processor` (L201). |
| [`src/transformers/models/efficientloftr/image_processing_efficientloftr.py`#L36](../../../../OSS/transformers/src/transformers/models/efficientloftr/image_processing_efficientloftr.py#L36) | do_grayscale (`bool`, *optional*, defaults to `self.do_grayscale`):
    Whether to convert the image to grayscale. Can be overridden by `do_grayscale` in the `preprocess` method.; key declarations: EfficientLoFTRImageProcessorKwargs, _is_valid_image, validate_and_format_image_pairs, is_grayscale, convert_to_grayscale, EfficientLoFTRImageProcessor **Declarations:** `EfficientLoFTRImageProcessorKwargs` (L36), `_is_valid_image` (L45), `validate_and_format_image_pairs` (L51), `is_grayscale` (L79), `convert_to_grayscale` (L90), `EfficientLoFTRImageProcessor` (L110). |
| [`src/transformers/models/efficientloftr/image_processing_pil_efficientloftr.py`#L35](../../../../OSS/transformers/src/transformers/models/efficientloftr/image_processing_pil_efficientloftr.py#L35) | do_grayscale (`bool`, *optional*, defaults to `self.do_grayscale`):
    Whether to convert the image to grayscale. Can be overridden by `do_grayscale` in the `preprocess` method.; key declarations: EfficientLoFTRImageProcessorKwargs, is_grayscale, convert_to_grayscale, validate_and_format_image_pairs, EfficientLoFTRImageProcessorPil **Declarations:** `EfficientLoFTRImageProcessorKwargs` (L35), `is_grayscale` (L44), `convert_to_grayscale` (L50), `validate_and_format_image_pairs` (L79), `EfficientLoFTRImageProcessorPil` (L108). |
| [`src/transformers/models/efficientloftr/modeling_efficientloftr.py`#L48](../../../../OSS/transformers/src/transformers/models/efficientloftr/modeling_efficientloftr.py#L48) | loss (`torch.Tensor` of shape `(1,)`, *optional*):
    Loss computed during training.
matches (`torch.Tensor` of shape `(batch_size, 2, num_matches)`):
    Index of keypoint matched in the other image.
matching_scores (`; key declarations: EfficientLoFTRKeypointMatchingOutput, compute_embeddings, EfficientLoFTRRotaryEmbedding, EfficientLoFTRConvNormLayer, EfficientLoFTRRepVGGBlock, EfficientLoFTRRepVGGStage, EfficientLoFTRepVGG, EfficientLoFTRAggregationLayer **Declarations:** `EfficientLoFTRKeypointMatchingOutput` (L48), `compute_embeddings` (L76), `EfficientLoFTRRotaryEmbedding` (L89), `EfficientLoFTRConvNormLayer` (L142), `EfficientLoFTRRepVGGBlock` (L163), `EfficientLoFTRRepVGGStage` (L193), `EfficientLoFTRepVGG` (L212), `EfficientLoFTRAggregationLayer` (L233), `rotate_half` (L272), `apply_rotary_pos_emb` (L281), `repeat_kv` (L310), `eager_attention_forward` (L323) … 12 more top-level declarations. |
| [`src/transformers/models/efficientloftr/modular_efficientloftr.py`#L16](../../../../OSS/transformers/src/transformers/models/efficientloftr/modular_efficientloftr.py#L16) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `EfficientLoFTRImageProcessor` (L16), `EfficientLoFTRImageProcessorPil` (L77). |
| [`tests/models/efficientloftr/__init__.py`](../../../../OSS/transformers/tests/models/efficientloftr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/efficientloftr/test_image_processing_efficientloftr.py`#L38](../../../../OSS/transformers/tests/models/efficientloftr/test_image_processing_efficientloftr.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `random_array` (L38), `random_tensor` (L42), `EfficientLoFTRImageProcessingTester` (L46), `EfficientLoFTRImageProcessingTest` (L100). |
| [`tests/models/efficientloftr/test_modeling_efficientloftr.py`#L44](../../../../OSS/transformers/tests/models/efficientloftr/test_modeling_efficientloftr.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `EfficientLoFTRModelTester` (L44), `EfficientLoFTRModelTest` (L134), `prepare_imgs` (L428), `EfficientLoFTRModelIntegrationTest` (L438). |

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
