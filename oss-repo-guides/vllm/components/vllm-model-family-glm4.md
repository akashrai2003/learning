# vLLM model family: GLM 4

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 6

## Component boundary

This page groups the `GLM 4` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/glm4.py#L51`](../../../../OSS/vllm/vllm/model_executor/models/glm4.py#L51) | Inference-only GLM-4-0414 model compatible with HuggingFace weights. **Symbols:** `Glm4Attention` (L51), `__init__` (L52), `forward` (L128), `Glm4DecoderLayer` (L141), `__init__` (L142), `forward` (L185), `Glm4Model` (L225), `__init__` (L226). |
| [`vllm/model_executor/models/glm4_1v.py#L142`](../../../../OSS/vllm/vllm/model_executor/models/glm4_1v.py#L142) | Inference-only GLM-4.1V & GLM-4.6V-Flash, AutoGLM-Phone-9B model **Symbols:** `_to_video_metadata` (L142), `Glm4vImagePixelInputs` (L151), `Glm4vImageEmbeddingInputs` (L165), `Glm4vVideoPixelInputs` (L182), `Glm4vVideoEmbeddingInputs` (L198), `Glm4vVisionMLP` (L218), `__init__` (L219), `forward` (L247). |
| [`vllm/model_executor/models/glm4_moe.py#L81`](../../../../OSS/vllm/vllm/model_executor/models/glm4_moe.py#L81) | Inference-only GLM-4.5, GLM-4.6, GLM-4.7 model **Symbols:** `Glm4MoeMLP` (L81), `__init__` (L82), `forward` (L113), `Glm4MoE` (L120), `__init__` (L121), `forward` (L213), `Glm4MoeAttention` (L226), `__init__` (L227). |
| [`vllm/model_executor/models/glm4_moe_lite.py#L88`](../../../../OSS/vllm/vllm/model_executor/models/glm4_moe_lite.py#L88) | Inference-only GLM-4.7-Flash model compatible with HuggingFace weights. **Symbols:** `Glm4MoeLiteMLP` (L88), `Glm4MoeLite` (L92), `Glm4LiteMixtureOfExperts` (L96), `Glm4MoeLiteAttention` (L100), `Glm4MoeLiteMLAAttention` (L104), `Glm4MoeLiteDecoderLayer` (L108), `__init__` (L109), `forward` (L192). |
| [`vllm/model_executor/models/glm4_moe_lite_mtp.py#L71`](../../../../OSS/vllm/vllm/model_executor/models/glm4_moe_lite_mtp.py#L71) | Inference-only GLM-4.7-Flash MTP model compatible with HuggingFace weights. **Symbols:** `SharedHead` (L71), `__init__` (L72), `forward` (L87), `Glm4MoeLiteMultiTokenPredictorLayer` (L91), `__init__` (L92), `forward` (L138), `Glm4MoeLiteMultiTokenPredictor` (L167), `__init__` (L168). |
| [`vllm/model_executor/models/glm4_moe_mtp.py#L63`](../../../../OSS/vllm/vllm/model_executor/models/glm4_moe_mtp.py#L63) | Inference-only GLM-4.5, GLM-4.6, GLM-4.7 MTP **Symbols:** `SharedHead` (L63), `__init__` (L64), `forward` (L79), `Glm4MoeMultiTokenPredictorLayer` (L83), `__init__` (L84), `forward` (L109), `Glm4MoeMultiTokenPredictor` (L138), `__init__` (L139). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
