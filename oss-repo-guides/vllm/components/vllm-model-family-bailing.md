# vLLM model family: Bailing

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 6

## Component boundary

This page groups the `Bailing` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/bailing_moe.py#L74`](../../../../OSS/vllm/vllm/model_executor/models/bailing_moe.py#L74) | Inference-only BailingMoE model compatible with HuggingFace weights. **Symbols:** `BailingAttention` (L74), `__init__` (L75), `forward` (L156), `BailingMLP` (L182), `__init__` (L183), `forward` (L209), `BailingMoE` (L216), `__init__` (L217). |
| [`vllm/model_executor/models/bailing_moe_linear.py#L68`](../../../../OSS/vllm/vllm/model_executor/models/bailing_moe_linear.py#L68) | MLA Attention for BailingMoeV2.5 full attention layers. **Symbols:** `is_linear_layer` (L68), `BailingMoeV25MLAAttention` (L77), `__init__` (L80), `forward` (L224), `BailingMoeV25` (L233), `__init__` (L236), `forward` (L332), `BailingMoeV25DecoderLayer` (L348). |
| [`vllm/model_executor/models/bailing_moe_mtp.py#L35`](../../../../OSS/vllm/vllm/model_executor/models/bailing_moe_mtp.py#L35) | Inference-only Bailing MoE v2.5 MTP model. **Symbols:** `_get_draft_hf_config` (L35), `BailingMTPSharedHead` (L44), `__init__` (L45), `forward` (L59), `BailingMoeV25MultiTokenPredictorLayer` (L63), `__init__` (L64), `forward` (L101), `BailingMoeV25MultiTokenPredictor` (L130). |
| [`vllm/model_executor/models/bailing_moe_v3.py#L110`](../../../../OSS/vllm/vllm/model_executor/models/bailing_moe_v3.py#L110) | vLLM implementation for BailingMoeV3ForCausalLM. **Symbols:** `bailing_v3_kda_attention` (L110), `_is_kda_layer` (L139), `_get_kda_state_shape_for_config` (L148), `_build_rope_parameters` (L168), `_get_mla_attention_scale` (L178), `_build_mla_rotary_embedding` (L189), `_get_layer_swiglu_limit` (L213), `_load_a_log` (L222). |
| [`vllm/model_executor/models/bailing_moe_v3_mtp.py#L49`](../../../../OSS/vllm/vllm/model_executor/models/bailing_moe_v3_mtp.py#L49) | Inference-only Bailing MoE v3 MTP model. **Symbols:** `BailingMoeV3MTPSharedHead` (L49), `__init__` (L50), `forward` (L64), `BailingMoeV3MultiTokenPredictorLayer` (L68), `__init__` (L69), `forward` (L114), `BailingMoeV3MultiTokenPredictor` (L143), `__init__` (L144). |
| [`vllm/model_executor/models/bailing_moe_v3_vl.py#L85`](../../../../OSS/vllm/vllm/model_executor/models/bailing_moe_v3_vl.py#L85) | Inference-only Bailing MoE V3 vision-language model. **Symbols:** `_get_bailing_mrope_positions` (L85), `BailingMoeV3VLProcessingInfo` (L148), `get_hf_config` (L151), `get_hf_processor` (L154), `get_data_parser` (L158), `get_supported_mm_limits` (L166), `get_supported_mm_processor_kwargs` (L169), `get_mm_max_tokens_per_item` (L179). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
