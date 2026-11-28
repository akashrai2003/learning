# vLLM model family: Llama

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 3

## Component boundary

This page groups the `Llama` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/llama.py#L82`](../../../../OSS/vllm/vllm/model_executor/models/llama.py#L82) | Inference-only LLaMA model compatible with HuggingFace weights. **Symbols:** `LlamaMLP` (L82), `__init__` (L83), `forward` (L118), `LlamaAttention` (L125), `__init__` (L126), `forward` (L224), `_init_rotary_emb` (L236), `LlamaDecoderLayer` (L251). |
| [`vllm/model_executor/models/llama_eagle.py#L36`](../../../../OSS/vllm/vllm/model_executor/models/llama_eagle.py#L36) | Model architecture implementation; follow its model class, forward path, weight mapping, and supported input/task declarations. **Symbols:** `_EagleLlamaForCausalLMBase` (L36), `LlamaDecoderLayer` (L43), `__init__` (L44), `get_quant_config` (L59), `LlamaModel` (L65), `__init__` (L77), `embed_input_ids` (L120), `forward` (L123). |
| [`vllm/model_executor/models/llama_eagle3.py#L45`](../../../../OSS/vllm/vllm/model_executor/models/llama_eagle3.py#L45) | Model architecture implementation; follow its model class, forward path, weight mapping, and supported input/task declarations. **Symbols:** `_Eagle3LlamaDecoderLayerBase` (L45), `__init__` (L52), `_Eagle3LlamaForCausalLMBase` (L59), `LlamaDecoderLayer` (L67), `__init__` (L68), `get_quant_config` (L106), `_norm_before_residual` (L110), `_norm_after_residual` (L117). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 06 — The Transformer Forward Pass](../../../originals/inference-engineering-curriculum/modules/06-transformer-forward-pass.md)
- [Capstone 05 — Modern-Model Architecture and Runtime Port](../../../originals/inference-engineering-curriculum/projects/05-modern-model-port.md)

### Combined weekly plans
- [Week 07: One reference Transformer](../../../weeks/week-07.md)
