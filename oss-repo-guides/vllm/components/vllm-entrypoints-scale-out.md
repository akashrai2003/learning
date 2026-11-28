# Vllm / Entrypoints / Scale Out

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 15

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/scale_out` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/scale_out/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/scale_out/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/scale_out/derender/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/scale_out/derender/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/scale_out/derender/api_router.py#L27`](../../../../OSS/vllm/vllm/entrypoints/scale_out/derender/api_router.py#L27) | Derender a generate response into a ChatCompletionResponse. **Symbols:** `derender` (L27), `derender_chat_completion` (L40), `derender_completion` (L90). |
| [`vllm/entrypoints/scale_out/derender/serving.py#L47`](../../../../OSS/vllm/vllm/entrypoints/scale_out/derender/serving.py#L47) | Python implementation module: ServingDerender, __init__, _validate_derender_bounds, _validate_prompt_token_ids, derender_chat_response, derender_completion_response. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `ServingDerender` (L47), `__init__` (L48), `_validate_derender_bounds` (L63), `_validate_prompt_token_ids` (L128), `derender_chat_response` (L142), `derender_completion_response` (L227), `derender_chat_stream_response` (L302), `derender_completion_stream_response` (L411). |
| [`vllm/entrypoints/scale_out/factories.py#L33`](../../../../OSS/vllm/vllm/entrypoints/scale_out/factories.py#L33) | Python implementation module: init_render_state, init_scale_out_state, register_scale_out_api_routers, disabled_scale_out. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `init_render_state` (L33), `init_scale_out_state` (L59), `register_scale_out_api_routers` (L91), `disabled_scale_out` (L111). |
| [`vllm/entrypoints/scale_out/render/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/scale_out/render/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/scale_out/render/api_router.py#L26`](../../../../OSS/vllm/vllm/entrypoints/scale_out/render/api_router.py#L26) | Python implementation module: render, render_chat_completion, render_messages, render_completion, render_responses. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `render` (L26), `render_chat_completion` (L41), `render_messages` (L64), `render_completion` (L84), `render_responses` (L105). |
| [`vllm/entrypoints/scale_out/render/serving.py#L55`](../../../../OSS/vllm/vllm/entrypoints/scale_out/render/serving.py#L55) | Move KV/EC transfer params out of `extra_args`. **Symbols:** `_hoist_transfer_params` (L55), `ServingRender` (L73), `__init__` (L74), `render_chat_request` (L118), `_build_parse_context` (L229), `render_messages_request` (L246), `render_completion_request` (L268), `render_responses_request` (L341). |
| [`vllm/entrypoints/scale_out/token_in_token_out/__init__.py`](../../../../OSS/vllm/vllm/entrypoints/scale_out/token_in_token_out/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/entrypoints/scale_out/token_in_token_out/api_router.py#L36`](../../../../OSS/vllm/vllm/entrypoints/scale_out/token_in_token_out/api_router.py#L36) | Yields `parts`, dropping each so sent parts can be freed. **Symbols:** `tokenization` (L36), `generate_tokens` (L40), `engine_client` (L44), `_send_parts` (L51), `generate` (L70), `abort_requests` (L98), `attach_router` (L129). |
| [`vllm/entrypoints/scale_out/token_in_token_out/logprobs_render.py#L24`](../../../../OSS/vllm/vllm/entrypoints/scale_out/token_in_token_out/logprobs_render.py#L24) | Renders `/inference/v1/generate` sample logprobs from `FlatLogprobs` **Symbols:** `_object_array` (L24), `_LeadTable` (L30), `__init__` (L36), `_formatted` (L41), `lookup` (L46), `_rank_pieces` (L66), `render_tokens_logprobs` (L71), `_render_tokens_logprobs` (L90). |
| [`vllm/entrypoints/scale_out/token_in_token_out/mm_features.py#L35`](../../../../OSS/vllm/vllm/entrypoints/scale_out/token_in_token_out/mm_features.py#L35) | Helpers for render-time multimodal feature extraction and generate input. **Symbols:** `merge_mm_kwargs_items` (L35), `_encode_metadata_items` (L47), `_encode_mm_metadata` (L72), `mm_kwargs_from_features` (L94), `rebuild_mm_placeholders` (L155), `placeholder_ranges_from_engine_input` (L174), `mm_hashes_from_engine_input` (L197), `extract_mm_features` (L208). |
| [`vllm/entrypoints/scale_out/token_in_token_out/mm_serde.py#L17`](../../../../OSS/vllm/vllm/entrypoints/scale_out/token_in_token_out/mm_serde.py#L17) | Encode/decode utilities for multimodal tensors and field metadata **Symbols:** `encode_mm_kwargs_item` (L17), `decode_mm_kwargs_item` (L24). |
| [`vllm/entrypoints/scale_out/token_in_token_out/protocol.py#L60`](../../../../OSS/vllm/vllm/entrypoints/scale_out/token_in_token_out/protocol.py#L60) | Chat request context the generate server needs to parse output. **Symbols:** `ParseContext` (L60), `to_chat_request` (L85), `PlaceholderRangeInfo` (L114), `_check_is_embed_length` (L127), `_has_serialized_mm_items` (L133), `MultiModalFeatures` (L141), `_validate_parallel_fields` (L185), `ReasoningParserKwargs` (L262). |
| [`vllm/entrypoints/scale_out/token_in_token_out/serving.py#L126`](../../../../OSS/vllm/vllm/entrypoints/scale_out/token_in_token_out/serving.py#L126) | Server-wide state for `features.kwargs_refs`, created at startup. **Symbols:** `_MMTensorRefs` (L126), `__init__` (L129), `_close_result_generator` (L141), `_clamp_logprob` (L151), `_logprob_token` (L160), `_top_logprob` (L177), `ServingTokens` (L186), `__init__` (L189). |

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
