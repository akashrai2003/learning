# Diffusion tests: runner

**Scope:** python/sglang/multimodal_gen/test/runner · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/runner/PERFORMANCE.md :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/runner/PERFORMANCE.md#L1-L25) | .md | Headings: CI performance guards and baselines; Metric and failure contracts; B200 runner baselines; Cirrascale historical CI reference; Cirrascale 1-4567 historical CI references |
| [python/sglang/multimodal_gen/test/runner/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/multimodal_gen/test/runner/__init__.py#L1-L1) | .py | doc: Shared helpers for multimodal_gen test runners. |
| [python/sglang/multimodal_gen/test/runner/diffusion_suite_runner.py :L71-L95](../../../../OSS/sglang/python/sglang/multimodal_gen/test/runner/diffusion_suite_runner.py#L71-L95) | .py | doc: Internal diffusion-suite adapter used by ``test/run_suite.py`` bridges. defines: PartitionAssignment, get_case_est_time, get_standalone_file_est_time, get_suite_files_rel, _normalize_s… |
| [python/sglang/multimodal_gen/test/runner/pytest_runner.py :L14-L38](../../../../OSS/sglang/python/sglang/multimodal_gen/test/runner/pytest_runner.py#L14-L38) | .py | defines: collect_test_items, parse_junit_xml_for_executed_cases, parse_junit_xml_for_case_results, _run_pytest_attempt, _estimate_failed_test_time, _extract_collection_line, _extract_short_… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
