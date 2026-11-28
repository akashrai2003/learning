# Registered tests: kernels/benchmark/gemm

**Scope:** test/registered/kernels/benchmark/gemm · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/gemm/bench_bf16xfp32_router_gemm.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/benchmark/gemm/bench_bf16xfp32_router_gemm.py#L38-L62) | .py | doc: Benchmark for the HPC-Ops bf16xfp32 router GEMM (HPC-Ops vs cublas fp32). defines: _cublas_fp32, _hpc, benchmark |
| [test/registered/kernels/benchmark/gemm/bench_convrot_int8.py :L32-L56](../../../../OSS/sglang/test/registered/kernels/benchmark/gemm/bench_convrot_int8.py#L32-L56) | .py | doc: ConvRot INT8 linear (rotate + quant + GEMM, and GEMM alone) vs torch BF16 addmm. defines: _fused, _prequant, _torch_bf16, benchmark |
| [test/registered/kernels/benchmark/gemm/bench_cutedsl_dual_gemm.py :L43-L67](../../../../OSS/sglang/test/registered/kernels/benchmark/gemm/bench_cutedsl_dual_gemm.py#L43-L67) | .py | doc: Benchmark CuTe DSL dual GEMM against SGLang's production operator chains. defines: _sglang_dual_gemm, benchmark_fp8, _sglang_float_dual_gemm, benchmark_fp16 |
| [test/registered/kernels/benchmark/gemm/bench_dsv3_fused_a_gemm.py :L38-L62](../../../../OSS/sglang/test/registered/kernels/benchmark/gemm/bench_dsv3_fused_a_gemm.py#L38-L62) | .py | doc: Benchmark for DeepSeek V3 fused QKV-A GEMM: CuTe DSL vs CUDA JIT vs torch. defines: _median_us, _bench, benchmark |
| [test/registered/kernels/benchmark/gemm/bench_fp8_blockwise_gemm.py :L27-L51](../../../../OSS/sglang/test/registered/kernels/benchmark/gemm/bench_fp8_blockwise_gemm.py#L27-L51) | .py | defines: _make_inputs, _torch_ref, benchmark |
| [test/registered/kernels/benchmark/gemm/bench_kda_fp8_skinny_gemm.py :L26-L50](../../../../OSS/sglang/test/registered/kernels/benchmark/gemm/bench_kda_fp8_skinny_gemm.py#L26-L50) | .py | doc: Cross-model benchmark for the KDA SM120 FP8 skinny GEMM. defines: _make_inputs, _torch_impl, _kda_impl, _flashinfer_impl, _native_gemv_impl, benchmark, benchmark_m1_native |
| [test/registered/kernels/benchmark/gemm/bench_tiny_gemm.py :L28-L52](../../../../OSS/sglang/test/registered/kernels/benchmark/gemm/bench_tiny_gemm.py#L28-L52) | .py | doc: Benchmark for the tiny GEMM: both JIT templates (SIMT / MMA), the dispatched defines: _torch, _jit, _supported, _template, _build_all, benchmark |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
