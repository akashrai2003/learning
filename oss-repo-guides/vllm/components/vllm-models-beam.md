# Vllm / Models / Beam

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 24

## Component responsibility

This guide groups the tracked files owned by `vllm/models/beam` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/models/beam/__init__.py#L1`](../../../../OSS/vllm/vllm/models/beam/__init__.py#L1) | Beam model entry point. |
| [`vllm/models/beam/amd/__init__.py#L1`](../../../../OSS/vllm/vllm/models/beam/amd/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/beam/amd/activation.py#L11`](../../../../OSS/vllm/vllm/models/beam/amd/activation.py#L11) | Compute SiLU and multiplication in FP32, rounding only the product. **Symbols:** `_silu_mul_kernel` (L11), `beam_silu_mul` (L20), `_softcap_logits_kernel` (L32), `beam_softcap_logits` (L46). |
| [`vllm/models/beam/amd/attention.py#L29`](../../../../OSS/vllm/vllm/models/beam/amd/attention.py#L29) | Beam GQA using standard vLLM projections and attention dispatch. **Symbols:** `use_merged_qkv_gate` (L29), `BeamAttention` (L33), `__init__` (L36), `forward` (L146). |
| [`vllm/models/beam/amd/attention_ops.py#L12`](../../../../OSS/vllm/vllm/models/beam/amd/attention_ops.py#L12) | Fused Q/K normalization, position transforms, and attention output gating. **Symbols:** `_output_gate_kernel` (L12), `beam_output_gate` (L41), `_qk_norm_rope_kernel` (L75), `beam_qk_norm_rope` (L186). |
| [`vllm/models/beam/amd/dflash2.py#L53`](../../../../OSS/vllm/vllm/models/beam/amd/dflash2.py#L53) | DFlash2 draft model for Beam targets. **Symbols:** `DFlash2BeamAttention` (L53), `__init__` (L56), `forward` (L125), `DFlash2BeamMLP` (L167), `__init__` (L168), `forward` (L184), `DFlash2BeamDecoderLayer` (L190), `__init__` (L194). |
| [`vllm/models/beam/amd/dflash2_context_ops.py#L10`](../../../../OSS/vllm/vllm/models/beam/amd/dflash2_context_ops.py#L10) | Apply Beam K normalization/RoPE and V scaling without touching caches. **Symbols:** `_transform_context_kv_kernel` (L10), `transform_context_kv` (L73). |
| [`vllm/models/beam/amd/dflash2_conv_ops.py#L10`](../../../../OSS/vllm/vllm/models/beam/amd/dflash2_conv_ops.py#L10) | Finish grouped convolution and update the residual before RMSNorm. **Symbols:** `_conv_residual_norm_kernel` (L10), `conv_residual_norm` (L61). |
| [`vllm/models/beam/amd/layernorm.py#L11`](../../../../OSS/vllm/vllm/models/beam/amd/layernorm.py#L11) | Beam kernels preserving FP32 normalization and affine arithmetic. **Symbols:** `RMSNorm` (L11), `__init__` (L14), `forward` (L18), `_rms_norm_kernel` (L23), `beam_rms_norm` (L50), `_boundary_math` (L78), `_norm_residual_norm_kernel` (L118), `beam_norm_residual_norm` (L167). |
| [`vllm/models/beam/amd/model.py#L45`](../../../../OSS/vllm/vllm/models/beam/amd/model.py#L45) | Inference-only Beam model for AMD GPUs. **Symbols:** `_depth_scaled_coeffs` (L45), `BeamDecoderLayer` (L52), `__init__` (L55), `forward` (L88), `BeamModel` (L123), `get_weights_mapper` (L138), `__init__` (L155), `embed_input_ids` (L195). |
| [`vllm/models/beam/amd/moe.py#L24`](../../../../OSS/vllm/vllm/models/beam/amd/moe.py#L24) | Dense SwiGLU MLP for the `dense` entries of `mlp_layer_types`. **Symbols:** `BeamMLP` (L24), `__init__` (L27), `forward` (L57), `BeamSparseMoeBlock` (L64), `__init__` (L67), `forward` (L118). |
| [`vllm/models/beam/nvidia/__init__.py#L1`](../../../../OSS/vllm/vllm/models/beam/nvidia/__init__.py#L1) | NVIDIA-specific Beam model implementation. |
| [`vllm/models/beam/nvidia/activation.py#L11`](../../../../OSS/vllm/vllm/models/beam/nvidia/activation.py#L11) | Compute SiLU and multiplication in FP32, rounding only the product. **Symbols:** `_silu_mul_kernel` (L11), `beam_silu_mul` (L20), `_softcap_logits_kernel` (L32), `beam_softcap_logits` (L46). |
| [`vllm/models/beam/nvidia/allreduce.py#L17`](../../../../OSS/vllm/vllm/models/beam/nvidia/allreduce.py#L17) | MNNVL all-reduce with Beam's FP32 sandwich-norm epilogue. **Symbols:** `BeamAllReduceWorkspace` (L17), `create` (L21), `__init__` (L51), `beam_allreduce_norm_residual_norm` (L110), `_cuda_allreduce_norm_residual_norm` (L157), `beam_finalize_allreduce_norm_residual_norm` (L208). |
| [`vllm/models/beam/nvidia/attention.py#L35`](../../../../OSS/vllm/vllm/models/beam/nvidia/attention.py#L35) | GQA with per-head Q/K RMSNorm, then RoPE (sliding-window layers) or **Symbols:** `use_merged_qkv_gate` (L35), `BeamAttention` (L39), `__init__` (L45), `warmup_projection` (L152), `forward` (L162). |
| [`vllm/models/beam/nvidia/attention_ops.py#L13`](../../../../OSS/vllm/vllm/models/beam/nvidia/attention_ops.py#L13) | Fused Q/K normalization, position transforms, and attention output gating. **Symbols:** `_output_gate_kernel` (L13), `beam_output_gate` (L35), `_qk_norm_rope_kernel` (L73), `beam_qk_norm_rope` (L185). |
| [`vllm/models/beam/nvidia/attention_ops_cutedsl.py#L20`](../../../../OSS/vllm/vllm/models/beam/nvidia/attention_ops_cutedsl.py#L20) | Bit-exact BF16 output gate in CuTe DSL. **Symbols:** `_asm` (L20), `ld_v4` (L35), `make_policy` (L50), `st_v4_hint` (L64), `ld_v2` (L81), `ld_b32` (L96), `ld_b16` (L112), `ld_b16_l2_128` (L126). |
| [`vllm/models/beam/nvidia/dflash2.py#L53`](../../../../OSS/vllm/vllm/models/beam/nvidia/dflash2.py#L53) | DFlash2 draft model for Beam targets. **Symbols:** `DFlash2BeamAttention` (L53), `__init__` (L56), `forward` (L115), `DFlash2BeamMLP` (L154), `__init__` (L155), `forward` (L171), `DFlash2BeamDecoderLayer` (L177), `__init__` (L181). |
| [`vllm/models/beam/nvidia/dflash2_context_ops.py#L10`](../../../../OSS/vllm/vllm/models/beam/nvidia/dflash2_context_ops.py#L10) | Normalize, apply NeoX RoPE, and scatter all draft layers' context K/V. **Symbols:** `_context_kv_kernel` (L10), `store_context_kv` (L86). |
| [`vllm/models/beam/nvidia/dflash2_conv_ops.py#L10`](../../../../OSS/vllm/vllm/models/beam/nvidia/dflash2_conv_ops.py#L10) | Finish grouped convolution and update the residual before RMSNorm. **Symbols:** `_conv_residual_norm_kernel` (L10), `conv_residual_norm` (L56). |
| [`vllm/models/beam/nvidia/layernorm.py#L11`](../../../../OSS/vllm/vllm/models/beam/nvidia/layernorm.py#L11) | Beam kernels preserving FP32 normalization and affine arithmetic. **Symbols:** `RMSNorm` (L11), `__init__` (L14), `forward` (L18), `_rms_norm_kernel` (L23), `beam_rms_norm` (L48), `_boundary_math` (L73), `_norm_residual_norm_kernel` (L104), `beam_norm_residual_norm` (L148). |
| [`vllm/models/beam/nvidia/model.py#L63`](../../../../OSS/vllm/vllm/models/beam/nvidia/model.py#L63) | Inference-only Beam model compatible with HuggingFace weights. **Symbols:** `_depth_scaled_coeffs` (L63), `BeamDecoderLayer` (L76), `__init__` (L79), `forward` (L149), `BeamModel` (L188), `get_weights_mapper` (L209), `__init__` (L226), `embed_input_ids` (L283). |
| [`vllm/models/beam/nvidia/moe.py#L23`](../../../../OSS/vllm/vllm/models/beam/nvidia/moe.py#L23) | SwiGLU MLP for the `dense` entries of `mlp_layer_types`. **Symbols:** `BeamMLP` (L23), `__init__` (L26), `forward` (L56), `BeamSparseMoeBlock` (L64), `__init__` (L67), `defer_finalize` (L112), `forward` (L124). |
| [`vllm/models/beam/nvidia/projection.py#L14`](../../../../OSS/vllm/vllm/models/beam/nvidia/projection.py#L14) | Packed attention projections using shared low-latency GEMMs. **Symbols:** `_tinygemm` (L14), `use_low_latency_gemm` (L20), `warmup_packed_projection` (L32), `packed_projection` (L48). |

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

**Coverage ledger:** 24 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
