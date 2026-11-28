# Examples / Tool Calling

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `examples/tool_calling` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`examples/tool_calling/chat_with_tools_offline.py#L62`](../../../../OSS/vllm/examples/tool_calling/chat_with_tools_offline.py#L62) | Python implementation module: generate_random_id, get_current_weather. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `generate_random_id` (L62), `get_current_weather` (L69). |
| [`examples/tool_calling/openai_chat_completion_client_with_tools.py#L73`](../../../../OSS/vllm/examples/tool_calling/openai_chat_completion_client_with_tools.py#L73) | Set up this example by starting a vLLM OpenAI-compatible server with tool call **Symbols:** `get_current_weather` (L73), `handle_tool_calls_stream` (L80), `handle_tool_calls_arguments` (L100), `main` (L125). |
| [`examples/tool_calling/openai_chat_completion_client_with_tools_required.py#L99`](../../../../OSS/vllm/examples/tool_calling/openai_chat_completion_client_with_tools_required.py#L99) | To run this example, you can start the vLLM server **Symbols:** `main` (L99). |
| [`examples/tool_calling/openai_chat_completion_client_with_tools_xlam.py#L25`](../../../../OSS/vllm/examples/tool_calling/openai_chat_completion_client_with_tools_xlam.py#L25) | Set up this example by starting a vLLM OpenAI-compatible server with tool call **Symbols:** `get_weather` (L25), `calculate_expression` (L29), `translate_text` (L37), `process_response` (L106), `run_test_case` (L195), `main` (L218). |
| [`examples/tool_calling/openai_chat_completion_client_with_tools_xlam_streaming.py#L27`](../../../../OSS/vllm/examples/tool_calling/openai_chat_completion_client_with_tools_xlam_streaming.py#L27) | Set up this example by starting a vLLM OpenAI-compatible server with tool call **Symbols:** `get_weather` (L27), `calculate_expression` (L31), `translate_text` (L39), `process_stream` (L108), `run_test_case` (L224), `main` (L247). |
| [`examples/tool_calling/openai_responses_client_with_mcp_tools.py#L23`](../../../../OSS/vllm/examples/tool_calling/openai_responses_client_with_mcp_tools.py#L23) | Example demonstrating MCP (Model Context Protocol) tools with the Responses API. **Symbols:** `example_no_filter` (L23), `example_wildcard` (L52), `example_specific_tools` (L83), `example_object_format` (L119), `main` (L157). |
| [`examples/tool_calling/openai_responses_client_with_tools.py#L18`](../../../../OSS/vllm/examples/tool_calling/openai_responses_client_with_tools.py#L18) | Set up this example by starting a vLLM OpenAI-compatible server with tool call **Symbols:** `get_weather` (L18), `main` (L48). |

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

**Coverage ledger:** 7 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
