# Vllm / V1

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 9

## Component responsibility

This guide groups the tracked files owned by `vllm/v1` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/__init__.py`](../../../../OSS/vllm/vllm/v1/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/v1/conf_compute_utils.py#L83`](../../../../OSS/vllm/vllm/v1/conf_compute_utils.py#L83) | Keep non-blocking host<->device copies non-blocking under NVIDIA CC. **Symbols:** `_new_external_stream` (L83), `new_external_d2h_stream` (L93), `register_inplace_h2d_target` (L119), `_staging_stream` (L141), `_d2h_stream` (L146), `_nbytes` (L150), `_bypass` (L154), `_h2d` (L158). |
| [`vllm/v1/kv_cache_interface.py#L41`](../../../../OSS/vllm/vllm/v1/kv_cache_interface.py#L41) | KV cache quantization mode. **Symbols:** `KVQuantMode` (L41), `is_per_token_head` (L73), `is_nvfp4` (L82), `is_octave` (L87), `is_turboquant` (L96), `is_ultraquant` (L106), `get_kv_quant_mode` (L111), `is_quantized_kv_cache` (L142). |
| [`vllm/v1/kv_cache_layout.py#L15`](../../../../OSS/vllm/vllm/v1/kv_cache_layout.py#L15) | Physical KV cache layout descriptor. **Symbols:** `KVCacheLayout` (L15), `stride_order` (L31), `layer_view_order` (L35), `is_layer_compact` (L40), `is_block_contiguous` (L45), `is_block_compact` (L50), `is_block_outermost` (L56). |
| [`vllm/v1/outputs.py#L36`](../../../../OSS/vllm/vllm/v1/outputs.py#L36) | CSR sampling masks; a request slice may contain multiple positions. **Symbols:** `LogprobsLists` (L36), `slice_request` (L49), `SamplingMaskLists` (L61), `slice_request` (L71), `to_nested_list` (L83), `LogprobsTensors` (L91), `tolists` (L105), `to_cpu_nonblocking` (L118). |
| [`vllm/v1/request.py#L37`](../../../../OSS/vllm/vllm/v1/request.py#L37) | Lightweight data for streaming session continuation. **Symbols:** `StreamingUpdate` (L37), `from_request` (L51), `Request` (L63), `__init__` (L64), `from_engine_core_request` (L262), `append_output_token_ids` (L292), `update_block_hashes` (L305), `truncate_block_hashes` (L310). |
| [`vllm/v1/serial_utils.py#L57`](../../../../OSS/vllm/vllm/v1/serial_utils.py#L57) | Recursively encode type information for nested structures of **Symbols:** `OOBTensorConsumer` (L57), `__call__` (L59), `new_message` (L68), `_log_insecure_serialization_warning` (L77), `_typestr` (L84), `_encode_type_info_recursive` (L91), `_decode_type_info_recursive` (L103), `UtilityResult` (L128). |
| [`vllm/v1/token_buffer.py#L15`](../../../../OSS/vllm/vllm/v1/token_buffer.py#L15) | `dst.extend(src[start:stop])`, copied without Python ints when both are **Symbols:** `TokenBuffer` (L15), `__init__` (L16), `TokenBuffer` (L20), `__new__` (L25), `__getitem__` (L35), `__eq__` (L39), `__ne__` (L44), `__add__` (L47). |
| [`vllm/v1/utils.py#L49`](../../../../OSS/vllm/vllm/v1/utils.py#L49) | Buffer to easily copy tensors between CPU and GPU. **Symbols:** `ConstantList` (L49), `__init__` (L50), `append` (L53), `extend` (L56), `insert` (L59), `pop` (L62), `remove` (L65), `clear` (L68). |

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

**Coverage ledger:** 9 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
