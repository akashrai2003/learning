# JIT kernels: csrc/muse spark

**Scope:** python/sglang/kernels/jit/csrc/muse_spark · **Tracked files:** 6 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 6 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/muse_spark/all_gather.cuh :L32-L56](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/muse_spark/all_gather.cuh#L32-L56) | .cuh | Native symbols: Params, MuseSparkAllGather, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/muse_spark/all_gather_norm_residual.cuh :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/muse_spark/all_gather_norm_residual.cuh#L16-L40) | .cuh | Native symbols: Params, MuseSparkAllGatherNormResidual, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/muse_spark/norm_fp4_quant.cuh :L36-L60](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/muse_spark/norm_fp4_quant.cuh#L36-L60) | .cuh | Native symbols: NormFp4QuantParams, MuseSparkNormFp4Quant, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/muse_spark/norm_gate.cuh :L32-L56](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/muse_spark/norm_gate.cuh#L32-L56) | .cuh | Native symbols: NormGateParams, NormGateTrait, NormGateConfig, NormGateKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/muse_spark/norm_residual.cuh :L32-L56](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/muse_spark/norm_residual.cuh#L32-L56) | .cuh | Native symbols: NormResidualParams, ReductionStorage4, MuseSparkNormResidual, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/muse_spark/row_sum.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/muse_spark/row_sum.cuh#L22-L46) | .cuh | Native symbols: RowSumParams, muse_spark_row_sum |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
