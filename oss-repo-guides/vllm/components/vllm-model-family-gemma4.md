# vLLM model family: Gemma4

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 5

## Component boundary

This page groups the `Gemma4` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/gemma4.py#L91`](../../../../OSS/vllm/vllm/model_executor/models/gemma4.py#L91) | Gemma 4 model implementation for vLLM. **Symbols:** `_gemma4_layer_weights_mapper` (L91), `_gemma4_routing_kernel` (L136), `gemma4_fused_routing_kernel_triton` (L210), `gemma4_routing_function_topk_softmax` (L239), `gemma4_routing_function_torch` (L270), `_get_text_config` (L293), `Gemma4MLP` (L305), `__init__` (L306). |
| [`vllm/model_executor/models/gemma4_dspark.py#L39`](../../../../OSS/vllm/vllm/model_executor/models/gemma4_dspark.py#L39) | Gemma4 DSpark draft model for speculative decoding. **Symbols:** `Gemma4DSparkAttention` (L39), `__init__` (L42), `_kv_proj` (L95), `forward` (L108), `Gemma4DSparkDecoderLayer` (L122), `__init__` (L125), `Gemma4DSparkModel` (L144), `__init__` (L147). |
| [`vllm/model_executor/models/gemma4_mm.py#L122`](../../../../OSS/vllm/vllm/model_executor/models/gemma4_mm.py#L122) | Gemma 4 multimodal model (image + audio + video support). **Symbols:** `_get_tower_quant_config` (L122), `_video_patch_bytes` (L149), `_get_max_soft_tokens` (L179), `_get_do_resize` (L194), `Gemma4ImagePixelInputs` (L207), `Gemma4AudioInputs` (L233), `Gemma4VideoInputs` (L252), `Gemma4ProcessingInfo` (L276). |
| [`vllm/model_executor/models/gemma4_mtp.py#L63`](../../../../OSS/vllm/vllm/model_executor/models/gemma4_mtp.py#L63) | Inference-only Gemma4 MTP (Multi-Token Prediction) model. **Symbols:** `Gemma4MTPMaskedEmbedder` (L63), `__init__` (L74), `_select_and_score` (L95), `forward` (L126), `get_top_tokens` (L141), `Gemma4MTPAttention` (L151), `__init__` (L159), `forward` (L237). |
| [`vllm/model_executor/models/gemma4_unified.py#L78`](../../../../OSS/vllm/vllm/model_executor/models/gemma4_unified.py#L78) | Gemma 4 Unified multimodal model (encoder-free image + audio + video). **Symbols:** `Gemma4UnifiedVisionEmbedder` (L78), `__init__` (L88), `_factorized_posemb` (L112), `forward` (L128), `Gemma4UnifiedProcessingInfo` (L150), `get_hf_config` (L161), `get_hf_processor` (L164), `get_mm_max_tokens_per_item` (L170). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
