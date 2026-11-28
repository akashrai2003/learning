# Vllm / Inputs

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 3

## Component responsibility

This guide groups the tracked files owned by `vllm/inputs` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/inputs/__init__.py#L1`](../../../../OSS/vllm/vllm/inputs/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/inputs/engine.py#L18`](../../../../OSS/vllm/vllm/inputs/engine.py#L18) | Schema and utilities for inputs to the engine client (`LLMEngine`/`AsyncLLM`). **Symbols:** `_InputOptions` (L18), `TokensInput` (L33), `tokens_input` (L53), `EmbedsInput` (L72), `embeds_input` (L98), `MultiModalInput` (L135), `mm_input` (L165), `MultiModalEncDecInput` (L190). |
| [`vllm/inputs/llm.py#L29`](../../../../OSS/vllm/vllm/inputs/llm.py#L29) | Schema and utilities for input prompts to the LLM API. **Symbols:** `MultiModalDataBuiltins` (L29), `_PromptOptions` (L64), `TextPrompt` (L104), `TokensPrompt` (L111), `EmbedsPrompt` (L133), `ExplicitEncoderDecoderPrompt` (L193), `DataPrompt` (L237). |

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
