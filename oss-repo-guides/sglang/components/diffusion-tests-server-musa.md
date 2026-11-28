# Diffusion tests: server/musa

**Scope:** python/sglang/multimodal_gen/test/server/musa · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/server/musa/perf_baselines_musa.json :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/musa/perf_baselines_musa.json#L1-L25) | .json | JSON keys: metadata, scenarios |
| [python/sglang/multimodal_gen/test/server/musa/run_suite.py :L40-L64](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/musa/run_suite.py#L40-L64) | .py | doc: Test runner for multimodal_gen MUSA suites that manages partitioned execution. defines: parse_args, _resolve_suite_files, main |
| [python/sglang/multimodal_gen/test/server/musa/test_server_1_gpu_musa.py :L19-L22](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/musa/test_server_1_gpu_musa.py#L19-L22) | .py | doc: MUSA-specific 1-GPU diffusion performance tests. defines: TestDiffusionServerOneGpuMusa |
| [python/sglang/multimodal_gen/test/server/musa/test_server_1_gpu_musa_nightly.py :L19-L22](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/musa/test_server_1_gpu_musa_nightly.py#L19-L22) | .py | doc: MUSA-specific 1-GPU diffusion performance tests for nightly suite. defines: TestDiffusionServerOneGpuMusaNightly |
| [python/sglang/multimodal_gen/test/server/musa/test_server_2_gpu_musa.py :L19-L22](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/musa/test_server_2_gpu_musa.py#L19-L22) | .py | doc: MUSA-specific 2-GPU diffusion performance tests. defines: TestDiffusionServerTwoGpuMusa |
| [python/sglang/multimodal_gen/test/server/musa/testcase_configs_musa.py :L21-L45](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/musa/testcase_configs_musa.py#L21-L45) | .py | defines: hf_cached_model |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
