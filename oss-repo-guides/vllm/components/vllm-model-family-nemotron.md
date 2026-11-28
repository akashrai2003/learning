# vLLM model family: Nemotron

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked model files:** 9

## Component boundary

This page groups the `Nemotron` model adapter file family from `vllm/model_executor/models/`. These implementations translate a checkpoint architecture into vLLM layer modules, weight mappings and the runner’s forward contract. They rely on the model registry, model configuration, shared layers, weight loaders and backend/kernel dispatch; they do not own API protocol handling or request scheduling. The repository-wide inference path is in the [vLLM traversal README](../README.md).

## How this model family enters inference

1. The checkpoint config advertises one or more architecture names. [`ModelRegistry.resolve_model_cls`](../../../../OSS/vllm/vllm/model_executor/models/registry.py#L1551-L1594) normalizes names, resolves native registrations, and may fall back to Transformers according to `model_impl`. Read neighboring registration and inspection code too: registry behavior determines which class reaches this family.
2. The model loader constructs the class and streams checkpoint tensors. Compare the family’s `load_weights`/weight mapping with the [model-loader guide](vllm-model-executor-model-loader.md); weight name, fused projection and shard assumptions must agree.
3. The model `forward` consumes runner-provided token IDs or embeddings, positions, intermediate tensors and attention metadata. It composes shared attention/MLP/norm/parallel layers; trace those helpers rather than assuming each architecture owns its kernels.
4. The runner interprets logits/hidden states and sampling output, while the scheduler owns request/KV state. See the [worker](vllm-v1-worker.md), [attention selection](vllm-v1-attention.md), and [scheduler/KV](vllm-v1-core.md) guides.

## File-by-file explanation

| File | What to inspect first |
|---|---|
| [`vllm/model_executor/models/nemotron.py#L71`](../../../../OSS/vllm/vllm/model_executor/models/nemotron.py#L71) | Inference-only Nemotron model compatible with HuggingFace weights. **Symbols:** `_cast_if_autocast_enabled` (L71), `NemotronLayerNorm1P` (L82), `__init__` (L85), `forward_native` (L92), `forward_cuda` (L108), `forward_xpu` (L115), `NemotronMLP` (L138), `__init__` (L139). |
| [`vllm/model_executor/models/nemotron_dllm.py#L60`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_dllm.py#L60) | Nemotron Labs Diffusion: masked block denoising or causal AR generation. **Symbols:** `_hf_yarn_get_mscale` (L60), `NemotronLabsDiffusionAttention` (L67), `__init__` (L71), `_init_rotary_emb` (L82), `forward` (L113), `NemotronLabsDiffusionDecoderLayer` (L133), `__init__` (L134), `NemotronLabsDiffusionForBlockDiffusion` (L148). |
| [`vllm/model_executor/models/nemotron_h.py#L95`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_h.py#L95) | Inference-only NemotronH model. **Symbols:** `NemotronHMLP` (L95), `__init__` (L96), `forward` (L131), `NemotronHMoE` (L138), `__init__` (L139), `forward` (L258), `NemotronHMLPDecoderLayer` (L281), `__init__` (L282). |
| [`vllm/model_executor/models/nemotron_h_mtp.py#L52`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_h_mtp.py#L52) | NemotronH-MTP model with attention layers. **Symbols:** `NemotronHMTPAttentionDecoderLayer` (L52), `__init__` (L53), `forward` (L100), `NemotronHMTPMoEDecoderLayer` (L141), `__init__` (L142), `forward` (L189), `NemotronHMultiTokenPredictor` (L228), `__init__` (L231). |
| [`vllm/model_executor/models/nemotron_nas.py#L67`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_nas.py#L67) | Inference-only deci model compatible with HuggingFace weights. **Symbols:** `_ffn_mult_to_intermediate_size` (L67), `_find_multiple` (L73), `DeciLMMLP` (L80), `__init__` (L81), `forward` (L111), `DeciLMAttention` (L118), `__init__` (L119), `forward` (L203). |
| [`vllm/model_executor/models/nemotron_parse.py#L66`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_parse.py#L66) | This module overrides VocabParallelEmbedding's **Symbols:** `BartScaledWordEmbedding` (L66), `__init__` (L71), `forward` (L77), `BartDecoderLayer` (L81), `__init__` (L82), `forward` (L137), `MBartDecoderLayer` (L183), `forward` (L184). |
| [`vllm/model_executor/models/nemotron_parse3_5.py#L76`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_parse3_5.py#L76) | Apply Parse 3.5's content-normalized positional field to one page. **Symbols:** `_content_normalized_positions` (L76), `BartScaledWordEmbedding` (L131), `__init__` (L136), `forward` (L142), `NemotronParseSelfAttention` (L146), `__init__` (L147), `forward` (L189), `MBartDecoderLayer` (L197). |
| [`vllm/model_executor/models/nemotron_parse3_5_mtp.py#L16`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_parse3_5_mtp.py#L16) | One-step auxiliary MTP proposer for Nemotron Parse 3.5. **Symbols:** `_ParseAuxMTPInner` (L16), `__init__` (L17), `forward` (L23), `ParseAuxMTPModel` (L28), `__init__` (L42), `forward` (L55), `compute_logits` (L66), `embed_input_ids` (L69). |
| [`vllm/model_executor/models/nemotron_vl.py#L58`](../../../../OSS/vllm/vllm/model_executor/models/nemotron_vl.py#L58) | Processing info for Nemotron VL models. **Symbols:** `NemotronVLProcessingInfo` (L58), `get_image_processor` (L61), `get_hf_processor` (L75), `LlamaNemotronVLChatModel` (L97), `get_placeholder_str` (L105), `__init__` (L111), `_patch_quant_config` (L154), `_init_vision_model` (L167). |

## Study this family carefully

- Find the class registered for each checkpoint architecture. Compare aliases, multimodal wrappers and task declarations; two names can share a core but differ in input preparation or output type.
- Trace the constructor for parallel dimensions and submodule creation. Record which layer owns each Q/K/V, MLP, expert, vision/audio, or recurrent block.
- Follow `load_weights` and weight utilities from checkpoint name to parameter name. Check fused QKV/gate-up mapping, quantized parameter subclasses, expert sharding and missing/unexpected-weight checks.
- Trace `forward` tensor shapes from runner input through one block to logits/embeddings. Mark residual, normalization, rotary position, attention metadata and parallel collective boundaries.
- Pair this model family with its closest model tests in [`tests/models`](../../../../OSS/vllm/tests/models) and relevant model-executor/kernel suites. Model-specific test components are indexed in [`components/INDEX.md`](INDEX.md); tests often live under a family folder rather than beside the model source.
- Do not infer hardware support from a model implementation. Attention, quantization, parallelism, cache dtype and platform gates decide the actual runtime path.

**Coverage note:** this family page covers all model source files listed here. Test files remain assigned to test component pages to keep ownership disjoint; follow the linked test index when evaluating behavior. The file map is a study aid, not a claim that every line has already been reviewed.
