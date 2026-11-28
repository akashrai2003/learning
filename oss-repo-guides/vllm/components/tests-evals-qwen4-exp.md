# Tests / Evals / Qwen4 Exp

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 9

## Component responsibility

This guide groups the tracked files owned by `tests/evals/qwen4_exp` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/evals/qwen4_exp/README.md#L1`](../../../../OSS/vllm/tests/evals/qwen4_exp/README.md#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/qwen4_exp/__init__.py#L1`](../../../../OSS/vllm/tests/evals/qwen4_exp/__init__.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/qwen4_exp/configs/Qwen3.8-Flash-Next-FP8-rocm.yaml#L1`](../../../../OSS/vllm/tests/evals/qwen4_exp/configs/Qwen3.8-Flash-Next-FP8-rocm.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/qwen4_exp/configs/Qwen3.8-Flash-Next-FP8.yaml#L1`](../../../../OSS/vllm/tests/evals/qwen4_exp/configs/Qwen3.8-Flash-Next-FP8.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/qwen4_exp/configs/models-b200.txt#L1`](../../../../OSS/vllm/tests/evals/qwen4_exp/configs/models-b200.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/qwen4_exp/configs/models-h200.txt#L1`](../../../../OSS/vllm/tests/evals/qwen4_exp/configs/models-h200.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/qwen4_exp/configs/models-rocm.txt#L1`](../../../../OSS/vllm/tests/evals/qwen4_exp/configs/models-rocm.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/qwen4_exp/conftest.py#L7`](../../../../OSS/vllm/tests/evals/qwen4_exp/conftest.py#L7) | Regression/integration test surface: pytest_addoption, pytest_generate_tests. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `pytest_addoption` (L7), `pytest_generate_tests` (L15). |
| [`tests/evals/qwen4_exp/test_accuracy.py#L14`](../../../../OSS/vllm/tests/evals/qwen4_exp/test_accuracy.py#L14) | Regression/integration test surface: run_evalscope, test_qwen4_exp_accuracy. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `run_evalscope` (L14), `test_qwen4_exp_accuracy` (L37). |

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

**Coverage ledger:** 9 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
