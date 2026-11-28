# Tests / Evals / Gpt Oss

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 27

## Component responsibility

This guide groups the tracked files owned by `tests/evals/gpt_oss` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/evals/gpt_oss/README.md#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/README.md#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/__init__.py#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/__init__.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-baseline.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-baseline.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-flashinfer-mxfp4-bf16-cutlass.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-flashinfer-mxfp4-bf16-cutlass.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-flashinfer-mxfp4-bf16-trtllm.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-flashinfer-mxfp4-bf16-trtllm.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-flashinfer-mxfp4-mxfp8-cutlass.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-flashinfer-mxfp4-mxfp8-cutlass.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-humming-mxfp4-mxfp8.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-humming-mxfp4-mxfp8.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-marlin.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-marlin.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-baseline.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-baseline.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-quark-mxfp4-bf16-aiter.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-quark-mxfp4-bf16-aiter.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-quark-mxfp4-bf16-triton.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-quark-mxfp4-bf16-triton.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-quark-mxfp4-fp8-triton.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-rocm-quark-mxfp4-fp8-triton.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-sm100-fi-mxfp4-mxfp8-trtllm-deepep-v2.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-sm100-fi-mxfp4-mxfp8-trtllm-deepep-v2.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-sm100-fi-mxfp4-mxfp8-trtllm.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-sm100-fi-mxfp4-mxfp8-trtllm.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-sm120.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-sm120.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-xpu-baseline.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-xpu-baseline.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/gpt-oss-20b-xpu-triton-attn.yaml#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/gpt-oss-20b-xpu-triton-attn.yaml#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/models-b200-deepep-v2.txt#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/models-b200-deepep-v2.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/models-b200.txt#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/models-b200.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/models-gfx942.txt#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/models-gfx942.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/models-gfx950.txt#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/models-gfx950.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/models-h100.txt#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/models-h100.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/models-spark.txt#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/models-spark.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/configs/models-xpu.txt#L1`](../../../../OSS/vllm/tests/evals/gpt_oss/configs/models-xpu.txt#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/evals/gpt_oss/conftest.py#L8`](../../../../OSS/vllm/tests/evals/gpt_oss/conftest.py#L8) | Regression/integration test surface: pytest_addoption, pytest_generate_tests. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `pytest_addoption` (L8), `pytest_generate_tests` (L17). |
| [`tests/evals/gpt_oss/run_gpqa_eval.py#L11`](../../../../OSS/vllm/tests/evals/gpt_oss/run_gpqa_eval.py#L11) | Regression/integration test surface: main. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `main` (L11). |
| [`tests/evals/gpt_oss/test_gpqa_correctness.py#L40`](../../../../OSS/vllm/tests/evals/gpt_oss/test_gpqa_correctness.py#L40) | Regression/integration test surface: ensure_tiktoken_files, run_gpqa_eval, test_gpqa_correctness. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `ensure_tiktoken_files` (L40), `run_gpqa_eval` (L54), `test_gpqa_correctness` (L111). |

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

**Coverage ledger:** 27 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
