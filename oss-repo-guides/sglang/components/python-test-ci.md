# Python package: test/ci

**Scope:** python/sglang/test/ci · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/test/ci/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/test/ci/__init__.py#L1-L1) | .py | doc: CI utilities for SGLang test infrastructure. |
| [python/sglang/test/ci/ci_register.py :L41-L65](../../../../OSS/sglang/python/sglang/test/ci/ci_register.py#L41-L65) | .py | defines: HWBackend, CIRegistry, register_cpu_ci, register_cuda_ci, register_amd_ci, register_npu_ci, register_xpu_ci, register_musa_ci … |
| [python/sglang/test/ci/ci_stress_utils.py :L15-L39](../../../../OSS/sglang/python/sglang/test/ci/ci_stress_utils.py#L15-L39) | .py | doc: Utilities for running stress tests with bench_serving. defines: StressTestRunner |
| [python/sglang/test/ci/ci_utils.py :L21-L45](../../../../OSS/sglang/python/sglang/test/ci/ci_utils.py#L21-L45) | .py | defines: TestFile, _ForkTestWorker, is_retriable_failure, run_with_timeout, write_github_step_summary, _repo_relative_path, derive_timeout_per_file, run_unittest_files |
| [python/sglang/test/ci/diffusion_suite_bridge.py :L8-L32](../../../../OSS/sglang/python/sglang/test/ci/diffusion_suite_bridge.py#L8-L32) | .py | doc: Bridge registered diffusion suites to their case-aware pytest adapter. defines: _enabled, run_diffusion_suite |
| [python/sglang/test/ci/fork_test_worker.py :L15-L39](../../../../OSS/sglang/python/sglang/test/ci/fork_test_worker.py#L15-L39) | .py | doc: Execute test files in isolated fork children of a preloaded interpreter. defines: _has_cuda_driver, _preload_common_modules, _normalize_exit_code, _run_file, _wait_status_to_returncode… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
