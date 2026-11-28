# Registered tests: kernels/benchmark/quantization

**Scope:** test/registered/kernels/benchmark/quantization · **Tracked files:** 8 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/quantization/bench_awq_dequantize.py :L43-L67](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_awq_dequantize.py#L43-L67) | .py | defines: benchmark |
| [test/registered/kernels/benchmark/quantization/bench_groupwise_int8_dequant.py :L12-L36](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_groupwise_int8_dequant.py#L12-L36) | .py | defines: _torch_dequant, benchmark |
| [test/registered/kernels/benchmark/quantization/bench_hadamard.py :L52-L76](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_hadamard.py#L52-L76) | .py | defines: torch_hadamard_transform, benchmark |
| [test/registered/kernels/benchmark/quantization/bench_per_tensor_quant_fp8.py :L35-L59](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_per_tensor_quant_fp8.py#L35-L59) | .py | defines: vllm_scaled_fp8_quant, sglang_scaled_fp8_quant, calculate_diff, benchmark |
| [test/registered/kernels/benchmark/quantization/bench_per_token_group_quant.py :L36-L60](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_per_token_group_quant.py#L36-L60) | .py | defines: _jit_v2, _current, benchmark, _dense_activation_quant, benchmark_dense, benchmark_fp32_pow2 |
| [test/registered/kernels/benchmark/quantization/bench_per_token_group_quant_8bit_v2.py :L25-L49](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_per_token_group_quant_8bit_v2.py#L25-L49) | .py | defines: _aot_v2, _jit_v2, benchmark |
| [test/registered/kernels/benchmark/quantization/bench_per_token_group_quant_masked.py :L34-L58](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_per_token_group_quant_masked.py#L34-L58) | .py | defines: _jit_v2, _current, benchmark |
| [test/registered/kernels/benchmark/quantization/bench_per_token_quant_fp8.py :L14-L38](../../../../OSS/sglang/test/registered/kernels/benchmark/quantization/bench_per_token_quant_fp8.py#L14-L38) | .py | defines: _jit_quant, benchmark |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
