# Tests / Ir

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 3

## Component responsibility

This guide groups the tracked files owned by `tests/ir` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/ir/ir_test_utils.py#L19`](../../../../OSS/vllm/tests/ir/ir_test_utils.py#L19) | Regression/integration test surface: clone_args, supported_providers, assert_close. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `clone_args` (L19), `supported_providers` (L23), `assert_close` (L29). |
| [`tests/ir/test_inplace_op.py#L15`](../../../../OSS/vllm/tests/ir/test_inplace_op.py#L15) | Regression/integration test surface: _custom_mm2, _custom_mm2_regular, _custom_mm2_inplace, _custom_mm2_functional, _custom_mm2_inplace_with_functional. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_custom_mm2` (L15), `_custom_mm2_regular` (L20), `_custom_mm2_inplace` (L25), `_custom_mm2_functional` (L33), `_custom_mm2_inplace_with_functional` (L42), `TestInplaceOp` (L47), `test_registration` (L48), `test_inplace_dispatching` (L59). |
| [`tests/ir/test_op.py#L19`](../../../../OSS/vllm/tests/ir/test_op.py#L19) | Regression/integration test surface: CustomError, custom_add_op, _custom_add, impl_a, impl_b. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `CustomError` (L19), `custom_add_op` (L24), `_custom_add` (L28), `impl_a` (L32), `impl_b` (L36), `impl_even` (L45), `test_registration_overloads` (L51), `_custom_sub` (L58). |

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
