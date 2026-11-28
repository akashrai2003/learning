# Diffusion tests: unit/worker

**Scope:** python/sglang/multimodal_gen/test/unit/worker · **Tracked files:** 3 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_gpu_worker_cpu_threads.py :L26-L50](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_gpu_worker_cpu_threads.py#L26-L50) | .py | doc: Contracts for per-worker host CPU setup: intra-op threads and NUMA binding. defines: TestRequestGarbageCollection, TestWorkerStartup, TestWorkerCpuIntraOpThreads, TestWorkerNumaBinding |
| [python/sglang/multimodal_gen/test/unit/test_worker_bootstrap.py :L46-L70](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_worker_bootstrap.py#L46-L70) | .py | defines: _install_fake_plugin_dist, _check_cli_import_order, _check_http_server_import_order, _check_tqdm_lock, TestTqdmThreadLock, TestBootstrapImportBoundary, TestSpawnedWorkerReceivesPlu… |
| [python/sglang/multimodal_gen/test/unit/test_worker_config_serialization.py :L12-L25](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_worker_config_serialization.py#L12-L25) | .py | defines: _ConfigTensor, test_config_pickler_preserves_cpu_tensor_types |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
