# Tests / Pipelines

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 28

## Component responsibility

This test component defines executable behavioral contracts. Read fixtures and shared testers before assertions; connect each test to the production owner, and distinguish fast tiny-config coverage from slow/checkpoint/hardware integration coverage.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`tests/pipelines/__init__.py`](../../../../OSS/transformers/tests/pipelines/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/pipelines/test_pipelines_any_to_any.py`#L58](../../../../OSS/transformers/tests/pipelines/test_pipelines_any_to_any.py#L58) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AnyToAnyPipelineTests` (L58). |
| [`tests/pipelines/test_pipelines_audio_classification.py`#L43](../../../../OSS/transformers/tests/pipelines/test_pipelines_audio_classification.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AudioClassificationPipelineTests` (L43). |
| [`tests/pipelines/test_pipelines_automatic_speech_recognition.py`#L63](../../../../OSS/transformers/tests/pipelines/test_pipelines_automatic_speech_recognition.py#L63) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AutomaticSpeechRecognitionPipelineTests` (L63), `require_ffmpeg` (L1738), `bytes_iter` (L1754), `AudioUtilsTest` (L1760). |
| [`tests/pipelines/test_pipelines_common.py`#L78](../../../../OSS/transformers/tests/pipelines/test_pipelines_common.py#L78) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ANY` (L78), `CommonPipelineTest` (L90), `PipelineScikitCompatTest` (L433), `PipelinePadTest` (L454), `PipelineUtilsTest` (L565), `CustomPipeline` (L903), `CustomPipelineTest` (L923), `DynamicPipelineTester` (L1083). |
| [`tests/pipelines/test_pipelines_decision.py`#L61](../../../../OSS/transformers/tests/pipelines/test_pipelines_decision.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DecisionPipelineTest` (L61). |
| [`tests/pipelines/test_pipelines_depth_estimation.py`#L49](../../../../OSS/transformers/tests/pipelines/test_pipelines_depth_estimation.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `hashimage` (L49), `DepthEstimationPipelineTests` (L58). |
| [`tests/pipelines/test_pipelines_document_question_answering.py`#L71](../../../../OSS/transformers/tests/pipelines/test_pipelines_document_question_answering.py#L71) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DocumentQuestionAnsweringPipelineTests` (L71). |
| [`tests/pipelines/test_pipelines_feature_extraction.py`#L36](../../../../OSS/transformers/tests/pipelines/test_pipelines_feature_extraction.py#L36) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FeatureExtractionPipelineTests` (L36). |
| [`tests/pipelines/test_pipelines_fill_mask.py`#L35](../../../../OSS/transformers/tests/pipelines/test_pipelines_fill_mask.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FillMaskPipelineTests` (L35). |
| [`tests/pipelines/test_pipelines_image_classification.py`#L55](../../../../OSS/transformers/tests/pipelines/test_pipelines_image_classification.py#L55) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ImageClassificationPipelineTests` (L55). |
| [`tests/pipelines/test_pipelines_image_feature_extraction.py`#L39](../../../../OSS/transformers/tests/pipelines/test_pipelines_image_feature_extraction.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `prepare_img` (L39), `ImageFeatureExtractionPipelineTests` (L45). |
| [`tests/pipelines/test_pipelines_image_segmentation.py`#L60](../../../../OSS/transformers/tests/pipelines/test_pipelines_image_segmentation.py#L60) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `hashimage` (L60), `mask_to_test_readable` (L65), `mask_to_test_readable_only_shape` (L72), `ImageSegmentationPipelineTests` (L82). |
| [`tests/pipelines/test_pipelines_image_text_to_text.py`#L48](../../../../OSS/transformers/tests/pipelines/test_pipelines_image_text_to_text.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ImageTextToTextPipelineTests` (L48). |
| [`tests/pipelines/test_pipelines_keypoint_matching.py`#L37](../../../../OSS/transformers/tests/pipelines/test_pipelines_keypoint_matching.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `KeypointMatchingPipelineTests` (L37). |
| [`tests/pipelines/test_pipelines_mask_generation.py`#L53](../../../../OSS/transformers/tests/pipelines/test_pipelines_mask_generation.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `hashimage` (L53), `mask_to_test_readable` (L58), `MaskGenerationPipelineTests` (L67). |
| [`tests/pipelines/test_pipelines_object_detection.py`#L56](../../../../OSS/transformers/tests/pipelines/test_pipelines_object_detection.py#L56) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ObjectDetectionPipelineTests` (L56). |
| [`tests/pipelines/test_pipelines_question_answering.py`](../../../../OSS/transformers/tests/pipelines/test_pipelines_question_answering.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/pipelines/test_pipelines_table_question_answering.py`#L32](../../../../OSS/transformers/tests/pipelines/test_pipelines_table_question_answering.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TQAPipelineTests` (L32). |
| [`tests/pipelines/test_pipelines_text_classification.py`#L45](../../../../OSS/transformers/tests/pipelines/test_pipelines_text_classification.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TextClassificationPipelineTests` (L45). |
| [`tests/pipelines/test_pipelines_text_generation.py`#L41](../../../../OSS/transformers/tests/pipelines/test_pipelines_text_generation.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TextGenerationPipelineTests` (L41). |
| [`tests/pipelines/test_pipelines_text_to_audio.py`#L40](../../../../OSS/transformers/tests/pipelines/test_pipelines_text_to_audio.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TextToAudioPipelineTests` (L40). |
| [`tests/pipelines/test_pipelines_token_classification.py`#L52](../../../../OSS/transformers/tests/pipelines/test_pipelines_token_classification.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `TokenClassificationPipelineTests` (L52), `TokenClassificationArgumentHandlerTestCase` (L1039). |
| [`tests/pipelines/test_pipelines_video_classification.py`#L46](../../../../OSS/transformers/tests/pipelines/test_pipelines_video_classification.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `VideoClassificationPipelineTests` (L46). |
| [`tests/pipelines/test_pipelines_zero_shot.py`#L43](../../../../OSS/transformers/tests/pipelines/test_pipelines_zero_shot.py#L43) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ZeroShotClassificationPipelineTests` (L43). |
| [`tests/pipelines/test_pipelines_zero_shot_audio_classification.py`#L25](../../../../OSS/transformers/tests/pipelines/test_pipelines_zero_shot_audio_classification.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ZeroShotAudioClassificationPipelineTests` (L25). |
| [`tests/pipelines/test_pipelines_zero_shot_image_classification.py`#L45](../../../../OSS/transformers/tests/pipelines/test_pipelines_zero_shot_image_classification.py#L45) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ZeroShotImageClassificationPipelineTests` (L45). |
| [`tests/pipelines/test_pipelines_zero_shot_object_detection.py`#L47](../../../../OSS/transformers/tests/pipelines/test_pipelines_zero_shot_object_detection.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ZeroShotObjectDetectionPipelineTests` (L47). |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 28 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
