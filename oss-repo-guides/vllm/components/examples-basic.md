# Examples / Basic

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 10

## Component responsibility

This guide groups the tracked files owned by `examples/basic` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`examples/basic/offline_inference/README.md#L1`](../../../../OSS/vllm/examples/basic/offline_inference/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`examples/basic/offline_inference/basic.py#L17`](../../../../OSS/vllm/examples/basic/offline_inference/basic.py#L17) | Python implementation module: main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `main` (L17). |
| [`examples/basic/offline_inference/chat.py#L9`](../../../../OSS/vllm/examples/basic/offline_inference/chat.py#L9) | Python implementation module: create_parser, main, print_outputs. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `create_parser` (L9), `main` (L26), `print_outputs` (L48). |
| [`examples/basic/offline_inference/classify.py#L10`](../../../../OSS/vllm/examples/basic/offline_inference/classify.py#L10) | Python implementation module: parse_args, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `parse_args` (L10), `main` (L22). |
| [`examples/basic/offline_inference/embed.py#L11`](../../../../OSS/vllm/examples/basic/offline_inference/embed.py#L11) | Python implementation module: parse_args, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `parse_args` (L11), `main` (L23). |
| [`examples/basic/offline_inference/generate.py#L8`](../../../../OSS/vllm/examples/basic/offline_inference/generate.py#L8) | Python implementation module: create_parser, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `create_parser` (L8), `main` (L23). |
| [`examples/basic/offline_inference/score.py#L10`](../../../../OSS/vllm/examples/basic/offline_inference/score.py#L10) | Python implementation module: parse_args, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `parse_args` (L10), `main` (L22). |
| [`examples/basic/online_serving/openai_chat_completion_client.py#L27`](../../../../OSS/vllm/examples/basic/online_serving/openai_chat_completion_client.py#L27) | Example Python client for OpenAI Chat Completion using vLLM API server **Symbols:** `parse_args` (L27), `main` (L35). |
| [`examples/basic/online_serving/openai_completion_client.py#L13`](../../../../OSS/vllm/examples/basic/online_serving/openai_completion_client.py#L13) | Python implementation module: parse_args, main. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `parse_args` (L13), `main` (L21). |
| [`examples/basic/online_serving/watermark_detection_server.py#L20`](../../../../OSS/vllm/examples/basic/online_serving/watermark_detection_server.py#L20) | Minimal reference server for watermark detection. **Symbols:** `DetectionRequest` (L20), `DetectionResponse` (L24), `detect` (L32), `parse_args` (L45), `main` (L57). |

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

**Coverage ledger:** 10 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
