# Registered tests: unit/model executor/runner backend

**Scope:** test/registered/unit/model_executor/runner_backend · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/model_executor/runner_backend/test_backend_resolution.py :L23-L47](../../../../OSS/sglang/test/registered/unit/model_executor/runner_backend/test_backend_resolution.py#L23-L47) | .py | doc: CPU-only tests for decode and prefill graph backend resolution. defines: _make_graph_runner, _make_exec_config, _make_platform, _OutOfTreePlatformWithoutFullGraphBackend, _FakeBreakabl… |
| [test/registered/unit/model_executor/runner_backend/test_cuda_graph_dedup.py :L16-L40](../../../../OSS/sglang/test/registered/unit/model_executor/runner_backend/test_cuda_graph_dedup.py#L16-L40) | .py | doc: CUDA graph executable reuse across capture sizes and rejected updates. defines: TestCudaGraphDedup |
| [test/registered/unit/model_executor/runner_backend/test_full_cuda_graph_backend.py :L48-L72](../../../../OSS/sglang/test/registered/unit/model_executor/runner_backend/test_full_cuda_graph_backend.py#L48-L72) | .py | doc: Unit tests for ``FullCudaGraphBackend.capture_one`` profiling hooks — CPU-only. defines: _FakeGraphCtx, _make_backend, _make_runner, TestCaptureOneNoProfiling, TestCaptureOneWithProfil… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
