# vLLM model family: Interns1

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 3

## Component boundary

This page groups the `Interns1` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/interns1.py#L68`](../../../../OSS/vllm/vllm/model_executor/models/interns1.py#L68) | Dimensions: **Symbols:** `InternS1MultiModalProjector` (L68), `__init__` (L69), `forward` (L83), `InternS1ImagePixelInputs` (L91), `InternS1ImageEmbeddingInputs` (L105), `InternS1VideoPixelInputs` (L119), `InternS1VideoEmbeddingInputs` (L133), `InternS1MultiModalInputs` (L147). |
| [`vllm/model_executor/models/interns1_pro.py#L88`](../../../../OSS/vllm/vllm/model_executor/models/interns1_pro.py#L88) | Inference-only InternS1Pro model compatible with HuggingFace weights. **Symbols:** `InternS1ProProcessingInfo` (L88), `get_hf_config` (L89), `get_hf_processor` (L92), `InternS1ProMoeMLP` (L96), `__init__` (L97), `forward` (L128), `InternS1ProMoeSparseMoeBlock` (L135), `__init__` (L136). |
| [`vllm/model_executor/models/interns1_vit.py#L32`](../../../../OSS/vllm/vllm/model_executor/models/interns1_vit.py#L32) | Multi-headed attention from 'Attention Is All You Need' paper. **Symbols:** `InternS1VisionPatchEmbeddings` (L32), `__init__` (L33), `forward` (L52), `InternS1VisionEmbeddings` (L67), `__init__` (L68), `interpolate_pos_encoding` (L91), `forward` (L138), `InternSdpaAttention` (L164). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
