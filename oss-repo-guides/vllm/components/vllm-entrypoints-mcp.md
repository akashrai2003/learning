# Vllm / Entrypoints / Mcp

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 3

## Component responsibility

This guide groups the tracked files owned by `vllm/entrypoints/mcp` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/entrypoints/mcp/__init__.py#L1`](../../../../OSS/vllm/vllm/entrypoints/mcp/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/entrypoints/mcp/tool.py#L25`](../../../../OSS/vllm/vllm/entrypoints/mcp/tool.py#L25) | Check if the gpt-oss is installed and its version is at least 0.0.7. **Symbols:** `validate_gpt_oss_install` (L25), `Tool` (L48), `get_result` (L50), `get_result_parsable_context` (L54), `HarmonyBrowserTool` (L58), `__init__` (L59), `get_result` (L82), `get_result_parsable_context` (L92). |
| [`vllm/entrypoints/mcp/tool_server.py#L20`](../../../../OSS/vllm/vllm/entrypoints/mcp/tool_server.py#L20) | Python implementation module: list_server_and_tools, trim_schema, post_process_tools_description, ToolServer, has_tool, get_tool_description. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `list_server_and_tools` (L20), `trim_schema` (L33), `post_process_tools_description` (L58), `ToolServer` (L76), `has_tool` (L78), `get_tool_description` (L83), `new_session` (L92), `MCPToolServer` (L99). |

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

**Coverage ledger:** 3 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
