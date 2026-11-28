# Tests / Entrypoints / Tool Parsers

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `tests/entrypoints/tool_parsers` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/entrypoints/tool_parsers/__init__.py`](../../../../OSS/vllm/tests/entrypoints/tool_parsers/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/entrypoints/tool_parsers/test_functiongemma_tool_parser.py#L27`](../../../../OSS/vllm/tests/entrypoints/tool_parsers/test_functiongemma_tool_parser.py#L27) | Regression/integration test surface: server, _tool_calls, test_arguments_reach_the_client, test_streamed_call_closes_when_next_call_starts_in_same_delta. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `server` (L27), `_tool_calls` (L44), `test_arguments_reach_the_client` (L84), `test_streamed_call_closes_when_next_call_starts_in_same_delta` (L90). |
| [`tests/entrypoints/tool_parsers/test_granite4_tool_parser.py#L14`](../../../../OSS/vllm/tests/entrypoints/tool_parsers/test_granite4_tool_parser.py#L14) | Regression/integration test surface: server, get_args, get_args_streaming, run_scenario, test_stop_sequence_interference. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `server` (L14), `get_args` (L168), `get_args_streaming` (L182), `run_scenario` (L203), `test_stop_sequence_interference` (L214). |
| [`tests/entrypoints/tool_parsers/test_hermes_tool_parser.py#L44`](../../../../OSS/vllm/tests/entrypoints/tool_parsers/test_hermes_tool_parser.py#L44) | Regression/integration test surface: ServerConfig, server_config, server, client, test_non_streaming_tool_call. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `ServerConfig` (L44), `server_config` (L90), `server` (L99), `client` (L107), `test_non_streaming_tool_call` (L149), `test_streaming_tool_call` (L181), `test_non_streaming_product_tool_call` (L227), `test_streaming_product_tool_call` (L268). |
| [`tests/entrypoints/tool_parsers/test_openai_tool_parser.py#L18`](../../../../OSS/vllm/tests/entrypoints/tool_parsers/test_openai_tool_parser.py#L18) | Regression/integration test surface: server, client, extract_reasoning_and_calls, test_calculator_tool_call_and_argument_accuracy, test_streaming_tool_call_get_time_with_reasoning. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `server` (L18), `client` (L32), `extract_reasoning_and_calls` (L126), `test_calculator_tool_call_and_argument_accuracy` (L162), `test_streaming_tool_call_get_time_with_reasoning` (L201), `test_streaming_multiple_tools` (L228), `test_invalid_tool_call` (L254), `test_tool_call_with_temperature` (L278). |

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
