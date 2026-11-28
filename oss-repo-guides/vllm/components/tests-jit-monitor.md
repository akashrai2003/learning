# Tests / Jit Monitor

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 7

## Component responsibility

This guide groups the tracked files owned by `tests/jit_monitor` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`tests/jit_monitor/__init__.py`](../../../../OSS/vllm/tests/jit_monitor/__init__.py) | Regression/integration test surface. Read each assertion with the fixture and the production behavior it protects. |
| [`tests/jit_monitor/conftest.py#L10`](../../../../OSS/vllm/tests/jit_monitor/conftest.py#L10) | Regression/integration test surface: _reset_monitor, reset. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_reset_monitor` (L10), `reset` (L17). |
| [`tests/jit_monitor/test_flydsl_contract.py#L17`](../../../../OSS/vllm/tests/jit_monitor/test_flydsl_contract.py#L17) | Regression/integration test surface: test_kernel_name_inference_still_selects_gpu_func_symbols. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `test_kernel_name_inference_still_selects_gpu_func_symbols` (L17). |
| [`tests/jit_monitor/test_hooks.py#L26`](../../../../OSS/vllm/tests/jit_monitor/test_hooks.py#L26) | Regression/integration test surface: _make_fake_knobs, _fake_cute_import_modules, _fake_cute_compile, _fake_tilelang_import_modules, FakeJITKernel. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_make_fake_knobs` (L26), `_fake_cute_import_modules` (L33), `_fake_cute_compile` (L46), `_fake_tilelang_import_modules` (L50), `FakeJITKernel` (L53), `__init__` (L54), `FakeJITImpl` (L57), `__init__` (L58). |
| [`tests/jit_monitor/test_hooks_gpu.py#L35`](../../../../OSS/vllm/tests/jit_monitor/test_hooks_gpu.py#L35) | Regression/integration test surface: _add_kernel, _run_add_kernel, test_no_warning_on_cached_shape, test_warning_on_new_constexpr, test_verbose_warning_on_each_new_pointer_alignment. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_add_kernel` (L35), `_run_add_kernel` (L44), `test_no_warning_on_cached_shape` (L54), `test_warning_on_new_constexpr` (L63), `test_verbose_warning_on_each_new_pointer_alignment` (L75). |
| [`tests/jit_monitor/test_no_runtime_jit.py#L28`](../../../../OSS/vllm/tests/jit_monitor/test_no_runtime_jit.py#L28) | Regression/integration test surface: JitModel, _run_shape_battery, can_run_without_jit, test_no_runtime_jit. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `JitModel` (L28), `_run_shape_battery` (L46), `can_run_without_jit` (L89), `test_no_runtime_jit` (L129). |
| [`tests/jit_monitor/test_no_runtime_jit_rocm.py#L17`](../../../../OSS/vllm/tests/jit_monitor/test_no_runtime_jit_rocm.py#L17) | Regression/integration test surface: _worker_monitor_state, _run_rocm_shape_battery, test_v2_sampler_warmup_rocm. Read each assertion with the fixture and the production behavior it protects. **Symbols:** `_worker_monitor_state` (L17), `_run_rocm_shape_battery` (L27), `test_v2_sampler_warmup_rocm` (L47). |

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
