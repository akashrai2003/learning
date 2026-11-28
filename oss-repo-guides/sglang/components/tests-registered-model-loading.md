# Registered tests: model loading

**Scope:** test/registered/model_loading · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/model_loading/test_cpu_offloader.py :L32-L56](../../../../OSS/sglang/test/registered/model_loading/test_cpu_offloader.py#L32-L56) | .py | doc: CPU offload must preserve device buffers, cached views, and eager indexers. defines: CachedConvolution, TestCpuOffloader |
| [test/registered/model_loading/test_external_models.py :L17-L37](../../../../OSS/sglang/test/registered/model_loading/test_external_models.py#L17-L37) | .py | defines: TestExternalModels |
| [test/registered/model_loading/test_instanttensor_loader.py :L17-L41](../../../../OSS/sglang/test/registered/model_loading/test_instanttensor_loader.py#L17-L41) | .py | defines: TestInstantTensorLoader |
| [test/registered/model_loading/test_load_weights_from_remote_instance.py :L48-L72](../../../../OSS/sglang/test/registered/model_loading/test_load_weights_from_remote_instance.py#L48-L72) | .py | doc: Test loading weights from remote instance. defines: verify_params_close, init_process, init_process_seed, init_process_dst, _run_load_weights_from_remote_instance, TestLoadWeightsFromR… |
| [test/registered/model_loading/test_load_weights_from_remote_instance_npu.py :L52-L76](../../../../OSS/sglang/test/registered/model_loading/test_load_weights_from_remote_instance_npu.py#L52-L76) | .py | doc: Test loading weights from remote instance. defines: verify_params_close, init_process, init_process_seed, init_process_dst, _run_load_weights_from_remote_instance, TestLoadWeightsFromR… |
| [test/registered/model_loading/test_prefetch_checkpoints_multi_gpu.py :L17-L41](../../../../OSS/sglang/test/registered/model_loading/test_prefetch_checkpoints_multi_gpu.py#L17-L41) | .py | defines: TestPrefetchCheckpointsMultiGPU |
| [test/registered/model_loading/test_runai_model_loader.py :L20-L44](../../../../OSS/sglang/test/registered/model_loading/test_runai_model_loader.py#L20-L44) | .py | defines: TestRunaiModelLoader |
| [test/registered/model_loading/test_startup_weight_load.py :L15-L39](../../../../OSS/sglang/test/registered/model_loading/test_startup_weight_load.py#L15-L39) | .py | doc: End-to-end parity test for post-capture startup weight loading. defines: TestStartupWeightLoad |
| [test/registered/model_loading/test_utils_update_weights.py :L22-L46](../../../../OSS/sglang/test/registered/model_loading/test_utils_update_weights.py#L22-L46) | .py | defines: AsyncEngine, is_distributed_available, setup_single_process_distributed, TestUtilsUpdateWeights |
| [test/registered/model_loading/test_weight_cache_daemon.py :L62-L86](../../../../OSS/sglang/test/registered/model_loading/test_weight_cache_daemon.py#L62-L86) | .py | defines: _gpu_uuids, _config_key, _greedy_completions, _read_logs, _daemon_pid, _open_fd_count, _wait_for_log_count, _still_running … |
| [test/registered/model_loading/test_weight_loader_v2_e2e.py :L32-L56](../../../../OSS/sglang/test/registered/model_loading/test_weight_loader_v2_e2e.py#L32-L56) | .py | defines: TestWeightLoaderV2E2E |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
