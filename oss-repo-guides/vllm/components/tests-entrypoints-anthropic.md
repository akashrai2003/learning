# Tests / Entrypoints / Anthropic

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `tests/entrypoints/anthropic` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/entrypoints/anthropic/__init__.py`](../../../../OSS/vllm/tests/entrypoints/anthropic/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/entrypoints/anthropic/test_anthropic_messages_conversion.py#L69`](../../../../OSS/vllm/tests/entrypoints/anthropic/test_anthropic_messages_conversion.py#L69) | Regression/integration test surface: _make_request, TestConvertImageSourceToUrl, test_base64_source, test_base64_png, test_url_source. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_request` (L69), `TestConvertImageSourceToUrl` (L86), `test_base64_source` (L87), `test_base64_png` (L95), `test_url_source` (L103), `test_missing_type_defaults_to_base64` (L110), `test_missing_media_type_defaults_to_jpeg` (L118), `test_url_source_missing_url_returns_empty` (L122). |
| [`tests/entrypoints/anthropic/test_error_type_mapping.py#L31`](../../../../OSS/vllm/tests/entrypoints/anthropic/test_error_type_mapping.py#L31) | Regression/integration test surface: test_error_type_is_translated_to_anthropic_vocabulary, test_stream_error_event_uses_translated_type, fake_generator, test_stream_mid_stream_exception_maps_to_api_error, failing_generator. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_error_type_is_translated_to_anthropic_vocabulary` (L31), `test_stream_error_event_uses_translated_type` (L61), `fake_generator` (L68), `test_stream_mid_stream_exception_maps_to_api_error` (L93), `failing_generator` (L98). |
| [`tests/entrypoints/anthropic/test_messages.py#L17`](../../../../OSS/vllm/tests/entrypoints/anthropic/test_messages.py#L17) | Regression/integration test surface: server, client, test_simple_messages, test_system_message, test_anthropic_streaming. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `server` (L17), `client` (L35), `test_simple_messages` (L41), `test_system_message` (L54), `test_anthropic_streaming` (L68), `test_anthropic_tool_call` (L95), `test_anthropic_tool_call_streaming` (L128), `test_anthropic_structured_output` (L163). |
| [`tests/entrypoints/anthropic/test_protocol_exports.py#L44`](../../../../OSS/vllm/tests/entrypoints/anthropic/test_protocol_exports.py#L44) | Regression/integration test surface: test_serving_protocol_exports_are_importable, test_anthropic_output_config_instantiation. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_serving_protocol_exports_are_importable` (L44), `test_anthropic_output_config_instantiation` (L49). |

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
