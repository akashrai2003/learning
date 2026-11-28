# Vllm / Model Executor / Layers / Quantization / Utils / Humming

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 6

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/quantization/utils/humming` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/quantization/utils/humming/__init__.py#L1`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/utils/humming/__init__.py#L1) | Humming quantization integration. |
| [`vllm/model_executor/layers/quantization/utils/humming/activation.py#L100`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/utils/humming/activation.py#L100) | MoE activation expressions for Humming input processing. **Symbols:** `get_humming_activation` (L100). |
| [`vllm/model_executor/layers/quantization/utils/humming/linear.py#L33`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/utils/humming/linear.py#L33) | Prepare and execute Humming linear layers. **Symbols:** `_nbytes` (L33), `replace_layer_parameters` (L37), `adopt` (L56), `convert_linear_layer_to_humming_standard` (L90), `prepare_humming_linear_layer_config` (L128), `get_humming_linear_compute_config` (L224), `apply_humming_linear` (L234). |
| [`vllm/model_executor/layers/quantization/utils/humming/moe.py#L51`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/utils/humming/moe.py#L51) | Configure, prepare weights for, and assemble Humming MoE kernels. **Symbols:** `HummingMoEQuantConfig` (L51), `make_humming_moe_quant_config` (L62), `get_humming_moe_quant_config` (L125), `select_humming_moe_experts` (L203), `_make_log_backend` (L226), `_make_log_unsupported` (L229), `make_humming_moe_kernel` (L260), `_extract_sublayer_tensors` (L302). |
| [`vllm/model_executor/layers/quantization/utils/humming/priority.py#L14`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/utils/humming/priority.py#L14) | Humming kernel selection priority. **Symbols:** `prefers_humming` (L14), `prioritize_humming` (L26). |
| [`vllm/model_executor/layers/quantization/utils/humming/schema.py#L37`](../../../../OSS/vllm/vllm/model_executor/layers/quantization/utils/humming/schema.py#L37) | Map Humming schemas and handle shared checkpoint quantization settings. **Symbols:** `humming_update_schema_hadamard_block_size` (L37), `_humming_to_quant_dtype` (L58), `_humming_to_scale_dtype` (L81), `_group_shape` (L96), `weight_schema_to_quant_key` (L112), `input_schema_to_quant_key` (L158), `quant_key_to_input_schema` (L221), `_warn_input_fallback` (L271). |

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
