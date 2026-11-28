# Vllm / V1 / Spec Decode

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 4

## Component responsibility

This guide groups the tracked files owned by `vllm/v1/spec_decode` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/v1/spec_decode/__init__.py`](../../../../OSS/vllm/vllm/v1/spec_decode/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/v1/spec_decode/dynamic/__init__.py#L1`](../../../../OSS/vllm/vllm/v1/spec_decode/dynamic/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/v1/spec_decode/dynamic/utils.py#L7`](../../../../OSS/vllm/vllm/v1/spec_decode/dynamic/utils.py#L7) | Validate and normalize a Dynamic SD batch-size schedule. **Symbols:** `validate_and_normalize_dynamic_sd_schedule` (L7), `build_dynamic_sd_schedule_lookup` (L77). |
| [`vllm/v1/spec_decode/metrics.py#L19`](../../../../OSS/vllm/vllm/v1/spec_decode/metrics.py#L19) | Per-step iteration decoding stats from scheduler. **Symbols:** `SpecDecodingStats` (L19), `new` (L37), `observe_draft_stats_per_req` (L45), `SpecDecodingLogging` (L64), `__init__` (L72), `reset` (L79), `observe` (L87), `log` (L96). |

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
