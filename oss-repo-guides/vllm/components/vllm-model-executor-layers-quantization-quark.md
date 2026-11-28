# Vllm / Model Executor / Layers / Quantization / Quark

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 12

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/quantization/quark` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/quantization/quark/__init__.py`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/model_executor/layers/quantization/quark/quark.py#L96`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/quark.py#L96) | Supports loading kv-cache scaling factors from quark checkpoints. **Symbols:** `QuantKeyMatch` (L96), `__bool__` (L101), `QuarkConfig` (L105), `__init__` (L106), `get_linear_method` (L132), `get_supported_act_dtypes` (L135), `get_min_capability` (L139), `get_name` (L142). |
| [`vllm/model_executor/layers/quantization/quark/quark_moe.py#L151`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/quark_moe.py#L151) | Quark packed INT4 weight-only MoE method. **Symbols:** `QuarkMoEMethod` (L151), `__init__` (L155), `get_moe_method_target` (L173), `get_moe_method` (L260), `QuarkW4A16Int4MoEMethod` (L319), `__init__` (L330), `create_weights` (L360), `process_weights_after_loading` (L460). |
| [`vllm/model_executor/layers/quantization/quark/schemes/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/model_executor/layers/quantization/quark/schemes/quark_nvfp4.py#L33`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/quark_nvfp4.py#L33) | Quark NVFP4 quantization scheme. **Symbols:** `QuarkNVFP4` (L33), `__init__` (L46), `get_min_capability` (L62), `create_weights` (L66), `process_weights_after_loading` (L126), `apply_weights` (L160). |
| [`vllm/model_executor/layers/quantization/quark/schemes/quark_ocp_mx.py#L53`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/quark_ocp_mx.py#L53) | Python implementation module: QuarkOCP_MX, __init__, get_packed_dim, _expanding_scale_loader, expanding_loader, get_min_capability. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `QuarkOCP_MX` (L53), `__init__` (L58), `get_packed_dim` (L116), `_expanding_scale_loader` (L133), `expanding_loader` (L145), `get_min_capability` (L154), `process_weights_after_loading` (L157), `create_weights` (L160). |
| [`vllm/model_executor/layers/quantization/quark/schemes/quark_scheme.py#L13`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/quark_scheme.py#L13) | Abstract class used to describe the weight creation and forward pass **Symbols:** `QuarkScheme` (L13), `__init__` (L21), `get_min_capability` (L37), `create_weights` (L42), `apply_weights` (L47), `process_weights_after_loading` (L63). |
| [`vllm/model_executor/layers/quantization/quark/schemes/quark_w4a16_int4.py#L39`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/quark_w4a16_int4.py#L39) | Quark packed INT4 weight-only linear scheme via MPLinearKernel. **Symbols:** `QuarkW4A16Int4` (L39), `__init__` (L50), `get_min_capability` (L73), `create_weights` (L76), `weight_scale_loader` (L118), `process_weights_after_loading` (L177), `apply_weights` (L205). |
| [`vllm/model_executor/layers/quantization/quark/schemes/quark_w4a8_mxfp4_fp8.py#L36`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/quark_w4a8_mxfp4_fp8.py#L36) | - Weights: MXFP4 with E8M0 scales per block of 32 **Symbols:** `QuarkW4A8_MXFP4_FP8` (L36), `__init__` (L46), `get_min_capability` (L72), `get_packed_dim` (L75), `create_weights` (L79), `process_weights_after_loading` (L133), `apply_weights` (L143), `_apply_aiter_kernel` (L154). |
| [`vllm/model_executor/layers/quantization/quark/schemes/quark_w8a8_fp8.py#L50`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/quark_w8a8_fp8.py#L50) | Python implementation module: QuarkW8A8Fp8, __init__, get_min_capability, process_weights_after_loading, create_weights, apply_weights. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `QuarkW8A8Fp8` (L50), `__init__` (L61), `get_min_capability` (L75), `process_weights_after_loading` (L79), `create_weights` (L141), `apply_weights` (L207), `QuarkW8A8Fp8PerBlock` (L216), `__init__` (L223). |
| [`vllm/model_executor/layers/quantization/quark/schemes/quark_w8a8_int8.py#L33`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/schemes/quark_w8a8_int8.py#L33) | Python implementation module: QuarkW8A8Int8, __init__, get_min_capability, create_weights, _scale_weight_loader, process_weights_after_loading. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `QuarkW8A8Int8` (L33), `__init__` (L47), `get_min_capability` (L62), `create_weights` (L66), `_scale_weight_loader` (L78), `process_weights_after_loading` (L154), `apply_weights` (L158). |
| [`vllm/model_executor/layers/quantization/quark/utils.py#L17`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/quark/utils.py#L17) | Parse required W4A16 INT4/UINT4 weight fields from Quark config. **Symbols:** `deep_compare` (L17), `should_ignore_layer` (L31), `parse_w4a16_int4_weight_config` (L69), `canonicalize_quark_packed_int4` (L93), `quark_quantize_weight_to_mxfp4` (L127). |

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

**Coverage ledger:** 12 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
