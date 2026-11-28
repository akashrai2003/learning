# Superpoint model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/superpoint.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/superpoint.md#L22) | Licensed under the MIT License; you may not use this file except in compliance with **Headings:** `SuperPoint` (L22), `Post-process to get keypoints, scores, and descriptors` (L58), `Notes` (L66), `Resources` (L123), `SuperPointConfig` (L127), `SuperPointImageProcessor` (L131). |
| [`src/transformers/models/superpoint/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/superpoint/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/superpoint/configuration_superpoint.py`#L24](../../../../OSS/transformers/src/transformers/models/superpoint/configuration_superpoint.py#L24) | encoder_hidden_sizes (`List`, *optional*, defaults to `[64, 64, 128, 128]`):
    The number of channels in each convolutional layer in the encoder.
keypoint_decoder_dim (`int`, *optional*, defaults to 65):
    The output; key declarations: SuperPointConfig **Declarations:** `SuperPointConfig` (L24). |
| [`src/transformers/models/superpoint/convert_superpoint_to_pytorch.py`#L25](../../../../OSS/transformers/src/transformers/models/superpoint/convert_superpoint_to_pytorch.py#L25) | Copy/paste/tweak model's weights to our SuperPoint structure.; key declarations: get_superpoint_config, create_rename_keys, rename_key, prepare_imgs, convert_superpoint_checkpoint **Declarations:** `get_superpoint_config` (L25), `create_rename_keys` (L41), `rename_key` (L77), `prepare_imgs` (L82), `convert_superpoint_checkpoint` (L93). |
| [`src/transformers/models/superpoint/image_processing_pil_superpoint.py`#L34](../../../../OSS/transformers/src/transformers/models/superpoint/image_processing_pil_superpoint.py#L34) | Image processor class for SuperPoint.; key declarations: is_grayscale, convert_to_grayscale, SuperPointImageProcessorKwargs, SuperPointImageProcessorPil **Declarations:** `is_grayscale` (L34), `convert_to_grayscale` (L41), `SuperPointImageProcessorKwargs` (L62), `SuperPointImageProcessorPil` (L72). |
| [`src/transformers/models/superpoint/image_processing_superpoint.py`#L34](../../../../OSS/transformers/src/transformers/models/superpoint/image_processing_superpoint.py#L34) | Image processor class for SuperPoint.; key declarations: SuperPointImageProcessorKwargs, is_grayscale, convert_to_grayscale, SuperPointImageProcessor **Declarations:** `SuperPointImageProcessorKwargs` (L34), `is_grayscale` (L43), `convert_to_grayscale` (L52), `SuperPointImageProcessor` (L70). |
| [`src/transformers/models/superpoint/modeling_superpoint.py`#L37](../../../../OSS/transformers/src/transformers/models/superpoint/modeling_superpoint.py#L37) | PyTorch SuperPoint model.; key declarations: remove_keypoints_from_borders, top_k_keypoints, simple_nms, SuperPointKeypointDescriptionOutput, SuperPointConvBlock, SuperPointEncoder, SuperPointInterestPointDecoder, SuperPointDescriptorDecoder **Declarations:** `remove_keypoints_from_borders` (L37), `top_k_keypoints` (L47), `simple_nms` (L55), `SuperPointKeypointDescriptionOutput` (L83), `SuperPointConvBlock` (L110), `SuperPointEncoder` (L140), `SuperPointInterestPointDecoder` (L190), `SuperPointDescriptorDecoder` (L262), `SuperPointPreTrainedModel` (L323), `SuperPointForKeypointDetection` (L352). |
| [`tests/models/superpoint/__init__.py`](../../../../OSS/transformers/tests/models/superpoint/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/superpoint/test_image_processing_superpoint.py`#L30](../../../../OSS/transformers/tests/models/superpoint/test_image_processing_superpoint.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SuperPointImageProcessingTester` (L30), `SuperPointImageProcessingTest` (L58). |
| [`tests/models/superpoint/test_modeling_superpoint.py`#L48](../../../../OSS/transformers/tests/models/superpoint/test_modeling_superpoint.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SuperPointModelTester` (L48), `SuperPointModelTest` (L123), `prepare_imgs` (L274), `SuperPointModelIntegrationTest` (L282). |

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
