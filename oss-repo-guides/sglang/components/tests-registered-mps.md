# Registered tests: mps

**Scope:** test/registered/mps · **Tracked files:** 3 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 3 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/mps/models_e2e/test_qwen3_torch_mps.py :L27-L51](../../../../OSS/sglang/test/registered/mps/models_e2e/test_qwen3_torch_mps.py#L27-L51) | .py | doc: End-to-end smoke test for the standard Torch ModelRunner on Apple MPS. defines: TestQwen3TorchMps |
| [test/registered/mps/models_e2e/test_unlimited_ocr_v2_torch_mps.py :L40-L64](../../../../OSS/sglang/test/registered/mps/models_e2e/test_unlimited_ocr_v2_torch_mps.py#L40-L64) | .py | doc: End-to-end Unlimited-OCR v2 (BF16) on the standard Torch ModelRunner on Apple MPS. defines: _page, TestUnlimitedOcrV2TorchMps |
| [test/registered/mps/unit/test_mps_runtime.py :L18-L42](../../../../OSS/sglang/test/registered/mps/unit/test_mps_runtime.py#L18-L42) | .py | doc: Tests for the standard Torch-owned MPS runtime contract. defines: TestMpsRuntime |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
