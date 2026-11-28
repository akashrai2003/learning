# Registered tests: kernels/benchmark/communication

**Scope:** test/registered/kernels/benchmark/communication · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/kernels/benchmark/communication/bench_custom_all_reduce.py :L54-L78](../../../../OSS/sglang/test/registered/kernels/benchmark/communication/bench_custom_all_reduce.py#L54-L78) | .py | defines: _init_cpu_group, _init_nccl_group, NCCLAllReduceBackend, JITAllReduceBackend, AOTAllReduceBackend, FlashInferAllReduceBackend, _init_nccl_backend, _init_jit_backend … |
| [test/registered/kernels/benchmark/communication/bench_gemma4_ar_fusion.py :L56-L80](../../../../OSS/sglang/test/registered/kernels/benchmark/communication/bench_gemma4_ar_fusion.py#L56-L80) | .py | doc: One Gemma-4 layer site, fused (NVLS all-reduce + norm -> residual add -> norm -> defines: _rotations, _init, _stock_all_reduce, _symm, _buffers, benchmark |
| [test/registered/kernels/benchmark/communication/bench_symm_mem_all_gather.py :L70-L94](../../../../OSS/sglang/test/registered/kernels/benchmark/communication/bench_symm_mem_all_gather.py#L70-L94) | .py | doc: Benchmark the symmetric-memory multimem all-gather vs NCCL. defines: _init_cpu_group, _init_nccl_group, _init_state, benchmark |
| [test/registered/kernels/benchmark/communication/bench_tp_qknorm.py :L67-L91](../../../../OSS/sglang/test/registered/kernels/benchmark/communication/bench_tp_qknorm.py#L67-L91) | .py | doc: Benchmark fused TP QKNorm (push-mode custom-AR + RMSNorm) vs the serial defines: _compile_one, _precompile_kernels, _init_cpu_group, _init_gpu_group, _init_fused_comm, _init_baseline_c… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
