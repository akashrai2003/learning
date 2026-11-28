# Registered tests: unit/npu/graph runner

**Scope:** test/registered/unit/npu/graph_runner · **Tracked files:** 5 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/npu/graph_runner/test_breakable_npu_graph_backend.py :L31-L55](../../../../OSS/sglang/test/registered/unit/npu/graph_runner/test_breakable_npu_graph_backend.py#L31-L55) | .py | doc: CPU unit tests for the breakable NPU graph backend's Python wiring. defines: _make_runner, _flags, TestBreakableNPUGraphBackend, TestDeviceGraphCls, _make_fake_device_module, _make_fak… |
| [test/registered/unit/npu/graph_runner/test_dsv4_prefill_graph_metadata.py :L24-L48](../../../../OSS/sglang/test/registered/unit/npu/graph_runner/test_dsv4_prefill_graph_metadata.py#L24-L48) | .py | doc: CPU tests for the DSV4 prefill graph metadata contract. defines: _kernel_metadata, _state_table, _backend, _seed, _live_batch, TestDsv4PrefillGraphMetadata |
| [test/registered/unit/npu/graph_runner/test_npu_cudagraph_backend.py :L21-L45](../../../../OSS/sglang/test/registered/unit/npu/graph_runner/test_npu_cudagraph_backend.py#L21-L45) | .py | doc: CPU unit tests for the NPU CUDA-graph backend's Python orchestration. defines: _device_module_stub, _make_backend, _make_eagle_draft_runner, _make_decode_runner, TestNPUCudaGraphBackend |
| [test/registered/unit/npu/graph_runner/test_npu_graph_capture.py :L18-L40](../../../../OSS/sglang/test/registered/unit/npu/graph_runner/test_npu_graph_capture.py#L18-L40) | .py | doc: Minimal real-device capture/replay coverage for ``torch.npu.NPUGraph``. defines: TestNPUGraphCapture |
| [test/registered/unit/npu/graph_runner/test_npu_graph_runner.py :L17-L41](../../../../OSS/sglang/test/registered/unit/npu/graph_runner/test_npu_graph_runner.py#L17-L41) | .py | doc: CPU regression coverage for NPU backend policies used by the common runner. defines: make_backend, test_cpu_lengths_are_padded_without_reading_device_lengths, test_verify_cpu_lengths_i… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
