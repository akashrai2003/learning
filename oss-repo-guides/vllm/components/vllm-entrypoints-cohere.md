# Vllm / Entrypoints / Cohere

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/cohere` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/cohere/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/cohere/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/cohere/api_router.py#L80`](../../../../OSS/vllm/vllm/entrypoints/cohere/api_router.py#L80) | FastAPI router for the Cohere Chat v2 API. **Symbols:** `_serving` (L80), `_serving_render` (L83), `_request_id` (L86), `_error_response` (L102), `chat_v2` (L131), `chat_v2_render` (L168), `CohereErrorEnvelopeMiddleware` (L213), `dispatch` (L229). |
| [`vllm/entrypoints/cohere/cohere_chat_message.py#L37`](../../../../OSS/vllm/vllm/entrypoints/cohere/cohere_chat_message.py#L37) | vLLM chat-protocol extensions for grounded (citation-carrying) models. **Symbols:** `CitationSource` (L37), `Citation` (L63), `CohereChatMessage` (L89), `_serialize` (L107), `CohereDeltaMessage` (L121), `_serialize` (L138). |
| [`vllm/entrypoints/cohere/protocol.py#L96`](../../../../OSS/vllm/vllm/entrypoints/cohere/protocol.py#L96) | Cohere Chat v2 API protocol. **Symbols:** `CohereError` (L96), `CohereChatV2Request` (L131), `_validate_model` (L198), `_validate_max_tokens` (L205), `_validate_tool_choice` (L215), `_normalize_message_roles` (L226), `_validate_messages` (L259), `CohereUsageBilledUnits` (L276). |
| [`vllm/entrypoints/cohere/serving.py#L124`](../../../../OSS/vllm/vllm/entrypoints/cohere/serving.py#L124) | Cohere Chat v2 API serving handler. **Symbols:** `_sse` (L124), `_emit` (L141), `ContentBlockType` (L152), `_map_finish_reason` (L177), `_CitablePosition` (L187), `CohereServingChatV2` (L221), `__init__` (L240), `create_chat_v2` (L304). |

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

**Coverage ledger:** 5 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
