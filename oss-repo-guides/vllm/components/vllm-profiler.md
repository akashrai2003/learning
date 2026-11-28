# Vllm / Profiler

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 4

## Component responsibility

This guide groups the tracked files owned by `vllm/profiler` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/profiler/__init__.py`](../../../../OSS/vllm/vllm/profiler/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/profiler/layerwise_profile.py#L32`](../../../../OSS/vllm/vllm/profiler/layerwise_profile.py#L32) | Python implementation module: _ModuleTreeNode, is_leaf, is_torch_op, is_cuda, SummaryStatsEntry, ModelStatsEntry. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `_ModuleTreeNode` (L32), `is_leaf` (L39), `is_torch_op` (L43), `is_cuda` (L47), `SummaryStatsEntry` (L55), `ModelStatsEntry` (L63), `_StatsTreeNode` (L76), `LayerwiseProfileResults` (L83). |
| [`vllm/profiler/utils.py#L15`](../../../../OSS/vllm/vllm/profiler/utils.py#L15) | Python implementation module: trim_string_back, TablePrinter, __init__, print_table, _print_header, _print_row. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `trim_string_back` (L15), `TablePrinter` (L24), `__init__` (L25), `print_table` (L31), `_print_header` (L37), `_print_row` (L46), `_print_line` (L63), `indent_string` (L70). |
| [`vllm/profiler/wrapper.py#L36`](../../../../OSS/vllm/vllm/profiler/wrapper.py#L36) | Worker profiler backed by `triton.profiler` (Proton). **Symbols:** `WorkerProfiler` (L36), `__init__` (L37), `is_running` (L67), `should_annotate` (L72), `_start` (L77), `_stop` (L82), `_call_start` (L86), `_call_stop` (L94). |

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
