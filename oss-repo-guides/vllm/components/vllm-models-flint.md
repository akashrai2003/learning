# Vllm / Models / Flint

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 15

## Component responsibility

This guide groups the tracked files owned by `vllm/models/flint` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/models/flint/__init__.py#L13`](../../../../OSS/vllm/vllm/models/flint/__init__.py#L13) | Flint model entry point. **Symbols:** `__getattr__` (L13). |
| [`vllm/models/flint/configs.py#L10`](../../../../OSS/vllm/vllm/models/flint/configs.py#L10) | Flint model config. **Symbols:** `FlintConfig` (L10), `__init__` (L21). |
| [`vllm/models/flint/gguf_nvfp4.py#L61`](../../../../OSS/vllm/vllm/models/flint/gguf_nvfp4.py#L61) | Load Flint's NVFP4 GGUF checkpoint as ModelOpt-layout NVFP4 tensors. **Symbols:** `find_gguf_file` (L61), `_repack_nvfp4` (L85), `dequantize_nvfp4` (L111), `_as_tensor` (L138), `_map_name` (L145), `gguf_nvfp4_weights_iterator` (L161). |
| [`vllm/models/flint/model.py#L73`](../../../../OSS/vllm/vllm/models/flint/model.py#L73) | Inference-only Flint model (BF16 safetensors or NVFP4 GGUF checkpoints). **Symbols:** `_flint_kernels` (L73), `_nvfp4_gguf_quant_config` (L95), `FlintMLP` (L105), `__init__` (L106), `forward` (L131), `FlintSparseMoeBlock` (L140), `__init__` (L141), `forward_ll` (L202). |
| [`vllm/models/flint/ops/__init__.py#L1`](../../../../OSS/vllm/vllm/models/flint/ops/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/models/flint/ops/cute_primitives.py#L18`](../../../../OSS/vllm/vllm/models/flint/ops/cute_primitives.py#L18) | CuTe DSL device primitives for Flint's small-M BF16 x NVFP4/BF16 GEMV. **Symbols:** `ptx` (L18), `smem_addr` (L47), `ld_w8` (L54), `ld_w8p` (L68), `ld_w16` (L84), `ld_u8` (L98), `ld_x16` (L110), `scale_pair` (L129). |
| [`vllm/models/flint/ops/decode_attention.py#L58`](../../../../OSS/vllm/vllm/models/flint/ops/decode_attention.py#L58) | Split-KV paged decode attention for Flint (GQA 8, head_dim 128, bf16 KV). **Symbols:** `_bulk_copy` (L58), `_lds128` (L71), `_ldg128` (L83), `_ldg_cg_f32x4` (L95), `_ldg_i32_pred` (L107), `_stg_f32x4` (L121), `_stg_f32` (L132), `_stg_u32x2` (L143). |
| [`vllm/models/flint/ops/linear.py#L29`](../../../../OSS/vllm/vllm/models/flint/ops/linear.py#L29) | Flint dense linears with a small-M CuTe GEMV fast path. **Symbols:** `_swizzled_scale_buffer` (L29), `FlintNvFp4LinearKernel` (L44), `process_weights_after_loading` (L47), `apply_weights` (L64), `FlintBf16LinearMethod` (L86), `__init__` (L89), `process_weights_after_loading` (L93), `apply` (L103). |
| [`vllm/models/flint/ops/moe.py#L56`](../../../../OSS/vllm/vllm/models/flint/ops/moe.py#L56) | Fused NVFP4 W4A16 routed-expert MoE for Flint (plus decode kernels for the **Symbols:** `_ptxas_has_bf16x2_e2m1` (L56), `_silu` (L96), `_dequant8` (L114), `_dequant_rows` (L132), `_scale_offsets` (L144), `_topk_row` (L158), `_add_rms_norm` (L197), `_router_kernel` (L210). |
| [`vllm/models/flint/ops/moe_cute.py#L19`](../../../../OSS/vllm/vllm/models/flint/ops/moe_cute.py#L19) | FlashInfer's SM100 NVFP4-weight / BF16-activation grouped MoE GEMMs. **Symbols:** `_tactic` (L19), `grouped_moe` (L29), `_cdiv` (L150), `_compile_key` (L154), `_variants` (L172), `warmup` (L183). |
| [`vllm/models/flint/ops/moe_gemv.py#L34`](../../../../OSS/vllm/vllm/models/flint/ops/moe_gemv.py#L34) | Expert-indexed small-M NVFP4 GEMV kernels (CuTe DSL) for the low-latency **Symbols:** `_build` (L34), `silu_mul_approx` (L56), `gemv_pass` (L73), `GateUp` (L101), `__init__` (L102), `__call__` (L110), `kernel` (L135), `DownCombine` (L263). |
| [`vllm/models/flint/ops/norm.py#L28`](../../../../OSS/vllm/vllm/models/flint/ops/norm.py#L28) | Flint's RMSNorm, fused residual-add RMSNorm and SiLU-and-mul (Triton). **Symbols:** `_rsqrt` (L28), `_rms_norm_kernel` (L35), `_launch_norm` (L57), `rms_norm` (L76), `fused_add_rms_norm` (L82), `_silu_and_mul_kernel` (L94), `silu_and_mul` (L103), `RMSNorm` (L116). |
| [`vllm/models/flint/ops/nvfp4_gemv.py#L34`](../../../../OSS/vllm/vllm/models/flint/ops/nvfp4_gemv.py#L34) | Small-M BF16 x NVFP4 (W4A16) and BF16 x BF16 GEMM for SM100 in CuTe DSL. **Symbols:** `GemvConfig` (L34), `_table` (L67), `_configs` (L73), `tuned` (L77), `pick_nt` (L82), `_build_kernel_class` (L91), `Nvfp4Gemv` (L111), `__init__` (L112). |
| [`vllm/models/flint/ops/qk_norm_rope.py#L22`](../../../../OSS/vllm/vllm/models/flint/ops/qk_norm_rope.py#L22) | Fused per-head q/k RMSNorm + NeoX RoPE + paged KV-cache write. **Symbols:** `_qk_norm_rope_cache_kernel` (L22), `qk_norm_rope_cache` (L106). |
| [`vllm/models/flint/ops/qkv_fused.py#L33`](../../../../OSS/vllm/vllm/models/flint/ops/qkv_fused.py#L33) | Fused decode qkv for Flint at M <= 8 tokens (CuTe DSL), two kernels: **Symbols:** `_kernels` (L33), `ldg128` (L59), `ldg128_nc` (L70), `unpack` (L82), `rsqrt` (L95), `ld_bf16` (L107), `ld_f32` (L119), `ld_i64` (L131). |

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

**Coverage ledger:** 15 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
