# Diffusion tests: unit/residency

**Scope:** python/sglang/multimodal_gen/test/unit/residency · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Diffusion tests state runtime, API and model-family behavior; pair fixtures/assertions with the runtime contract and record device/model prerequisites.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/multimodal_gen/test/unit/test_auto_residency.py :L54-L78](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_auto_residency.py#L54-L78) | .py | doc: Unit tests for warmup-calibrated auto residency adjustment. defines: _record, TestEstimateDefaultWorkloadPeak, _candidate, _report, TestResolveMeasuredDefaultWorkload, TestPlanAutoResi… |
| [python/sglang/multimodal_gen/test/unit/test_pipeline_residency_manager_install.py :L13-L37](../../../../OSS/sglang/python/sglang/multimodal_gen/test/unit/test_pipeline_residency_manager_install.py#L13-L37) | .py | defines: _ConcreteComposedPipeline, _ConcretePipelineExecutor, _RecordingExecutor, _make_req, _make_server_args, TestPipelineResidencyManagerInstall |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
