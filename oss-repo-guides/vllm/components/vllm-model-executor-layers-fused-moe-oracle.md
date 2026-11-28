# Vllm / Model Executor / Layers / Fused Moe / Oracle

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 11

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/fused_moe/oracle` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/fused_moe/oracle/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/layers/fused_moe/oracle/base.py#L38`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/base.py#L38) | Abstract base class for MoE kernel oracles. **Symbols:** `RequantizationSourceExperts` (L38), `MoEKernelOracle` (L46), `__init__` (L67), `backend_enum_cls` (L78), `maybe_skip_for_requantization_source` (L84), `get_priority_backends` (L96), `backend_to_kernel_cls` (L101), `get_oot_backends` (L113). |
| [`vllm/model_executor/layers/fused_moe/oracle/fp8.py#L56`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/fp8.py#L56) | Get available backends in priority order based on platform and config. **Symbols:** `Fp8MoeBackend` (L56), `_get_priority_backends` (L97), `_move_to_front` (L125), `backend_to_kernel_cls` (L166), `map_fp8_backend` (L296), `_resolve_fp8_backend` (L302), `refine_fp8_moe_block_shape` (L329), `pad_tp_shard_to_weight_blocks` (L361). |
| [`vllm/model_executor/layers/fused_moe/oracle/int8.py#L32`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/int8.py#L32) | Get available backends in priority order based on platform and config. **Symbols:** `Int8MoeBackend` (L32), `_get_priority_backends` (L40), `backend_to_kernel_cls` (L51), `map_int8_backend` (L91), `Int8MoEKernelOracle` (L105), `backend_to_kernel_cls` (L111), `select_int8_moe_backend` (L117), `make_int8_moe_quant_config` (L155). |
| [`vllm/model_executor/layers/fused_moe/oracle/int_wna16.py#L65`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/int_wna16.py#L65) | Symmetric group-quantized weights in the canonical N-first layout, for **Symbols:** `WNA16WeightFormat` (L65), `WNA16MoEBackend` (L76), `backend_to_kernel_cls` (L93), `_get_priority_backends` (L157), `_zen_cpu_num_bits` (L185), `_backend_incompatibility_reason` (L200), `map_wna16_backend` (L301), `_backend_activation_key` (L320). |
| [`vllm/model_executor/layers/fused_moe/oracle/mxfp4.py#L86`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/mxfp4.py#L86) | Back each loaded param and its triton_kernels tensor by one storage, so the **Symbols:** `store_params_in_triton` (L86), `triton_weight` (L94), `_pack_deepgemm_mxfp4_scales` (L99), `_swizzle_cutlass_mxfp4_scales` (L133), `Mxfp4MoeBackend` (L145), `backend_to_kernel_cls` (L223), `map_mxfp4_backend` (L378), `_get_priority_backends_for_gpt_oss` (L428). |
| [`vllm/model_executor/layers/fused_moe/oracle/mxfp8.py#L48`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/mxfp8.py#L48) | Resolve the MXFP8 expert classes for a backend. **Symbols:** `_mxfp8_backend_to_kernel_cls` (L48), `Mxfp8MoEKernelOracle` (L96), `backend_to_kernel_cls` (L102), `_select_kernel_cls` (L108), `select_mxfp8_moe_backend` (L119), `for` (L126). |
| [`vllm/model_executor/layers/fused_moe/oracle/nvfp4.py#L47`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/nvfp4.py#L47) | Map user's MoEBackend to NvFp4MoeBackend. **Symbols:** `NvFp4MoeBackend` (L47), `is_global_sf_supported_for_nvfp4_backend` (L81), `backend_to_kernel_cls` (L89), `map_nvfp4_backend` (L178), `_use_a16` (L200), `NvFp4MoEKernelOracle` (L206), `backend_to_kernel_cls` (L212), `nvfp4_backend_supports_csf_scales` (L218). |
| [`vllm/model_executor/layers/fused_moe/oracle/unquantized.py#L38`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/unquantized.py#L38) | Get available backends in priority order based on platform and config. **Symbols:** `UnquantizedMoeBackend` (L38), `_get_priority_backends` (L54), `_move_to_back` (L60), `backend_to_kernel_cls` (L123), `map_unquantized_backend` (L201), `_trtllm_bf16_lora_supported` (L219), `select_unquantized_moe_backend` (L244), `aiter_moe_intermediate_alignment` (L383). |
| [`vllm/model_executor/layers/fused_moe/oracle/w4a8.py#L29`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/w4a8.py#L29) | Python implementation module: W4A8MoeBackend, backend_to_kernel_cls, select_w4a8_moe_backend, convert_to_w4a8_moe_kernel_format, make_w4a8_moe_quant_config, make_w4a8_moe_kernel. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `W4A8MoeBackend` (L29), `backend_to_kernel_cls` (L34), `select_w4a8_moe_backend` (L59), `convert_to_w4a8_moe_kernel_format` (L100), `make_w4a8_moe_quant_config` (L199), `make_w4a8_moe_kernel` (L227). |
| [`vllm/model_executor/layers/fused_moe/oracle/w4a8_int8.py#L29`](../../../../OSS/vllm/vllm/model_executor/layers/fused_moe/oracle/w4a8_int8.py#L29) | Get available backends in priority order based on platform and config. **Symbols:** `W4A8Int8MoeBackend` (L29), `_get_priority_backends` (L35), `backend_to_kernel_cls` (L47), `map_w4a8_int8_backend` (L62), `W4A8Int8MoEKernelOracle` (L75), `backend_to_kernel_cls` (L81), `select_w4a8_int8_moe_backend` (L87), `make_w4a8_int8_moe_quant_config` (L134). |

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

**Coverage ledger:** 11 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
