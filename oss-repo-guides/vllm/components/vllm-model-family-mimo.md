# vLLM model family: Mimo

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 6

## Component boundary

This page groups the `Mimo` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/mimo.py#L57`](../../../../OSS/vllm/vllm/model_executor/models/mimo.py#L57) | Inference-only MiMo model compatible with HuggingFace weights. **Symbols:** `MiMoModel` (L57), `forward` (L60), `MiMoForCausalLM` (L91), `__init__` (L95), `load_weights` (L127), `compute_logits` (L131), `compute_logits_local` (L139). |
| [`vllm/model_executor/models/mimo_audio.py#L37`](../../../../OSS/vllm/vllm/model_executor/models/mimo_audio.py#L37) | MiMo audio: tokenizer, encoding utilities, and audio encoder. **Symbols:** `_vq_default` (L37), `_ema_inplace` (L41), `_laplace_smoothing` (L47), `_uniform_init` (L51), `_sample_vectors` (L57), `_kmeans` (L73), `_rotate_half` (L107), `apply_rotary_pos_emb` (L113). |
| [`vllm/model_executor/models/mimo_mtp.py#L43`](../../../../OSS/vllm/vllm/model_executor/models/mimo_mtp.py#L43) | Inference-only MiMo-MTP model. **Symbols:** `MiMoMultiTokenPredictorLayer` (L43), `__init__` (L44), `forward` (L68), `MiMoMultiTokenPredictor` (L92), `__init__` (L93), `embed_input_ids` (L123), `forward` (L126), `compute_logits` (L143). |
| [`vllm/model_executor/models/mimo_v2.py#L78`](../../../../OSS/vllm/vllm/model_executor/models/mimo_v2.py#L78) | Block-quantize a rank's `[Q \| K \| V]` rows back to fp8. **Symbols:** `MiMoV2MLP` (L78), `__init__` (L79), `forward` (L110), `MiMoV2MoE` (L117), `__init__` (L118), `forward` (L192), `MiMoV2Attention` (L219), `__init__` (L220). |
| [`vllm/model_executor/models/mimo_v2_mtp.py#L57`](../../../../OSS/vllm/vllm/model_executor/models/mimo_v2_mtp.py#L57) | Inference-only MiMo-V2 MTP (Multi-Token Prediction) draft model. **Symbols:** `MiMoV2MTPLayer` (L57), `__init__` (L63), `forward` (L121), `_MiMoV2MTPLayers` (L145), `__init__` (L148), `MiMoV2MultiTokenPredictor` (L170), `__init__` (L171), `embed_input_ids` (L196). |
| [`vllm/model_executor/models/mimo_v2_omni.py#L83`](../../../../OSS/vllm/vllm/model_executor/models/mimo_v2_omni.py#L83) | Media time of each sampled frame, or 1 s apart without frame timing. **Symbols:** `MiMoV2OmniAudioInputs` (L83), `MiMoV2OmniMultiModalInputs` (L89), `MiMoVisionMLP` (L95), `MiMoVisionPatchEmbed` (L99), `MiMoVisionPatchMerger` (L103), `__init__` (L104), `forward` (L142), `MiMoVisionAttention` (L149). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
