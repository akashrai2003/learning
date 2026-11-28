# vLLM model family: DeepSeek

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 7

## Component boundary

This page groups the `DeepSeek` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/deepseek_eagle.py#L33`](../../../../OSS/vllm/vllm/model_executor/models/deepseek_eagle.py#L33) | Model architecture implementation; follow its model class, forward path, weight mapping, and supported input/task declarations. **Symbols:** `DeepseekV2Model` (L33), `__init__` (L34), `embed_input_ids` (L75), `forward` (L78), `load_weights` (L100), `EagleDeepseekV3ForCausalLM` (L194), `__init__` (L195), `embed_input_ids` (L223). |
| [`vllm/model_executor/models/deepseek_eagle3.py#L38`](../../../../OSS/vllm/vllm/model_executor/models/deepseek_eagle3.py#L38) | Eagle3 speculative decoding model for DeepseekV2/V3 with MLP (no MoE). **Symbols:** `DeepseekV2Eagle3DecoderLayer` (L38), `__init__` (L44), `_norm_before_residual` (L106), `_norm_after_residual` (L113), `forward` (L120), `DeepseekV2Eagle3Model` (L152), `__init__` (L153), `embed_input_ids` (L228). |
| [`vllm/model_executor/models/deepseek_mtp.py#L46`](../../../../OSS/vllm/vllm/model_executor/models/deepseek_mtp.py#L46) | Model architecture implementation; follow its model class, forward path, weight mapping, and supported input/task declarations. **Symbols:** `SharedHead` (L46), `__init__` (L47), `forward` (L67), `DeepSeekMultiTokenPredictorLayer` (L71), `__init__` (L72), `forward` (L108), `DeepSeekMultiTokenPredictor` (L142), `__init__` (L143). |
| [`vllm/model_executor/models/deepseek_ocr.py#L76`](../../../../OSS/vllm/vllm/model_executor/models/deepseek_ocr.py#L76) | Inference-only Deepseek-OCR model compatible with HuggingFace weights. **Symbols:** `DeepseekOCRImagePixelInputs` (L76), `DeepseekOCRProcessingInfo` (L97), `get_hf_config` (L98), `get_hf_processor` (L101), `get_supported_mm_limits` (L114), `get_num_image_tokens` (L117), `get_image_size_with_most_features` (L152), `DeepseekOCRDummyInputsBuilder` (L160). |
| [`vllm/model_executor/models/deepseek_ocr2.py#L78`](../../../../OSS/vllm/vllm/model_executor/models/deepseek_ocr2.py#L78) | Inference-only Deepseek-OCR model compatible with HuggingFace weights. **Symbols:** `DeepseekOCR2ProcessingInfo` (L78), `get_hf_config` (L79), `get_hf_processor` (L82), `get_supported_mm_limits` (L95), `get_num_image_tokens` (L98), `get_image_size_with_most_features` (L131), `DeepseekOCR2DummyInputsBuilder` (L139), `get_dummy_text` (L142). |
| [`vllm/model_executor/models/deepseek_v2.py#L138`](../../../../OSS/vllm/vllm/model_executor/models/deepseek_v2.py#L138) | Inference-only DeepseekV2/DeepseekV3 model. **Symbols:** `_get_moe_router_dtype` (L138), `DeepseekAttention` (L151), `__init__` (L154), `forward` (L234), `DeepseekV2MLP` (L247), `__init__` (L248), `forward` (L287), `DeepseekV2MoE` (L294). |
| [`vllm/model_executor/models/deepseek_vl2.py#L74`](../../../../OSS/vllm/vllm/model_executor/models/deepseek_vl2.py#L74) | Inference-only Deepseek-VL2 model compatible with HuggingFace weights. **Symbols:** `DeepseekVL2ImagePixelInputs` (L74), `DeepseekVL2VImageEmbeddingInputs` (L88), `MlpProjector` (L104), `__init__` (L105), `forward` (L138), `DeepseekVL2ProcessingInfo` (L163), `get_hf_config` (L164), `get_hf_processor` (L167). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
