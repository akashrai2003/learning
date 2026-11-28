# Tests / Entrypoints / Cohere

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 8

## Component responsibility

This guide groups the tracked files owned by `tests/entrypoints/cohere` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/entrypoints/cohere/__init__.py`](../../../../OSS/vllm/tests/entrypoints/cohere/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/entrypoints/cohere/test_api_router.py#L58`](../../../../OSS/vllm/tests/entrypoints/cohere/test_api_router.py#L58) | Regression/integration test surface: _enable_cohere_api, _Handler, __init__, create_chat_v2, _RenderChatHandler. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_enable_cohere_api` (L58), `_Handler` (L74), `__init__` (L84), `create_chat_v2` (L87), `_RenderChatHandler` (L93), `to_chat_completion_request` (L103), `_engine_chat_template_kwargs` (L106), `_RenderHandler` (L113). |
| [`tests/entrypoints/cohere/test_chat_v2.py#L41`](../../../../OSS/vllm/tests/entrypoints/cohere/test_chat_v2.py#L41) | Regression/integration test surface: server, httpx_client, test_cohere_v2_chat_non_streaming, test_cohere_v2_chat_streaming, test_cohere_v2_chat_validation_error_returns_400. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `server` (L41), `httpx_client` (L88), `test_cohere_v2_chat_non_streaming` (L96), `test_cohere_v2_chat_streaming` (L133), `test_cohere_v2_chat_validation_error_returns_400` (L168), `test_cohere_v2_chat_render` (L180), `test_cohere_v2_chat_render_token_ids_decode_to_the_prompt` (L218), `test_cohere_v2_chat_render_validation_error_returns_400` (L249). |
| [`tests/entrypoints/cohere/test_cohere_chat_message.py#L29`](../../../../OSS/vllm/tests/entrypoints/cohere/test_cohere_chat_message.py#L29) | Regression/integration test surface: TestCitationSource, test_invalid_type_rejected, test_none_fields_excluded_from_dump, test_resolved_source_survives_json_round_trip, TestCitation. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `TestCitationSource` (L29), `test_invalid_type_rejected` (L30), `test_none_fields_excluded_from_dump` (L34), `test_resolved_source_survives_json_round_trip` (L41), `TestCitation` (L65), `test_invalid_type_rejected` (L66), `test_dump_excludes_none_fields` (L70), `TestCohereDeltaMessage` (L86). |
| [`tests/entrypoints/cohere/test_protocol.py#L45`](../../../../OSS/vllm/tests/entrypoints/cohere/test_protocol.py#L45) | Regression/integration test surface: TestCohereError, test_model_dump_excludes_none, TestCohereChatV2Request, test_empty_model_rejected, test_negative_max_tokens_rejected. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `TestCohereError` (L45), `test_model_dump_excludes_none` (L46), `TestCohereChatV2Request` (L56), `test_empty_model_rejected` (L57), `test_negative_max_tokens_rejected` (L63), `test_empty_messages_rejected` (L73), `test_zero_max_tokens_allowed` (L81), `test_invalid_tool_choice_rejected` (L90). |
| [`tests/entrypoints/cohere/test_registry_and_args.py#L27`](../../../../OSS/vllm/tests/entrypoints/cohere/test_registry_and_args.py#L27) | Regression/integration test surface: TestRendererRegistry, test_cohere_renderer_registered, TestTokenizerRegistry, test_cohere_aliased_to_cached_hf_tokenizer, TestTokenizerModeLiteral. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `TestRendererRegistry` (L27), `test_cohere_renderer_registered` (L28), `TestTokenizerRegistry` (L36), `test_cohere_aliased_to_cached_hf_tokenizer` (L37), `TestTokenizerModeLiteral` (L45), `test_cohere_is_a_valid_tokenizer_mode` (L46), `TestCohereCliArg` (L58), `test_default_value_on_dataclass_is_true` (L64). |
| [`tests/entrypoints/cohere/test_serving_conversion.py#L95`](../../../../OSS/vllm/tests/entrypoints/cohere/test_serving_conversion.py#L95) | Regression/integration test surface: _make_request, _convert, _FakeServing, __init__, _serving. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_request` (L95), `_convert` (L101), `_FakeServing` (L105), `__init__` (L114), `_serving` (L119), `_build_chat_completion_response` (L123), `TestMapFinishReason` (L190), `test_known_reasons` (L202). |
| [`tests/entrypoints/cohere/test_serving_streaming.py#L48`](../../../../OSS/vllm/tests/entrypoints/cohere/test_serving_streaming.py#L48) | Regression/integration test surface: _FakeServing, __init__, _serving, _parse_event, _make_chunk. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_FakeServing` (L48), `__init__` (L58), `_serving` (L63), `_parse_event` (L67), `_make_chunk` (L74), `_stream_from` (L122), `_drain` (L129), `TestSSEHelpers` (L144). |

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

**Coverage ledger:** 8 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
