# Src / Transformers / Pipelines

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 29

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/pipelines/__init__.py`#L102](../../../../OSS/transformers/src/transformers/pipelines/__init__.py#L102) | Resolve a pipeline impl: dotted-path string -> class, or pass through a class unchanged.; key declarations: _resolve_impl, _resolve_deprecated_task, get_supported_tasks, get_task, check_task, clean_custom_task, pipeline, pipeline **Declarations:** `_resolve_impl` (L102), `_resolve_deprecated_task` (L362), `get_supported_tasks` (L386), `get_task` (L393), `check_task` (L409), `clean_custom_task` (L449), `pipeline` (L474), `pipeline` (L476), `pipeline` (L478), `pipeline` (L480), `pipeline` (L482), `pipeline` (L484) … 12 more top-level declarations. |
| [`src/transformers/pipelines/any_to_any.py`#L48](../../../../OSS/transformers/src/transformers/pipelines/any_to_any.py#L48) | This class is intended to just be used internally in this pipeline and not exposed to users. We convert chats
to this format because the rest of the pipeline code tends to assume that lists of messages are
actually a bat; key declarations: ReturnType, Chat, AnyToAnyPipeline **Declarations:** `ReturnType` (L48), `Chat` (L54), `AnyToAnyPipeline` (L67). |
| [`src/transformers/pipelines/audio_classification.py`#L31](../../../../OSS/transformers/src/transformers/pipelines/audio_classification.py#L31) | Helper function to read an audio file through ffmpeg.; key declarations: ffmpeg_read, AudioClassificationPipeline **Declarations:** `ffmpeg_read` (L31), `AudioClassificationPipeline` (L68). |
| [`src/transformers/pipelines/audio_utils.py`#L9](../../../../OSS/transformers/src/transformers/pipelines/audio_utils.py#L9) | Helper function to read an audio file through ffmpeg.; key declarations: ffmpeg_read, ffmpeg_microphone, ffmpeg_microphone_live, chunk_bytes_iter, _ffmpeg_stream, _get_microphone_name **Declarations:** `ffmpeg_read` (L9), `ffmpeg_microphone` (L48), `ffmpeg_microphone_live` (L132), `chunk_bytes_iter` (L227), `_ffmpeg_stream` (L262), `_get_microphone_name` (L278). |
| [`src/transformers/pipelines/automatic_speech_recognition.py`#L42](../../../../OSS/transformers/src/transformers/pipelines/automatic_speech_recognition.py#L42) | Reduce a waveform to a single channel, or refuse when the layout is ambiguous.

The pipeline reads audio as `(channels, samples)`, which is what torchcodec returns
and what `datasets` returned before 4.0. Anything else i; key declarations: _to_mono, rescale_stride, chunk_iter, _find_longest_common_sequence, AutomaticSpeechRecognitionPipeline **Declarations:** `_to_mono` (L42), `rescale_stride` (L76), `chunk_iter` (L96), `_find_longest_common_sequence` (L122), `AutomaticSpeechRecognitionPipeline` (L147). |
| [`src/transformers/pipelines/base.py`#L75](../../../../OSS/transformers/src/transformers/pipelines/base.py#L75) | Load a model.

If `model` is instantiated, this function will just return it. Otherwise `model` is
actually a checkpoint name and this method will try to instantiate it using `model_classes`. Since we don't want to
insta; key declarations: no_collate_fn, _reform_generator, _pad, pad_collate_fn, load_model, get_default_model_and_revision, load_assistant_model, PipelineException **Declarations:** `no_collate_fn` (L75), `_reform_generator` (L81), `_pad` (L88), `pad_collate_fn` (L126), `load_model` (L193), `get_default_model_and_revision` (L293), `load_assistant_model` (L323), `PipelineException` (L375), `ArgumentHandler` (L392), `PipelineDataFormat` (L402), `CsvPipelineDataFormat` (L515), `JsonPipelineDataFormat` (L559) … 6 more top-level declarations. |
| [`src/transformers/pipelines/decision.py`#L15](../../../../OSS/transformers/src/transformers/pipelines/decision.py#L15) | Decision pipeline: answers typed questions (`choice`, `score`, `noul`) about a `state` with a probability for every
option, from one forward pass per prompt (the System One API of Jev-like models). The decision config (s; key declarations: DecisionPipeline **Declarations:** `DecisionPipeline` (L15). |
| [`src/transformers/pipelines/depth_estimation.py`#L25](../../../../OSS/transformers/src/transformers/pipelines/depth_estimation.py#L25) | Depth estimation pipeline using any `AutoModelForDepthEstimation`. This pipeline predicts the depth of an image.

Example:

```python
>>> from transformers import pipeline

>>> depth_estimator = pipeline(task="depth-esti; key declarations: DepthEstimationPipeline **Declarations:** `DepthEstimationPipeline` (L25). |
| [`src/transformers/pipelines/document_question_answering.py`#L53](../../../../OSS/transformers/src/transformers/pipelines/document_question_answering.py#L53) | Take the output of any `ModelForQuestionAnswering` and will generate probabilities for each span to be the actual
answer.

In addition, it filters out some unwanted/impossible cases like answer len being greater than max; key declarations: normalize_box, decode_spans, select_starts_ends, apply_tesseract, ModelType, DocumentQuestionAnsweringPipeline **Declarations:** `normalize_box` (L53), `decode_spans` (L62), `select_starts_ends` (L112), `apply_tesseract` (L166), `ModelType` (L199), `DocumentQuestionAnsweringPipeline` (L206). |
| [`src/transformers/pipelines/feature_extraction.py`#L15](../../../../OSS/transformers/src/transformers/pipelines/feature_extraction.py#L15) | Feature extraction pipeline uses no model head. This pipeline extracts the hidden states from the base
transformer, which can be used as features in downstream tasks.

Example:

```python
>>> from transformers import pip; key declarations: FeatureExtractionPipeline **Declarations:** `FeatureExtractionPipeline` (L15). |
| [`src/transformers/pipelines/fill_mask.py`#L28](../../../../OSS/transformers/src/transformers/pipelines/fill_mask.py#L28) | Python implementation/support module; key declarations: FillMaskPipeline **Declarations:** `FillMaskPipeline` (L28). |
| [`src/transformers/pipelines/image_classification.py`#L43](../../../../OSS/transformers/src/transformers/pipelines/image_classification.py#L43) | Generated/copy-linked implementation from `transformers.pipelines.text_classification.sigmoid`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.pipelines.text_classification.sigmoid`. **Declarations:** `sigmoid` (L43), `softmax` (L48), `ClassificationFunction` (L55), `ImageClassificationPipeline` (L74). |
| [`src/transformers/pipelines/image_feature_extraction.py`#L23](../../../../OSS/transformers/src/transformers/pipelines/image_feature_extraction.py#L23) | Image feature extraction pipeline uses no model head. This pipeline extracts the hidden states from the base
transformer, which can be used as features in downstream tasks.

Example:

```python
>>> from transformers impo; key declarations: ImageFeatureExtractionPipeline **Declarations:** `ImageFeatureExtractionPipeline` (L23). |
| [`src/transformers/pipelines/image_segmentation.py`#L27](../../../../OSS/transformers/src/transformers/pipelines/image_segmentation.py#L27) | Image segmentation pipeline using any `AutoModelForXXXSegmentation`. This pipeline predicts masks of objects and
their classes.

Example:

```python
>>> from transformers import pipeline

>>> segmenter = pipeline(model="; key declarations: ImageSegmentationPipeline **Declarations:** `ImageSegmentationPipeline` (L27). |
| [`src/transformers/pipelines/image_text_to_text.py`#L46](../../../../OSS/transformers/src/transformers/pipelines/image_text_to_text.py#L46) | Image-text-to-text pipeline using an `AutoModelForImageTextToText`. This pipeline generates text given an image and text.
When the underlying model is a conversational model, it can also accept one or more chats,
in whic; key declarations: ReturnType, ImageTextToTextPipeline **Declarations:** `ReturnType` (L46), `ImageTextToTextPipeline` (L53). |
| [`src/transformers/pipelines/keypoint_matching.py`#L32](../../../../OSS/transformers/src/transformers/pipelines/keypoint_matching.py#L32) | Keypoint matching pipeline using any `AutoModelForKeypointMatching`. This pipeline matches keypoints between two images.; key declarations: Keypoint, Match, validate_image_pairs, KeypointMatchingPipeline **Declarations:** `Keypoint` (L32), `Match` (L37), `validate_image_pairs` (L43), `KeypointMatchingPipeline` (L67). |
| [`src/transformers/pipelines/mask_generation.py`#L36](../../../../OSS/transformers/src/transformers/pipelines/mask_generation.py#L36) | Automatic mask generation for images using `SamForMaskGeneration`. This pipeline predicts binary masks for an
image, given an image. It is a `ChunkPipeline` because you can separate the points in a mini-batch in order to; key declarations: MaskGenerationPipeline **Declarations:** `MaskGenerationPipeline` (L36). |
| [`src/transformers/pipelines/object_detection.py`#L26](../../../../OSS/transformers/src/transformers/pipelines/object_detection.py#L26) | Object detection pipeline using any `AutoModelForObjectDetection`. This pipeline predicts bounding boxes of objects
and their classes.

Example:

```python
>>> from transformers import pipeline

>>> detector = pipeline(m; key declarations: ObjectDetectionPipeline **Declarations:** `ObjectDetectionPipeline` (L26). |
| [`src/transformers/pipelines/pt_utils.py`#L8](../../../../OSS/transformers/src/transformers/pipelines/pt_utils.py#L8) | Roughly equivalent to

```
packed =  []
for item in loader:
    packed.append(item)
    if item["is_last"]:
        yield packed
        packed = []
```

    but it also handles cases where `item` are batched (meaning it; key declarations: PipelineDataset, PipelineIterator, PipelineChunkIterator, PipelinePackIterator, KeyDataset, KeyPairDataset **Declarations:** `PipelineDataset` (L8), `PipelineIterator` (L23), `PipelineChunkIterator` (L156), `PipelinePackIterator` (L201), `KeyDataset` (L301), `KeyPairDataset` (L313). |
| [`src/transformers/pipelines/table_question_answering.py`#L24](../../../../OSS/transformers/src/transformers/pipelines/table_question_answering.py#L24) | Handles arguments for the TableQuestionAnsweringPipeline; key declarations: TableQuestionAnsweringArgumentHandler, TableQuestionAnsweringPipeline **Declarations:** `TableQuestionAnsweringArgumentHandler` (L24), `TableQuestionAnsweringPipeline` (L78). |
| [`src/transformers/pipelines/text_classification.py`#L14](../../../../OSS/transformers/src/transformers/pipelines/text_classification.py#L14) | Text classification pipeline using any `ModelForSequenceClassification`. See the [sequence classification
examples](../../../../OSS/transformers/docs/source/en/tasks/sequence_classification.md) for more information.

Example:

```python
>>> from transformer; key declarations: sigmoid, softmax, ClassificationFunction, TextClassificationPipeline **Declarations:** `sigmoid` (L14), `softmax` (L18), `ClassificationFunction` (L24), `TextClassificationPipeline` (L43). |
| [`src/transformers/pipelines/text_generation.py`#L16](../../../../OSS/transformers/src/transformers/pipelines/text_generation.py#L16) | Language generation pipeline using any `ModelWithLMHead` or `ModelForCausalLM`. This pipeline predicts the words
that will follow a specified text prompt. When the underlying model is a conversational model, it can also ; key declarations: ReturnType, TextGenerationPipeline **Declarations:** `ReturnType` (L16), `TextGenerationPipeline` (L23). |
| [`src/transformers/pipelines/text_to_audio.py`#L34](../../../../OSS/transformers/src/transformers/pipelines/text_to_audio.py#L34) | audio (`AudioInput`):
    The generated audio waveform.
sampling_rate (`int`):
    The sampling rate of the generated audio waveform.; key declarations: AudioOutput, TextToAudioPipeline **Declarations:** `AudioOutput` (L34), `TextToAudioPipeline` (L46). |
| [`src/transformers/pipelines/token_classification.py`#L21](../../../../OSS/transformers/src/transformers/pipelines/token_classification.py#L21) | Handles arguments for token classification.; key declarations: TokenClassificationArgumentHandler, AggregationStrategy, TokenClassificationPipeline **Declarations:** `TokenClassificationArgumentHandler` (L21), `AggregationStrategy` (L50), `TokenClassificationPipeline` (L91). |
| [`src/transformers/pipelines/video_classification.py`#L41](../../../../OSS/transformers/src/transformers/pipelines/video_classification.py#L41) | Video classification pipeline using any `AutoModelForVideoClassification`. This pipeline predicts the class of a
video.

This video classification pipeline can currently be loaded from [`pipeline`] using the following ta; key declarations: VideoClassificationPipeline, read_video_pyav **Declarations:** `VideoClassificationPipeline` (L41), `read_video_pyav` (L196). |
| [`src/transformers/pipelines/zero_shot_audio_classification.py`#L32](../../../../OSS/transformers/src/transformers/pipelines/zero_shot_audio_classification.py#L32) | Zero shot audio classification pipeline using `ClapModel`. This pipeline predicts the class of an audio when you
provide an audio and a set of `candidate_labels`.

<Tip warning={true}>

The default `hypothesis_template` ; key declarations: ZeroShotAudioClassificationPipeline **Declarations:** `ZeroShotAudioClassificationPipeline` (L32). |
| [`src/transformers/pipelines/zero_shot_classification.py`#L13](../../../../OSS/transformers/src/transformers/pipelines/zero_shot_classification.py#L13) | Handles arguments for zero-shot for text classification by turning each possible label into an NLI
premise/hypothesis pair.; key declarations: ZeroShotClassificationArgumentHandler, ZeroShotClassificationPipeline **Declarations:** `ZeroShotClassificationArgumentHandler` (L13), `ZeroShotClassificationPipeline` (L44). |
| [`src/transformers/pipelines/zero_shot_image_classification.py`#L29](../../../../OSS/transformers/src/transformers/pipelines/zero_shot_image_classification.py#L29) | Zero shot image classification pipeline using `CLIPModel`. This pipeline predicts the class of an image when you
provide an image and a set of `candidate_labels`.

Example:

```python
>>> from transformers import pipelin; key declarations: ZeroShotImageClassificationPipeline **Declarations:** `ZeroShotImageClassificationPipeline` (L29). |
| [`src/transformers/pipelines/zero_shot_object_detection.py`#L23](../../../../OSS/transformers/src/transformers/pipelines/zero_shot_object_detection.py#L23) | Zero shot object detection pipeline using `OwlViTForObjectDetection`. This pipeline predicts bounding boxes of
objects when you provide an image and a set of `candidate_labels`.

Example:

```python
>>> from transformers; key declarations: ZeroShotObjectDetectionPipeline **Declarations:** `ZeroShotObjectDetectionPipeline` (L23). |

## Control flow: task name to task result

A pipeline packages preprocessing, model execution, and task-specific postprocessing behind a task name. It is a convenience API over the model and processors; it does not erase their input/output contracts.

1. **Resolve a task.** The public [`pipeline`](../../../../OSS/transformers/src/transformers/pipelines/__init__.py#L759) entry point normalizes task names and delegates to [`PIPELINE_REGISTRY`](../../../../OSS/transformers/src/transformers/pipelines/__init__.py#L349). The registry maps task names/aliases to a pipeline implementation, accepted model classes, and default checkpoint metadata. Follow `check_task` and the selected pipeline class before assuming any task name has a universal default.
2. **Load the pieces.** The shared [`load_model`](../../../../OSS/transformers/src/transformers/pipelines/base.py#L193) helper accepts an already-instantiated model or loads one through the appropriate model class. `Pipeline.__init__` binds the model, tokenizer, feature extractor, image/video processor or composite processor, device, and task. Each task class declares which preprocessing assets it requires or can omit.
3. **Partition parameters.** A task implementation's `_sanitize_parameters` separates constructor/call arguments into preprocessing, model-forward, and postprocessing groups. Generation pipelines also need to distinguish actual generation kwargs from similarly named task options. Read this logic with one task class, not just the base class.
4. **Run input through stages.** [`Pipeline.__call__`](../../../../OSS/transformers/src/transformers/pipelines/base.py#L1244) normalizes chats/generators, chooses batch/worker settings, and routes a single value or an iterator/dataset to the appropriate execution path. The shared [`get_iterator`](../../../../OSS/transformers/src/transformers/pipelines/base.py#L1219) batches and collates; [`run_single`](../../../../OSS/transformers/src/transformers/pipelines/base.py#L1328) runs the per-item path. The base workflow is `preprocess → forward → postprocess`; task subclasses define those contracts and output formatting.
5. **Check semantics at the task layer.** Text classification postprocessing turns logits into labels/scores; ASR handles waveform/channel/chunk/stitching rules; image tasks resize/normalize and may map boxes/masks back to source image coordinates; text generation delegates decoding and formats generated text/chat. These are not interchangeable return types. Follow one concrete task source file in the file map together with its test.

For lists, batching behavior matters; datasets and generators can be consumed lazily. Compare a single input, a list, a dataset, and a generator when learning a task. Keep preprocessing CPU/device transfers, model device placement, model forward, and CPU-side postprocessing distinct in performance reasoning. For throughput-sensitive serving, examine the separate serving engine's scheduling and batching implementation.

### Pipeline study drills

- Starting from a task literal, write the registry selection chain and identify its model classes, checkpoint default, and processor requirements.
- For text classification, record the raw input, tokenized keys/shapes, model logits shape, label mapping, and final output object. Then compare the direct `AutoModelForSequenceClassification` path.
- For automatic speech recognition, trace sample-rate/channel validation, chunking/stride, model output, overlap stitching, and text decode. Match each behavior to a regression assertion.
- Trace a list and a generator through batching and iterator return behavior. State when inputs are materialized and when they remain lazy.
- Use the [`pipeline test component guide`](./tests-pipelines.md) to find task and base-class coverage; identify missing edge cases from the public docs before proposing a fix.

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

**Coverage note:** these 29 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
