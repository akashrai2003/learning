# Vllm / Entrypoints / Anthropic

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 4

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/anthropic` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/anthropic/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/anthropic/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/anthropic/api_router.py#L36`](../../../../OSS/vllm/vllm/entrypoints/anthropic/api_router.py#L36) | Python implementation module: messages, translate_error_response, create_messages, count_tokens, attach_router. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `messages` (L36), `translate_error_response` (L40), `create_messages` (L64), `count_tokens` (L102), `attach_router` (L123). |
| [`vllm/entrypoints/anthropic/protocol.py#L18`](../../../../OSS/vllm/vllm/entrypoints/anthropic/protocol.py#L18) | Pydantic models for Anthropic API protocol. **Symbols:** `AnthropicError` (L18), `AnthropicErrorResponse` (L25), `translate_error_type` (L46), `AnthropicUsage` (L56), `AnthropicContentBlock` (L65), `validate_tool_change` (L100), `_reject_tool_changes` (L110), `AnthropicMessage` (L120). |
| [`vllm/entrypoints/anthropic/serving.py#L78`](../../../../OSS/vllm/vllm/entrypoints/anthropic/serving.py#L78) | Anthropic Messages API serving handler. **Symbols:** `_StreamError` (L78), `__init__` (L83), `_CountTokensChatRequest` (L88), `build_tok_params` (L92), `_build_anthropic_usage` (L103), `_to_anthropic_stop_reason` (L142), `_is_json` (L174), `wrap_data_with_event` (L182). |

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

**Coverage ledger:** 4 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
