# vLLM model family: Qwen 2

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 5

## Component boundary

This page groups the `Qwen 2` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/qwen2_5_omni_thinker.py#L133`](../../../../OSS/vllm/vllm/model_executor/models/qwen2_5_omni_thinker.py#L133) | Inference-only Qwen2.5-Omni model (thinker part). **Symbols:** `_get_feature_tensor` (L133), `unpad_and_flat_audio_features` (L141), `may_interleave_audio_video` (L158), `get_omni_modality_masks` (L169), `check_interleaved_audio_video` (L197), `merge_interleaved_embeddings` (L243), `_merge_embedding_group` (L272), `Qwen2_5OmniAudioFeatureInputs` (L316). |
| [`vllm/model_executor/models/qwen2_5_vl.py#L138`](../../../../OSS/vllm/vllm/model_executor/models/qwen2_5_vl.py#L138) | Inference-only Qwen2.5-VL model compatible with HuggingFace weights. **Symbols:** `Qwen2_5_VLImagePixelInputs` (L138), `Qwen2_5_VLImageEmbeddingInputs` (L164), `Qwen2_5_VLVideoPixelInputs` (L197), `Qwen2_5_VLVideoEmbeddingInputs` (L236), `Qwen2_5_VisionMLP` (L282), `__init__` (L283), `forward` (L313), `Qwen2_5_VisionAttention` (L320). |
| [`vllm/model_executor/models/qwen2_audio.py#L72`](../../../../OSS/vllm/vllm/model_executor/models/qwen2_audio.py#L72) | Inference-only Qwen2-Audio model compatible with HuggingFace weights. **Symbols:** `Qwen2AudioFeatureInputs` (L72), `Qwen2AudioEmbeddingInputs` (L90), `Qwen2AudioMultiModalProjector` (L111), `__init__` (L112), `forward` (L116), `_get_feat_extract_output_lengths` (L122), `_qwen2audio_field_config` (L128), `Qwen2AudioMultiModalDataParser` (L137). |
| [`vllm/model_executor/models/qwen2_rm.py#L27`](../../../../OSS/vllm/vllm/model_executor/models/qwen2_rm.py#L27) | Inference-only Qwen2-RM model compatible with HuggingFace weights. **Symbols:** `Qwen2RewardBaseModel` (L27), `__init__` (L37), `embed_input_ids` (L72), `forward` (L75), `load_weights` (L89), `Qwen2ForRewardModel` (L95), `__init__` (L96), `Qwen2ForProcessRewardModel` (L107). |
| [`vllm/model_executor/models/qwen2_vl.py#L125`](../../../../OSS/vllm/vllm/model_executor/models/qwen2_vl.py#L125) | Inference-only Qwen2-VL model compatible with HuggingFace weights. **Symbols:** `Qwen2VLImagePixelInputs` (L125), `Qwen2VLImageEmbeddingInputs` (L152), `Qwen2VLVideoPixelInputs` (L183), `Qwen2VLVideoEmbeddingInputs` (L211), `Qwen2VisionMLP` (L244), `__init__` (L245), `forward` (L271), `Qwen2VisionAttention` (L278). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
