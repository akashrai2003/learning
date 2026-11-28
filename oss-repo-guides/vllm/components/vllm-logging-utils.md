# Vllm / Logging Utils

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `vllm/logging_utils` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/logging_utils/__init__.py#L1`](../../../../OSS/vllm/vllm/logging_utils/__init__.py#L1) | Python implementation module. Trace its callers, state owner, return contract, and nearest test. |
| [`vllm/logging_utils/dump_input.py#L20`](../../../../OSS/vllm/vllm/logging_utils/dump_input.py#L20) | Attributes of `obj`, including the ones a slotted dataclass keeps outside **Symbols:** `_is_dataclass_instance` (L20), `_object_items` (L24), `prepare_object_to_dump` (L33), `dump_engine_exception` (L70), `_dump_engine_exception` (L81). |
| [`vllm/logging_utils/formatter.py#L12`](../../../../OSS/vllm/vllm/logging_utils/formatter.py#L12) | Adds logging prefix to newlines to align multi-line messages. **Symbols:** `NewLineFormatter` (L12), `__init__` (L15), `format` (L22), `shrink_path` (L23), `ColoredFormatter` (L81), `__init__` (L102), `format` (L123). |
| [`vllm/logging_utils/lazy.py#L8`](../../../../OSS/vllm/vllm/logging_utils/lazy.py#L8) | Wrap a zero-argument callable evaluated only during log formatting. **Symbols:** `lazy` (L8), `__init__` (L13), `__str__` (L16), `__repr__` (L19). |
| [`vllm/logging_utils/log_time.py#L9`](../../../../OSS/vllm/vllm/logging_utils/log_time.py#L9) | Provides a timeslice logging decorator. **Symbols:** `logtime` (L9), `_inner` (L14), `_wrapper` (L16). |
| [`vllm/logging_utils/torch_tensor.py#L6`](../../../../OSS/vllm/vllm/logging_utils/torch_tensor.py#L6) | Python implementation module: tensors_str_no_data. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `tensors_str_no_data` (L6). |
| [`vllm/logging_utils/uvicorn_logging.py#L12`](../../../../OSS/vllm/vllm/logging_utils/uvicorn_logging.py#L12) | Uvicorn logging configuration and access log filtering. **Symbols:** `UvicornAccessLogFilter` (L12), `__init__` (L33), `filter` (L37), `create_uvicorn_log_config` (L68). |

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
