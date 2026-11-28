# JIT kernels: csrc/inkling

**Scope:** python/sglang/kernels/jit/csrc/inkling · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/inkling/causal_conv1d.cuh :L31-L55](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/causal_conv1d.cuh#L31-L55) | .cuh | Native symbols: CausalConv1dParams, CausalConv1dKernel, causal_conv1d_kernel |
| [python/sglang/kernels/jit/csrc/inkling/draft_extend_sconv.cuh :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/draft_extend_sconv.cuh#L25-L49) | .cuh | Native symbols: DraftExtendParams, DraftExtendSconvKernel, draft_extend_kernel |
| [python/sglang/kernels/jit/csrc/inkling/fused_decode_update.cuh :L28-L52](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/fused_decode_update.cuh#L28-L52) | .cuh | Native symbols: DecodeUpdateParams, FusedDecodeUpdateKernel, fused_decode_update_kernel |
| [python/sglang/kernels/jit/csrc/inkling/gather_scatter_sconv.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/gather_scatter_sconv.cuh#L19-L43) | .cuh | Native symbols: GatherScatterParams, GatherScatterSconvKernel, gather_scatter_kernel |
| [python/sglang/kernels/jit/csrc/inkling/inkling_all_reduce.cuh :L47-L71](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/inkling_all_reduce.cuh#L47-L71) | .cuh | Native symbols: InklingAllReduceTrait, add_vec_rn, fold_shared_local, rank_vec_slice, slice_setup, two_shot_reduce_local, __launch_bounds__, validate |
| [python/sglang/kernels/jit/csrc/inkling/inkling_ar_barrier.cuh :L42-L66](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/inkling_ar_barrier.cuh#L42-L66) | .cuh | Native symbols: grid_system_barrier, grid_local_sync, block_system_barrier |
| [python/sglang/kernels/jit/csrc/inkling/inkling_ar_fused_decode.cuh :L61-L85](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/inkling_ar_fused_decode.cuh#L61-L85) | .cuh | Native symbols: ArSconvNormParams, ArSconvNormVerifyParams, ArSconvNormKernel, ArSconvNormVerifyKernel, add_bf16x8_rn, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/inkling/inkling_ar_scattered_sconv.cuh :L65-L89](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/inkling_ar_scattered_sconv.cuh#L65-L89) | .cuh | Native symbols: ArScatteredSconvParams, ArScatteredSconvKernel, ColDecodeParams, ColDecodeKernel, ss_fused_norm_tail, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/inkling/inkling_attn_prologue_fused.cuh :L56-L80](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/inkling_attn_prologue_fused.cuh#L56-L80) | .cuh | Native symbols: AttnPrologueParams, AttnPrologueKernel, AttnPrologueDecodeParams, AttnPrologueDecodeKernel, AttnPrologueExtendParams, KvConvUpdateParams, AttnPrologueExtendKernel, head_rmsn… |
| [python/sglang/kernels/jit/csrc/inkling/inkling_rel_proj.cuh :L32-L56](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/inkling_rel_proj.cuh#L32-L56) | .cuh | Native symbols: __launch_bounds__, rel_proj_small_t |
| [python/sglang/kernels/jit/csrc/inkling/inkling_row_scale.cuh :L32-L56](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/inkling_row_scale.cuh#L32-L56) | .cuh | Native symbols: __launch_bounds__, row_scale_launch, row_scale, row_compact |
| [python/sglang/kernels/jit/csrc/inkling/update_sconv_cache.cuh :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/inkling/update_sconv_cache.cuh#L27-L51) | .cuh | Native symbols: UpdateSconvParams, UpdateSconvCacheKernel, update_sconv_cache_kernel |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
