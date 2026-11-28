# vLLM model family: Llava

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 5

## Component boundary

This page groups the `Llava` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/llava.py#L73`](../../../../OSS/vllm/vllm/model_executor/models/llava.py#L73) | Dimensions: **Symbols:** `LlavaImagePixelInputs` (L73), `PixtralHFImagePixelInputs` (L88), `LlavaImageEmbeddingInputs` (L106), `LlavaMultiModalProjector` (L123), `__init__` (L124), `forward` (L151), `LlavaLikeConfig` (L158), `LlavaLikeProcessor` (L165). |
| [`vllm/model_executor/models/llava_next.py#L49`](../../../../OSS/vllm/vllm/model_executor/models/llava_next.py#L49) | Dimensions: **Symbols:** `LlavaNextImagePixelInputs` (L49), `LlavaNextImageEmbeddingInputs` (L71), `LlavaNextLikeConfig` (L88), `LlavaNextProcessingInfo` (L92), `get_hf_config` (L93), `get_hf_processor` (L96), `get_num_image_tokens` (L108), `_get_num_unpadded_features` (L146). |
| [`vllm/model_executor/models/llava_next_video.py#L58`](../../../../OSS/vllm/vllm/model_executor/models/llava_next_video.py#L58) | Dimensions: **Symbols:** `LlavaNextVideoPixelInputs` (L58), `LlavaNextVideoProcessingInfo` (L80), `get_hf_config` (L81), `get_vision_encoder_info` (L84), `get_hf_processor` (L87), `get_supported_mm_limits` (L90), `get_image_size_with_most_features` (L93), `_get_num_frame_tokens` (L98). |
| [`vllm/model_executor/models/llava_onevision.py#L71`](../../../../OSS/vllm/vllm/model_executor/models/llava_onevision.py#L71) | Dimensions: **Symbols:** `LlavaOnevisionVideoPixelInputs` (L71), `LlavaOnevisionImagePixelInputs` (L92), `LlavaOnevisionImageEmbeddingInputs` (L114), `LlavaOnevisionLikeConfig` (L134), `LlavaOnevisionInputsByModality` (L138), `LlavaOnevisionProcessingInfo` (L143), `get_hf_config` (L146), `get_hf_processor` (L149). |
| [`vllm/model_executor/models/llava_onevision2.py#L123`](../../../../OSS/vllm/vllm/model_executor/models/llava_onevision2.py#L123) | Inference-only LLaVA-OneVision-2 (OV2) model for vLLM. **Symbols:** `_load_ov2_processor` (L123), `_pack_timestamps` (L199), `_validate_video_source` (L209), `_validate_video_sources` (L279), `prepare_codec_video_input` (L304), `_extract_codec_video_paths` (L325), `_path_from` (L328), `_codec_fps_for` (L353). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
