# AOT kernels: csrc/expert specialization

**Scope:** python/sglang/kernels/aot/csrc/expert_specialization · **Tracked files:** 10 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise.cu :L34-L58](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise.cu#L34-L58) | .cu | Native symbols: es_fp8_blockwise_scaled_grouped_mm |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise_functor.cuh :L14-L38](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise_functor.cuh#L14-L38) | .cuh | Native symbols: Fp8BlockwiseGroupedGemmOffsetFunctor, Fp8BlockwiseGroupedGemmSFLayoutFunctor, Fp8BlockwiseGroupedGemmProblemSizeFilterFunctor, groupedGemmPreComputeKernel |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise_launcher.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise_launcher.cuh#L19-L43) | .cuh | Native symbols: Fp8BlockwiseGroupedGemmSFLayoutFunctor, Fp8BlockwiseGroupedGemmOffsetFunctor, Fp8BlockwiseGroupedGemmProblemSizeFilterFunctor, es_sm90_fp8_blockwise_scaled_group_mm_pre_comp… |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise_traits.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_fp8_blockwise_traits.cuh#L29-L53) | .cuh | Native symbols: PerfConfigLowMH20, PerfConfigLowMHx00, PerfConfigMiddleMH20, PerfConfigMiddleMHx00, PerfConfigHighMH20, PerfConfigHighMHx00, ExpertSpecializationSm90FP8BlockwiseGroupedGemmT… |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled.cu :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled.cu#L4-L28) | .cu | Native symbols: es_sm100_mxfp8_blockscaled_grouped_mm |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_functor.cuh :L13-L37](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_functor.cuh#L13-L37) | .cuh | Native symbols: Sm100Mxfp8BlockScaledOffsetFunctor, Sm100Mxfp8BlockScaledLayoutFunctor, Sm100Mxfp8BlockScaledStrideFunctor, sm100Mxfp8BlockscaledGroupedGemmPreComputeKernel |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_group_quant.cu :L4-L28](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_group_quant.cu#L4-L28) | .cu | Native symbols: es_sm100_mxfp8_blockscaled_grouped_quant |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_group_quant.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_group_quant.cuh#L29-L53) | .cuh | Native symbols: mxfp8_group_quant, block_max, launch_es_sm100_mxfp8_blockscaled_grouped_quant |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_launcher.cuh :L17-L41](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_launcher.cuh#L17-L41) | .cuh | Native symbols: es_sm100_mxfp8_blockscaled_group_mm_pre_compute, es_sm100_mxfp8_blockscaled_group_mm, es_sm100_mxfp8_blockscaled_group_mm_dispatch_out_dtype |
| [python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_traits.cuh :L31-L55](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/expert_specialization/es_sm100_mxfp8_blockscaled_traits.cuh#L31-L55) | .cuh | Native symbols: MMA1SMConfig, ExpertSpecializationSm100MXFP8BlockscaledGroupedGemmTraits |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
