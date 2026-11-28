# Tests / Fusion

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 2

## Component responsibility

This guide groups the tracked files owned by `tests/fusion` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/fusion/__init__.py#L1`](../../../../OSS/vllm/tests/fusion/__init__.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/fusion/test_quant_activation_contract.py#L100`](../../../../OSS/vllm/tests/fusion/test_quant_activation_contract.py#L100) | Regression/integration test surface: _all_kernel_classes, _probe, _resolved_apply_weights, test_only_known_backends_support_prequantized_input, test_supporting_backend_declares_consume_via_helper. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_all_kernel_classes` (L100), `_probe` (L115), `_resolved_apply_weights` (L144), `test_only_known_backends_support_prequantized_input` (L151), `test_supporting_backend_declares_consume_via_helper` (L156), `test_bridge_marks_supporting_and_skips_others` (L164), `test_as_quantized_activation_validates_key` (L177). |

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

**Coverage ledger:** 2 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
