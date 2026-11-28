# Diffusion tests: unit/fixtures

**Scope:** python/sglang/multimodal_gen/test/unit/fixtures · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/fixtures/offline_script_facade_import.py :L1-L14](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/fixtures/offline_script_facade_import.py#L1-L14) | .py | doc: The supported offline-script layout: only the facade at module scope. |
| [python/sglang/multimodal_gen/test/unit/fixtures/offline_script_runner.py :L19-L43](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/fixtures/offline_script_runner.py#L19-L43) | .py | doc: Shared body of the offline-script fixtures in ``test_worker_bootstrap``. defines: run_offline_script, main |
| [python/sglang/multimodal_gen/test/unit/fixtures/offline_script_runtime_import.py :L1-L16](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/fixtures/offline_script_runtime_import.py#L1-L16) | .py | doc: An offline script that reaches past the facade at module scope. |
| [python/sglang/multimodal_gen/test/unit/fixtures/sgl_fake_plugin.py :L31-L55](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/fixtures/sgl_fake_plugin.py#L31-L55) | .py | doc: Fake out-of-tree platform package used by ``test_worker_bootstrap``. defines: FakePlatform, activate, replacement, register |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
