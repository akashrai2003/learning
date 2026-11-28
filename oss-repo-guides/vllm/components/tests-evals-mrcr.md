# Tests / Evals / Mrcr

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `tests/evals/mrcr` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/evals/mrcr/README.md#L1`](../../../../OSS/vllm/tests/evals/mrcr/README.md#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/mrcr/__init__.py#L1`](../../../../OSS/vllm/tests/evals/mrcr/__init__.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/mrcr/configs/Qwen3.5-4B.yaml#L1`](../../../../OSS/vllm/tests/evals/mrcr/configs/Qwen3.5-4B.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/mrcr/configs/models-small.txt#L1`](../../../../OSS/vllm/tests/evals/mrcr/configs/models-small.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/mrcr/conftest.py#L7`](../../../../OSS/vllm/tests/evals/mrcr/conftest.py#L7) | Regression/integration test surface: pytest_addoption, pytest_generate_tests. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `pytest_addoption` (L7), `pytest_generate_tests` (L16). |
| [`tests/evals/mrcr/mrcr_eval.py#L40`](../../../../OSS/vllm/tests/evals/mrcr/mrcr_eval.py#L40) | Regression/integration test surface: _buffer_shuffle, random_indices, discover_server_model, count_chat_tokens, _load_mrcr_samples. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_buffer_shuffle` (L40), `random_indices` (L49), `discover_server_model` (L66), `count_chat_tokens` (L77), `_load_mrcr_samples` (L88), `score_mrcr` (L153), `_call_chat` (L161), `evaluate_mrcr` (L191). |
| [`tests/evals/mrcr/test_mrcr_correctness.py#L19`](../../../../OSS/vllm/tests/evals/mrcr/test_mrcr_correctness.py#L19) | Regression/integration test surface: _split_host_port, test_mrcr_correctness. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_split_host_port` (L19), `test_mrcr_correctness` (L29). |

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
