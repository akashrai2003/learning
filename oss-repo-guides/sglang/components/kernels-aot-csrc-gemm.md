# AOT kernels: csrc/gemm

**Scope:** python/sglang/kernels/aot/csrc/gemm · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/gemm/fp8_gemm_kernel.cu :L64-L88](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/gemm/fp8_gemm_kernel.cu#L64-L88) | .cu | Native symbols: DeviceGemmFp8RowwiseSm89, DeviceGemmFp8RowwiseSm100, DeviceGemmFp8RowwiseSm120, launch_sm89_fp8_scaled_mm, sm89_fp8_dispatch_bias, sm89_fp8_dispatch_shape, launch_sm100_fp8_… |
| [python/sglang/kernels/aot/csrc/gemm/int8_gemm_kernel.cu :L44-L68](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/gemm/int8_gemm_kernel.cu#L44-L68) | .cu | Native symbols: cutlass_int8_scaled_mm, sm75_dispatch_shape, sm80_dispatch_shape, sm89_dispatch_shape, cutlass_int8_scaled_mm_sm90, sm90_dispatch_bias, sm90_dispatch_shape, int8_scaled_mm |
| [python/sglang/kernels/aot/csrc/gemm/math.hpp :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/gemm/math.hpp#L1-L25) | .hpp | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/aot/csrc/gemm/per_token_group_quant_8bit.cu :L8-L32](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/gemm/per_token_group_quant_8bit.cu#L8-L32) | .cu | Native symbols: GroupReduceMax, per_token_group_quant_8bit_kernel, sgl_per_token_group_quant_8bit |
| [python/sglang/kernels/aot/csrc/gemm/per_token_group_quant_8bit_v2.cu :L10-L34](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/gemm/per_token_group_quant_8bit_v2.cu#L10-L34) | .cu | Native symbols: DtypeInfo, NaiveScheduler, MaskedLayoutScheduler, GroupReduceMax, silu, fmul2_rn, st_global, ld_global_nc |
| [python/sglang/kernels/aot/csrc/gemm/per_token_quant_fp8.cu :L18-L42](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/gemm/per_token_quant_fp8.cu#L18-L42) | .cu | Native symbols: per_token_quant_fp8_kernel, per_token_quant_fp8_small_batch_kernel, sgl_per_token_quant_fp8 |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
