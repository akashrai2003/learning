# Tests / Cuda

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `tests/cuda` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/cuda/scripts/check_device_count_respects_env.py#L1`](../../../../OSS/vllm/tests/cuda/scripts/check_device_count_respects_env.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/cuda/scripts/check_platform_no_cuda_init.py#L1`](../../../../OSS/vllm/tests/cuda/scripts/check_platform_no_cuda_init.py#L1) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/cuda/test_cuda_compatibility_path.py#L23`](../../../../OSS/vllm/tests/cuda/test_cuda_compatibility_path.py#L23) | Regression/integration test surface: TestCudaCompatibilityEnvParsing, test_disabled_by_default, test_disabled_values, test_enabled_values_with_valid_path, TestCudaCompatibilityPathDetection. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `TestCudaCompatibilityEnvParsing` (L23), `test_disabled_by_default` (L26), `test_disabled_values` (L37), `test_enabled_values_with_valid_path` (L47), `TestCudaCompatibilityPathDetection` (L59), `test_custom_path_override` (L62), `test_conda_prefix_fallback` (L73), `test_no_valid_path_does_nothing` (L86). |
| [`tests/cuda/test_cuda_context.py#L13`](../../../../OSS/vllm/tests/cuda/test_cuda_context.py#L13) | Regression/integration test surface: check_cuda_context, run_cuda_test_in_thread, TestSetCudaContext, test_set_cuda_context_parametrized, test_set_cuda_context_invalid_device_type. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `check_cuda_context` (L13), `run_cuda_test_in_thread` (L24), `TestSetCudaContext` (L53), `test_set_cuda_context_parametrized` (L66), `test_set_cuda_context_invalid_device_type` (L78), `test_get_device_capability_uses_visible_device_ordinal` (L84), `record_handle` (L90), `_stub_nvml` (L122). |
| [`tests/cuda/test_platform_no_cuda_init.py#L20`](../../../../OSS/vllm/tests/cuda/test_platform_no_cuda_init.py#L20) | Regression/integration test surface: run_script, test_platform_import_does_not_init_cuda, test_device_count_respects_env_after_platform_import. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `run_script` (L20), `test_platform_import_does_not_init_cuda` (L30), `test_device_count_respects_env_after_platform_import` (L37). |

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

**Coverage ledger:** 5 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
