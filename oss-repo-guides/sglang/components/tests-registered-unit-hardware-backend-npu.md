# Registered tests: unit/hardware backend/npu

**Scope:** test/registered/unit/hardware_backend/npu · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/hardware_backend/npu/test_kimi_k31_prefill_cp.py :L29-L53](../../../../OSS/sglang/test/registered/unit/hardware_backend/npu/test_kimi_k31_prefill_cp.py#L29-L53) | .py | doc: CPU regressions for Kimi K3.1's Ascend sparse-attention PCP integration. defines: _Projection, TestKimiK31PrefillCP |
| [test/registered/unit/hardware_backend/npu/test_linear_method_shapes.py :L24-L48](../../../../OSS/sglang/test/registered/unit/hardware_backend/npu/test_linear_method_shapes.py#L24-L48) | .py | doc: Check W8A8 tensor layout handling; replace only the device operators. defines: TestNpuLinearShapes |
| [test/registered/unit/hardware_backend/npu/test_npugraph_ex_backend.py :L17-L41](../../../../OSS/sglang/test/registered/unit/hardware_backend/npu/test_npugraph_ex_backend.py#L17-L41) | .py | doc: Backend configuration contracts; no NPU device is required. defines: TestNpugraphExBackend |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
