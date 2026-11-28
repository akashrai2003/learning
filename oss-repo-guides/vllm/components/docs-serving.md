# Docs / Serving

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 18

## Component responsibility

This guide groups the tracked files owned by `docs/serving` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`docs/serving/context_parallel_deployment.md#L1`](../../../../OSS/vllm/docs/serving/context_parallel_deployment.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/data_parallel_deployment.md#L1`](../../../../OSS/vllm/docs/serving/data_parallel_deployment.md#L1) | vllm serve $MODEL --data-parallel-size 4 --data-parallel-size-local 2 \ |
| [`docs/serving/distributed_troubleshooting.md#L1`](../../../../OSS/vllm/docs/serving/distributed_troubleshooting.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/expert_parallel_deployment.md#L1`](../../../../OSS/vllm/docs/serving/expert_parallel_deployment.md#L1) | vllm serve deepseek-ai/DeepSeek-V3-0324 \ |
| [`docs/serving/integrations/claude_code.md#L1`](../../../../OSS/vllm/docs/serving/integrations/claude_code.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/integrations/codex.md#L1`](../../../../OSS/vllm/docs/serving/integrations/codex.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/integrations/langchain.md#L1`](../../../../OSS/vllm/docs/serving/integrations/langchain.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/integrations/llamaindex.md#L1`](../../../../OSS/vllm/docs/serving/integrations/llamaindex.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/offline_inference.md#L1`](../../../../OSS/vllm/docs/serving/offline_inference.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/online_serving/README.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/README.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/online_serving/derenderer.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/derenderer.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/online_serving/generative_scoring.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/generative_scoring.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/online_serving/openai_compatible_server.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/openai_compatible_server.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/online_serving/renderer.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/renderer.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/online_serving/speech_to_text.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/speech_to_text.md#L1) | Documentation contract or contributor workflow; connect its promises to the implementation and tests. |
| [`docs/serving/online_serving/token_in_token_out.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/token_in_token_out.md#L1) | turn1 = httpx.post(url, json={ |
| [`docs/serving/online_serving/trace_replay.md#L1`](../../../../OSS/vllm/docs/serving/online_serving/trace_replay.md#L1) | trace_tokens = [15, 284, 1026, 374] |
| [`docs/serving/parallelism_scaling.md#L1`](../../../../OSS/vllm/docs/serving/parallelism_scaling.md#L1) | vllm serve gpt2 \ |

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

**Coverage ledger:** 18 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
