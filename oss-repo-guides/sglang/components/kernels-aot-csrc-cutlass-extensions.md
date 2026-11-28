# AOT kernels: csrc/cutlass extensions

**Scope:** python/sglang/kernels/aot/csrc/cutlass_extensions · **Tracked files:** 13 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 13 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/aot/csrc/cutlass_extensions/common.hpp :L14-L21](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/common.hpp#L14-L21) | .hpp | Native symbols: enable_sm90_or_later |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/detail/collective/mixed_input_utils.hpp :L29-L53](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L29-L53) | .hpp | Native symbols: MixedGroupedGemmInputUtils, EngineIn, LayoutIn, EngineOut, LayoutOut, EngineScale, LayoutScale |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_c3x.hpp :L70-L94](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/epilogue/broadcast_load_epilogue_c3x.hpp#L70-L94) | .hpp | Native symbols: CtaTileShapeMNK, Element, StrideMNL, Sm90RowOrScalarBroadcast, SharedStorage, Arguments, ConsumerStoreCallbacks, Sm90ColOrScalarBroadcast |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/epilogue/epilogue_per_row_per_col_scale.h :L30-L54](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/epilogue/epilogue_per_row_per_col_scale.h#L30-L54) | .h | Native symbols: EpilogueVisitorPerRowPerCol, Arguments, Params, SharedStorage, set_k_partition, set_batch_index, begin_epilogue, begin_step |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/epilogue/scaled_mm_epilogues_c3x.hpp :L23-L47](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/epilogue/scaled_mm_epilogues_c3x.hpp#L23-L47) | .hpp | Native symbols: identity, TrivialEpilogue, ScaledEpilogueBase, ScaledEpilogue, ScaledEpilogueBias, ScaledEpilogueColumnBias, ScaledEpilogueBiasAzp, ScaledEpilogueBiasAzpToken |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl :L1-L25](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/builders/sm90_gmma_builder_mixed_input.inl#L1-L25) | .inl | .inl file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/collective_builder_mixed_input.hpp :L27-L51](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/collective_builder_mixed_input.hpp#L27-L51) | .hpp | Native symbols: ArchTag, OpClass, ElementA, GmemLayoutA, ElementB, GmemLayoutB, ElementAccumulator, TileShape_MNK |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/collective_mma_array_mixed_input.hpp :L27-L51](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/collective_mma_array_mixed_input.hpp#L27-L51) | .hpp | Native symbols: DispatchPolicy, TileShape, ElementA, StrideA, ElementB, StrideB, TiledMma, GmemTiledCopyA |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp :L58-L82](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/collective/sm90_mma_array_tma_gmma_rs_warpspecialized_mixed_input_.hpp#L58-L82) | .hpp | Native symbols: ClusterShape, KernelSchedule_, TileShape_, ElementAOptionalTuple, StrideA_, ElementBOptionalTuple, StrideB_, TiledMma_ |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/cutlass_gemm_caller.cuh :L37-L61](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/cutlass_gemm_caller.cuh#L37-L61) | .cuh | Native symbols: cutlass_gemm_caller |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/fp8_gemm_sm90_dispatch.cuh :L20-L44](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/fp8_gemm_sm90_dispatch.cuh#L20-L44) | .cuh | Native symbols: cutlass_3x_gemm_sm90_fp8, GemmKernel, sm90_fp8_config_default, sm90_fp8_config_M128_largeN, sm90_fp8_config_M128_smallN, sm90_fp8_config_M64_smallN, sm90_fp8_config_M64_larg… |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/gemm_universal_base_compat.h :L42-L66](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/gemm_universal_base_compat.h#L42-L66) | .h | Native symbols: GemmUniversalBaseCompat |
| [python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/gemm_with_epilogue_visitor.h :L40-L64](../../../../OSS/sglang/python/sglang/kernels/aot/csrc/cutlass_extensions/gemm/gemm_with_epilogue_visitor.h#L40-L64) | .h | Native symbols: GemmWithEpilogueVisitor, Arguments, Params, run_kernel_, operator |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
