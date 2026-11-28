# Vllm / Model Executor / Layers / Rotary Embedding

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 19

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/rotary_embedding` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/rotary_embedding/__init__.py#L30`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/__init__.py#L30) | Rotary Positional Embeddings. **Symbols:** `get_rope` (L30). |
| [`vllm/model_executor/layers/rotary_embedding/bailing_mrope.py#L13`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/bailing_mrope.py#L13) | Apply GPT-J-style H/W-interleaved, T-tail M-RoPE in place. **Symbols:** `_validate_bailing_mrope_config` (L13), `_validate_bailing_positions` (L49), `_triton_bailing_mrope_forward` (L79), `triton_bailing_mrope` (L188), `BailingMRotaryEmbedding` (L240), `__init__` (L243), `select_cos_sin` (L271), `forward_native` (L304). |
| [`vllm/model_executor/layers/rotary_embedding/base.py#L17`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/base.py#L17) | Rotary Positional Embeddings Base Class. **Symbols:** `RotaryEmbeddingBase` (L17), `__init__` (L26), `_compute_inv_freq` (L81), `_compute_cos_sin_cache` (L95), `_match_cos_sin_cache_dtype` (L106), `get_cos_sin` (L134), `RotaryEmbedding` (L140), `__init__` (L144). |
| [`vllm/model_executor/layers/rotary_embedding/common.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/common.py#L19) | Custom op wrapper for flashinfer's rotary embedding. **Symbols:** `rotate_neox` (L19), `rotate_gptj` (L25), `yarn_find_correction_dim` (L34), `yarn_find_correction_range` (L46), `yarn_linear_ramp_mask` (L62), `yarn_get_mscale` (L73), `_flashinfer_rotary_embedding` (L79), `ApplyRotaryEmb` (L113). |
| [`vllm/model_executor/layers/rotary_embedding/deepseek_scaling_rope.py#L20`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/deepseek_scaling_rope.py#L20) | RotaryEmbedding extended with YaRN method. **Symbols:** `yarn_get_mscale` (L20), `DeepseekScalingRotaryEmbedding` (L26), `__init__` (L32), `_compute_inv_freq` (L73), `_compute_cos_sin_cache` (L103), `forward_native` (L115), `forward_static` (L136), `forward_xpu` (L177). |
| [`vllm/model_executor/layers/rotary_embedding/dynamic_ntk_alpha_rope.py#L9`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/dynamic_ntk_alpha_rope.py#L9) | RotaryEmbedding extended with Dynamic NTK alpha. **Symbols:** `DynamicNTKAlphaRotaryEmbedding` (L9), `__init__` (L15), `_compute_cos_sin_cache` (L30). |
| [`vllm/model_executor/layers/rotary_embedding/dynamic_ntk_scaling_rope.py#L30`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/dynamic_ntk_scaling_rope.py#L30) | RotaryEmbedding extended with Dynamic NTK scaling. **Symbols:** `DynamicNTKScalingRotaryEmbedding` (L30), `__init__` (L36), `_compute_cos_sin_cache` (L53). |
| [`vllm/model_executor/layers/rotary_embedding/ernie45_vl_rope.py#L10`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/ernie45_vl_rope.py#L10) | 3D rotary positional embedding. 3D is t:time h:height w:width. **Symbols:** `Ernie4_5_VLRotaryEmbedding` (L10), `forward_native` (L13), `forward_cuda` (L76), `forward_xpu` (L84). |
| [`vllm/model_executor/layers/rotary_embedding/fope.py#L16`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/fope.py#L16) | Python implementation module: FourierRotaryEmbedding, __init__, _compute_inv_freq, _compute_cos_sin_cache, forward_cuda, forward_native. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `FourierRotaryEmbedding` (L16), `__init__` (L17), `_compute_inv_freq` (L74), `_compute_cos_sin_cache` (L94), `forward_cuda` (L134), `forward_native` (L144), `weight_loader` (L197). |
| [`vllm/model_executor/layers/rotary_embedding/gemma4_rope.py#L16`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/gemma4_rope.py#L16) | Gemma4-specific Rotary Positional Embeddings (proportional scaling). **Symbols:** `Gemma4RotaryEmbedding` (L16), `__init__` (L30), `_compute_inv_freq` (L57), `extra_repr` (L79). |
| [`vllm/model_executor/layers/rotary_embedding/linear_scaling_rope.py#L31`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/linear_scaling_rope.py#L31) | RotaryEmbedding extended with linear scaling. **Symbols:** `LinearScalingRotaryEmbedding` (L31), `__init__` (L60), `_compute_cos_sin_cache` (L79), `scaling_factor_to_offset` (L114). |
| [`vllm/model_executor/layers/rotary_embedding/llama3_rope.py#L11`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/llama3_rope.py#L11) | Python implementation module: Llama3RotaryEmbedding, __init__, _compute_inv_freq. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `Llama3RotaryEmbedding` (L11), `__init__` (L12), `_compute_inv_freq` (L33). |
| [`vllm/model_executor/layers/rotary_embedding/llama4_vision_rope.py#L11`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/llama4_vision_rope.py#L11) | Python implementation module: Llama4VisionRotaryEmbedding, __init__, _compute_inv_freq, _compute_cos_sin_cache, forward_native, forward_cuda. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `Llama4VisionRotaryEmbedding` (L11), `__init__` (L12), `_compute_inv_freq` (L25), `_compute_cos_sin_cache` (L30), `forward_native` (L55), `forward_cuda` (L78). |
| [`vllm/model_executor/layers/rotary_embedding/mrope.py#L16`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/mrope.py#L16) | Qwen2VL mrope kernel. **Symbols:** `_triton_mrope_forward` (L16), `triton_mrope` (L162), `apply_interleaved_rope` (L235), `_mrope_apply` (L248), `_mrope_apply_fake` (L280), `MRotaryEmbedding` (L304), `__init__` (L307), `_compute_inv_freq` (L365). |
| [`vllm/model_executor/layers/rotary_embedding/mrope_vit_setup.py#L18`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/mrope_vit_setup.py#L18) | Build triton_mrope's (3, N, half_rot) cos/sin t/h/w planes in one **Symbols:** `_vit_mrope_setup_kernel` (L18), `VitMropeSetup` (L96), `forward` (L109), `vit_mrope_setup` (L170). |
| [`vllm/model_executor/layers/rotary_embedding/ntk_scaling_rope.py#L10`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/ntk_scaling_rope.py#L10) | RotaryEmbedding extended with fixed and mixed NTK scaling. **Symbols:** `NTKScalingRotaryEmbedding` (L10), `__init__` (L14), `_compute_inv_freq` (L31). |
| [`vllm/model_executor/layers/rotary_embedding/packed_qk_rope.py#L12`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/packed_qk_rope.py#L12) | In-place interleaved RoPE on the Q/K slices of a packed QKV buffer. **Symbols:** `_packed_qk_rope_kernel` (L12), `packed_qk_rope_` (L40). |
| [`vllm/model_executor/layers/rotary_embedding/phi3_long_rope_scaled_rope.py#L16`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/phi3_long_rope_scaled_rope.py#L16) | Phi3 family of models scaled rotary embedding. **Symbols:** `Phi3LongRoPEScaledRotaryEmbedding` (L16), `__init__` (L22), `_compute_inv_freq` (L97), `_compute_cos_sin_cache` (L111), `forward` (L125). |
| [`vllm/model_executor/layers/rotary_embedding/yarn_scaling_rope.py#L10`](../../../../OSS/vllm/vllm/model_executor/layers/rotary_embedding/yarn_scaling_rope.py#L10) | RotaryEmbedding extended with YaRN method. **Symbols:** `YaRNScalingRotaryEmbedding` (L10), `__init__` (L16), `_compute_inv_freq` (L51), `_compute_cos_sin_cache` (L76). |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 19 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 11 — Positional Encoding, RoPE, and Scaling](../../../originals/inference-engineering-curriculum/modules/11-positional-encoding-rope-and-scaling.md)

### Combined weekly plans
- [Week 08: Positions, GQA and cached decoding](../../../weeks/week-08.md)
