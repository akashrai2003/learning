# Vllm / Model Executor / Layers / Attention

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 13

## Component responsibility

This guide groups the tracked files owned by `vllm/model_executor/layers/attention` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/model_executor/layers/attention/__init__.py#L26`](../../../../OSS/vllm/vllm/model_executor/layers/attention/__init__.py#L26) | Whether an attention-like layer requires deferred post-load processing. **Symbols:** `is_deferred_attention_layer` (L26). |
| [`vllm/model_executor/layers/attention/attention.py#L66`](../../../../OSS/vllm/vllm/model_executor/layers/attention/attention.py#L66) | Returns whether the quantization method should load quantized weights. **Symbols:** `validate_kv_sharing_target` (L66), `should_load_quant_weights` (L99), `_largest_kernel_block_within` (L106), `set_default_quant_scales` (L160), `_init_kv_cache_quant` (L184), `Attention` (L256), `__init__` (L268), `forward` (L537). |
| [`vllm/model_executor/layers/attention/chunked_local_attention.py#L32`](../../../../OSS/vllm/vllm/model_executor/layers/attention/chunked_local_attention.py#L32) | Python implementation module: create_chunked_local_attention_backend, ChunkedLocalAttentionBuilder, get_cudagraph_support, build, update_block_table, ChunkedLocalAttention. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `create_chunked_local_attention_backend` (L32), `ChunkedLocalAttentionBuilder` (L41), `get_cudagraph_support` (L43), `build` (L52), `update_block_table` (L67), `ChunkedLocalAttention` (L82), `__init__` (L83), `get_kv_cache_config` (L121). |
| [`vllm/model_executor/layers/attention/cross_attention.py#L31`](../../../../OSS/vllm/vllm/model_executor/layers/attention/cross_attention.py#L31) | Get cross-attention slot mappings. **Symbols:** `_get_cross_slot_mapping` (L31), `create_cross_attention_backend` (L74), `CrossAttentionBuilder` (L81), `build` (L82), `CrossAttentionImpl` (L134), `forward` (L135), `CrossAttention` (L187), `__init__` (L192). |
| [`vllm/model_executor/layers/attention/encoder_only_attention.py#L26`](../../../../OSS/vllm/vllm/model_executor/layers/attention/encoder_only_attention.py#L26) | Encoder attention is a special case that doesn't need a KV Cache. **Symbols:** `create_encoder_only_attention_backend` (L26), `EncoderOnlyAttentionBuilder` (L32), `build` (L33), `_warn_given_attn_backend` (L54), `EncoderOnlyAttention` (L74), `__init__` (L77), `get_kv_cache_config` (L130). |
| [`vllm/model_executor/layers/attention/kv_transfer_utils.py#L15`](../../../../OSS/vllm/vllm/model_executor/layers/attention/kv_transfer_utils.py#L15) | Decorator that handles KV layer transfer prior and after execution of **Symbols:** `maybe_transfer_kv_layer` (L15), `wrapper` (L38). |
| [`vllm/model_executor/layers/attention/mla_attention.py#L344`](../../../../OSS/vllm/vllm/model_executor/layers/attention/mla_attention.py#L344) | # MLA Common Components **Symbols:** `_detect_output_quant_key` (L344), `_canonicalize_sparse_mla_kv_cache_dtype` (L380), `_get_kv_b_proj_input_dtype` (L400), `split_kv_b_proj` (L429), `MLAAttention` (L447), `__init__` (L467), `bind_kv_cache` (L853), `_check_sliding_window_kv_cache_dtype` (L879). |
| [`vllm/model_executor/layers/attention/mm_encoder_attention.py#L62`](../../../../OSS/vllm/vllm/model_executor/layers/attention/mm_encoder_attention.py#L62) | Load per-layer FP8 Q/K/V scales from a JSON file. Results are cached. **Symbols:** `_load_fp8_scales_file` (L62), `_maybe_save_fp8_scales` (L106), `_get_flashinfer_workspace_buffer` (L180), `add_padding_to_seqlens` (L191), `bucket_flashinfer_max_seqlen` (L210), `_pad_flashinfer_cu_seqlens_buffer` (L221), `MMEncoderAttention` (L244), `compute_max_seqlen` (L249). |
| [`vllm/model_executor/layers/attention/prefill_prefix_lm_attention.py#L14`](../../../../OSS/vllm/vllm/model_executor/layers/attention/prefill_prefix_lm_attention.py#L14) | Decoder attention that runs non-causally (Prefix LM). **Symbols:** `PrefillPrefixLMAttention` (L14), `__init__` (L30). |
| [`vllm/model_executor/layers/attention/rswa_attention.py#L14`](../../../../OSS/vllm/vllm/model_executor/layers/attention/rswa_attention.py#L14) | Attention layer whose KV cache is managed by `RSWAManager`. **Symbols:** `RSWAAttention` (L14), `__init__` (L26), `get_kv_cache_config` (L30). |
| [`vllm/model_executor/layers/attention/sparse_mla_attention.py#L84`](../../../../OSS/vllm/vllm/model_executor/layers/attention/sparse_mla_attention.py#L84) | Shared MHA implementation and metadata builder for sparse MLA backends. **Symbols:** `_topk_mask_shape` (L84), `_masked_mha_workspace_fits` (L98), `_use_masked_mha` (L204), `_is_masked_mha_available` (L234), `SparseMLAPrefillMetadata` (L266), `SparseMLACommonMetadata` (L272), `build_shardq_metadata` (L295), `SparseMLACommonMetadataBuilder` (L336). |
| [`vllm/model_executor/layers/attention/sparse_mla_mask.py#L11`](../../../../OSS/vllm/vllm/model_executor/layers/attention/sparse_mla_mask.py#L11) | Python implementation module: dense_mask_mod, offset_dense_mask_mod. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `dense_mask_mod` (L11), `offset_dense_mask_mod` (L47). |
| [`vllm/model_executor/layers/attention/static_sink_attention.py#L41`](../../../../OSS/vllm/vllm/model_executor/layers/attention/static_sink_attention.py#L41) | Attention with static sink tokens. **Symbols:** `create_static_sink_attention_backend` (L41), `StaticSinkAttentionBuilder` (L48), `__init__` (L49), `build` (L80), `StaticSinkAttention` (L116), `__init__` (L119), `update_sink_kv` (L158), `forward_native` (L162). |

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

**Coverage ledger:** 13 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
