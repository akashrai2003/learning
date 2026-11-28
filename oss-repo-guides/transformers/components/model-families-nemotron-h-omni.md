# Nemotron H Omni model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nemotron_h_omni.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/nemotron_h_omni.md#L25) | Copyright (c) 2026, NVIDIA CORPORATION. All rights reserved. **Headings:** `NemotronH Omni` (L25), `NemotronH_Omni_Reasoning_V3_Config` (L80), `NemotronH_Omni_Reasoning_V3ImageProcessor` (L84), `NemotronH_Omni_Reasoning_V3VideoProcessor` (L88), `NemotronH_Omni_Reasoning_V3Processor` (L92), `NemotronH_Omni_Reasoning_V3` (L96). |
| [`src/transformers/models/nemotron_h_omni/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nemotron_h_omni/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nemotron_h_omni/configuration_nemotron_h_omni.py`#L28](../../../../OSS/transformers/src/transformers/models/nemotron_h_omni/configuration_nemotron_h_omni.py#L28) | vision_config (`dict` or `RadioConfig`, *optional*):
    Configuration for the RADIO vision encoder. Defaults to a default [`RadioConfig`].
text_config (`dict` or `NemotronHConfig`, *optional*):
    Configuration for the; key declarations: NemotronH_Omni_Reasoning_V3_Config **Declarations:** `NemotronH_Omni_Reasoning_V3_Config` (L28). |
| [`src/transformers/models/nemotron_h_omni/image_processing_nemotron_h_omni.py`#L29](../../../../OSS/transformers/src/transformers/models/nemotron_h_omni/image_processing_nemotron_h_omni.py#L29) | Image processor for the NemotronH Omni model.; key declarations: NemotronH_Omni_Reasoning_V3ImageProcessorKwargs, get_patch_grid_size, get_num_patches_budget, convert_image_to_patches, NemotronH_Omni_Reasoning_V3ImageProcessor **Declarations:** `NemotronH_Omni_Reasoning_V3ImageProcessorKwargs` (L29), `get_patch_grid_size` (L51), `get_num_patches_budget` (L85), `convert_image_to_patches` (L98), `NemotronH_Omni_Reasoning_V3ImageProcessor` (L111). |
| [`src/transformers/models/nemotron_h_omni/modeling_nemotron_h_omni.py`#L41](../../../../OSS/transformers/src/transformers/models/nemotron_h_omni/modeling_nemotron_h_omni.py#L41) | Computes the Efficient Video Sampling retention mask of one video: every token of the first tubelet is kept, and
of the others, the ones least similar to the same position in the previous tubelet.

Args:
    video_embeds; key declarations: NemotronH_Omni_RMSNorm, NemotronH_Omni_Reasoning_V3MultiModalProjector, NemotronH_Omni_Reasoning_V3PreTrainedModel, compute_retention_mask, NemotronH_Omni_Reasoning_V3 **Declarations:** `NemotronH_Omni_RMSNorm` (L41), `NemotronH_Omni_Reasoning_V3MultiModalProjector` (L63), `NemotronH_Omni_Reasoning_V3PreTrainedModel` (L80), `compute_retention_mask` (L91), `NemotronH_Omni_Reasoning_V3` (L126). |
| [`src/transformers/models/nemotron_h_omni/modular_nemotron_h_omni.py`#L44](../../../../OSS/transformers/src/transformers/models/nemotron_h_omni/modular_nemotron_h_omni.py#L44) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `NemotronH_Omni_RMSNorm` (L44), `compute_retention_mask` (L48), `NemotronH_Omni_Reasoning_V3MultiModalProjector` (L83), `NemotronH_Omni_Reasoning_V3PreTrainedModel` (L93), `NemotronH_Omni_Reasoning_V3` (L104). |
| [`src/transformers/models/nemotron_h_omni/processing_nemotron_h_omni.py`#L40](../../../../OSS/transformers/src/transformers/models/nemotron_h_omni/processing_nemotron_h_omni.py#L40) | Processor for the NemotronH Omni model (image + video + audio + text).; key declarations: NemotronH_Omni_Reasoning_V3Processor **Declarations:** `NemotronH_Omni_Reasoning_V3Processor` (L40). |
| [`src/transformers/models/nemotron_h_omni/video_processing_nemotron_h_omni.py`#L29](../../../../OSS/transformers/src/transformers/models/nemotron_h_omni/video_processing_nemotron_h_omni.py#L29) | Video processor class for NemotronH Omni.; key declarations: NemotronH_Omni_Reasoning_V3VideoProcessorInitKwargs, NemotronH_Omni_Reasoning_V3VideoProcessor **Declarations:** `NemotronH_Omni_Reasoning_V3VideoProcessorInitKwargs` (L29), `NemotronH_Omni_Reasoning_V3VideoProcessor` (L57). |
| [`tests/models/nemotron_h_omni/__init__.py`](../../../../OSS/transformers/tests/models/nemotron_h_omni/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nemotron_h_omni/test_image_processing_nemotron_h_omni.py`#L33](../../../../OSS/transformers/tests/models/nemotron_h_omni/test_image_processing_nemotron_h_omni.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NemotronH_Omni_Reasoning_V3ImageProcessingTest` (L33). |
| [`tests/models/nemotron_h_omni/test_modeling_nemotron_h_omni.py`#L70](../../../../OSS/transformers/tests/models/nemotron_h_omni/test_modeling_nemotron_h_omni.py#L70) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NemotronHOmniVision2TextModelTester` (L70), `NemotronHOmniAudio2TextModelTester` (L150), `NemotronHOmniModelTestMixin` (L246), `NemotronHOmniVision2TextModelTest` (L364), `NemotronHOmniAudio2TextModelTest` (L486), `NemotronH_Omni_Reasoning_V3IntegrationTest` (L522), `NemotronH_Omni_Reasoning_V3SuperVLIntegrationTest` (L619). |
| [`tests/models/nemotron_h_omni/test_processing_nemotron_h_omni.py`#L50](../../../../OSS/transformers/tests/models/nemotron_h_omni/test_processing_nemotron_h_omni.py#L50) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NemotronH_Omni_Reasoning_V3ProcessorTest` (L50). |
| [`tests/models/nemotron_h_omni/test_video_processing_nemotron_h_omni.py`#L34](../../../../OSS/transformers/tests/models/nemotron_h_omni/test_video_processing_nemotron_h_omni.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NemotronHOmniVideoProcessingTest` (L34). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
