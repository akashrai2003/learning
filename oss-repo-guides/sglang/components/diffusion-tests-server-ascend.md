# Diffusion tests: server/ascend

**Scope:** python/sglang/multimodal_gen/test/server/ascend · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/server/ascend/conftest.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/ascend/conftest.py#L31-L55) | .py | doc: Ascend NPU fixtures for performance validation and model page cache. defines: _disable_load_latency_validation, _read_cgroup_memory_current, _collect_case_weight_paths, _evict_dir_page… |
| [python/sglang/multimodal_gen/test/server/ascend/perf_baselines_npu.json :L1-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/ascend/perf_baselines_npu.json#L1-L25) | .json | JSON keys: metadata, scenarios |
| [python/sglang/multimodal_gen/test/server/ascend/test_glm_image_distributed.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/ascend/test_glm_image_distributed.py#L31-L55) | .py | doc: NPU smoke test for the GLM-Image external-AR distributed topology. defines: _kill_process_tree, _tail_log, _wait_for_log, _GlmDistributedCluster, TestGlmImageDistributedNpu |
| [python/sglang/multimodal_gen/test/server/ascend/test_server_1_npu.py :L15-L18](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/ascend/test_server_1_npu.py#L15-L18) | .py | doc: Config-driven diffusion performance test with pytest parametrization. defines: TestDiffusionServerOneNpu |
| [python/sglang/multimodal_gen/test/server/ascend/test_server_2_npu.py :L15-L18](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/ascend/test_server_2_npu.py#L15-L18) | .py | doc: Config-driven diffusion performance test with pytest parametrization. defines: TestDiffusionServerTwoNpu |
| [python/sglang/multimodal_gen/test/server/ascend/testcase_configs_npu.py :L15-L39](../../../../OSS/sglang/python/sglang/multimodal_gen/test/server/ascend/testcase_configs_npu.py#L15-L39) | .py | defines: use_modelscope |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
