# Vllm / Model Executor / Layers / Fusion

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 6

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/fusion` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/fusion/__init__.py`](../../../../OSS/vllm/vllm/model_executor/layers/fusion/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/model_executor/layers/fusion/act_nvfp4_quant.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/fusion/act_nvfp4_quant.py#L19) | Fuse ReLU2 or exact GELU, selected by act ("relu2" or "gelu"), and block16 **Symbols:** `_act_nvfp4_max_rows` (L19), `_rcp_ftz` (L28), `_max_ignore_nan` (L40), `_e4m3_satfinite` (L45), `_act_nvfp4_quant_kernel` (L59), `_act_nvfp4_quant_fake` (L147), `_act_nvfp4_quant` (L160), `act_nvfp4_quant` (L199). |
| [`vllm/model_executor/layers/fusion/fused_act_quant.py#L52`](../../../../OSS/vllm/vllm/model_executor/layers/fusion/fused_act_quant.py#L52) | Producer side of the QuantizedActivation contract for activation layers. **Symbols:** `_silu_and_mul_fp8_static` (L52), `_silu_and_mul_fp8_dynamic_block` (L72), `_silu_and_mul_fp8_dynamic_128` (L107), `_silu_and_mul_nvfp4_dynamic` (L114), `_relu_squared_static_fp8_quant_supported` (L167), `_uses_native_relu_squared` (L186), `_act_nvfp4_quant_supported` (L203), `_relu_squared_nvfp4_quant_supported` (L225). |
| [`vllm/model_executor/layers/fusion/mm_input_norm.py#L33`](../../../../OSS/vllm/vllm/model_executor/layers/fusion/mm_input_norm.py#L33) | Fused Normalisation on the Device. **Symbols:** `_fused_mm_input_norm_kernel` (L33), `fused_mm_input_norm_triton` (L69), `NormParams` (L126), `is_identity` (L134), `_load_norm_params` (L145), `_validate_layout` (L190), `IdentityInputNorm` (L202), `input_dtype` (L211). |
| [`vllm/model_executor/layers/fusion/quant_activation.py#L21`](../../../../OSS/vllm/vllm/model_executor/layers/fusion/quant_activation.py#L21) | A QuantizedActivation is a pre-quantized activation produced by a fused kernel **Symbols:** `QuantizedActivation` (L21), `flatten` (L39), `weak_ref` (L55), `expose_input_quant_key` (L66), `get_input_quant_key` (L82), `as_quantized_activation` (L89). |
| [`vllm/model_executor/layers/fusion/relu2_fp8_quant.py#L19`](../../../../OSS/vllm/vllm/model_executor/layers/fusion/relu2_fp8_quant.py#L19) | BF16 ReLU2 followed by static per-tensor FP8 quantization. **Symbols:** `_relu_squared_static_fp8_quant_kernel` (L19), `relu_squared_static_fp8_quant` (L43). |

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

**Coverage ledger:** 6 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
