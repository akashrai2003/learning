# Tests / Standalone Tests

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 4

## Component responsibility

This guide groups the tracked files owned by `tests/standalone_tests` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/standalone_tests/lazy_imports.py#L1`](../../../../OSS/vllm/tests/standalone_tests/lazy_imports.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/standalone_tests/python_only_compile.sh#L75`](../../../../OSS/vllm/tests/standalone_tests/python_only_compile.sh#L75) | Regression/integration test surface: get_rocm_version. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `get_rocm_version` (L75). |
| [`tests/standalone_tests/pytorch_nightly_dependency.sh#L1`](../../../../OSS/vllm/tests/standalone_tests/pytorch_nightly_dependency.sh#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/standalone_tests/test_precompiled_wheel.py#L46`](../../../../OSS/vllm/tests/standalone_tests/test_precompiled_wheel.py#L46) | Regression/integration test surface: TestPublishedWheelSearch, setUp, git, commit, search. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `TestPublishedWheelSearch` (L46), `setUp` (L49), `git` (L58), `commit` (L62), `search` (L70), `fetch` (L71), `test_published_base_is_used_despite_local_native_edits` (L79), `test_publication_lag_uses_nearest_published_ancestor` (L86). |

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
