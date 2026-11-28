# Registered tests: unit/npu/quantization

**Scope:** test/registered/unit/npu/quantization · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/npu/quantization/test_fp4_moe_methods.py :L42-L66](../../../../OSS/sglang/test/registered/unit/npu/quantization/test_fp4_moe_methods.py#L42-L66) | .py | defines: _make_fp4_method, TestFP4MethodGate, TestNPUSwigluMxfp8Quant, TestReshapeMxfp4ScaleForNpu, TestPrepareW4A8MxfpWeight, TestMxfp4ScaleWeightLoader, TestPairPackMxfpActScale, _LowLate… |
| [test/registered/unit/npu/quantization/test_npu_mxfp8_linear.py :L22-L46](../../../../OSS/sglang/test/registered/unit/npu/quantization/test_npu_mxfp8_linear.py#L22-L46) | .py | defines: TestNPUW8A8BlockFP8Linear |
| [test/registered/unit/npu/quantization/test_online_mxfp4_loading.py :L27-L51](../../../../OSS/sglang/test/registered/unit/npu/quantization/test_online_mxfp4_loading.py#L27-L51) | .py | doc: CPU lifecycle tests using native Linear/MoE shard loaders and mocked conversion. defines: TestOnlineMXFP4Loading |
| [test/registered/unit/npu/quantization/test_w4a8_int8_moe_bias.py :L20-L44](../../../../OSS/sglang/test/registered/unit/npu/quantization/test_w4a8_int8_moe_bias.py#L20-L44) | .py | doc: Regression tests for W4A8 down-projection compensation under MoE TP. defines: TestW4A8Int8MoEBias |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
