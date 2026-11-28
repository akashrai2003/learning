# JIT kernels: csrc/diffusion

**Scope:** python/sglang/kernels/jit/csrc/diffusion · **Tracked files:** 22 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 22 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/diffusion/bias_residual_add.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/bias_residual_add.cuh#L29-L53) | .cuh | Native symbols: Params, Kernel, kernel |
| [python/sglang/kernels/jit/csrc/diffusion/channel_rmsnorm_finish_silu.cuh :L35-L59](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/channel_rmsnorm_finish_silu.cuh#L35-L59) | .cuh | Native symbols: Params, Kernel, kernel |
| [python/sglang/kernels/jit/csrc/diffusion/channel_rmsnorm_silu_nhwc.cuh :L38-L62](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/channel_rmsnorm_silu_nhwc.cuh#L38-L62) | .cuh | Native symbols: Params, Kernel, kernel |
| [python/sglang/kernels/jit/csrc/diffusion/flux2_gated_resnorm.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/flux2_gated_resnorm.cuh#L29-L53) | .cuh | Native symbols: Params, WelfordState, Kernel, kernel |
| [python/sglang/kernels/jit/csrc/diffusion/flux2_token_cat_nvfp4.cuh :L34-L58](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/flux2_token_cat_nvfp4.cuh#L34-L58) | .cuh | Native symbols: Params, Kernel, kernel |
| [python/sglang/kernels/jit/csrc/diffusion/gelu_tanh_cat.cuh :L19-L43](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/gelu_tanh_cat.cuh#L19-L43) | .cuh | Native symbols: gelu_tanh_cat_kernel, gelu_tanh_cat |
| [python/sglang/kernels/jit/csrc/diffusion/helios_qk_rope.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/helios_qk_rope.cuh#L33-L57) | .cuh | Native symbols: HeliosQKRoPEKernel, helios_qk_rope_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/interleaved_rope_fp64.cuh :L78-L102](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/interleaved_rope_fp64.cuh#L78-L102) | .cuh | Native symbols: InterleavedRopeFP64Kernel, interleaved_rope_fp64_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/ltx25_decoder_rope.cuh :L39-L63](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/ltx25_decoder_rope.cuh#L39-L63) | .cuh | Native symbols: LTX25DecoderRopeKernel, ltx25_decoder_rope_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/minimax_h3_vae_output.cuh :L35-L59](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/minimax_h3_vae_output.cuh#L35-L59) | .cuh | Native symbols: Layout, ChannelStats, ByteRange, TemporalBlendWriteKernel, DenormClampKernel, temporal_blend_write_kernel, denorm_clamp_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/modulate_scale_shift.cuh :L38-L62](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/modulate_scale_shift.cuh#L38-L62) | .cuh | Native symbols: ModulateScaleShiftKernel, modulate_scale_shift_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/qknorm_complex_rope.cuh :L49-L73](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/qknorm_complex_rope.cuh#L49-L73) | .cuh | Native symbols: Rows, MutableRows, Params, RowIn, Kernel, kernel |
| [python/sglang/kernels/jit/csrc/diffusion/qknorm_rope.cuh :L17-L41](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/qknorm_rope.cuh#L17-L41) | .cuh | Native symbols: QKNormRopeParams, QKNormRopePackKVParams, QKNormRopeOutOfPlaceParams, QKNormRopeKernel, QKNormRopeOutOfPlaceKernel, QKNormRopePackKVKernel, fused_qknorm_rope_warp, fused_qkn… |
| [python/sglang/kernels/jit/csrc/diffusion/qwen_qkv_epilogue.cuh :L23-L47](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/qwen_qkv_epilogue.cuh#L23-L47) | .cuh | Native symbols: Params, QwenQKVEpilogueKernel, qwen_qkv_epilogue_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/residual_gate_add2.cuh :L44-L68](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/residual_gate_add2.cuh#L44-L68) | .cuh | Native symbols: ResidualGateAdd2Kernel, residual_gate_add2_vec_kernel, residual_gate_add2_scalar_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/timestep_embedding.cuh :L27-L51](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/timestep_embedding.cuh#L27-L51) | .cuh | Native symbols: timestep_embedding_kernel, timestep_embedding |
| [python/sglang/kernels/jit/csrc/diffusion/usp_relayout.cuh :L29-L53](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/usp_relayout.cuh#L29-L53) | .cuh | Native symbols: UspMergeHeadsKernel, usp_merge_heads_vec_kernel, usp_merge_heads_scalar_kernel |
| [python/sglang/kernels/jit/csrc/diffusion/vdn_delta_factors.cuh :L52-L76](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/vdn_delta_factors.cuh#L52-L76) | .cuh | Native symbols: Smem, VdnDeltaFactorsKernel, __launch_bounds__ |
| [python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100.cuh :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100.cuh#L24-L48) | .cuh | Native symbols: VsaBlockSparseSm100Kernel |
| [python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100/block_sparse_kernel_sm100a.cuh :L102-L126](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100/block_sparse_kernel_sm100a.cuh#L102-L126) | .cuh | Native symbols: WorkItem, desc_add_lo, tcgen05_mma_ws_f16_ss_1sm_lead, tcgen05_mma_ws_f16_ts_1sm_lead, decode_workitem, __cluster_dims__ |
| [python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100/block_sparse_launch_sm100a.cuh :L22-L46](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100/block_sparse_launch_sm100a.cuh#L22-L46) | .cuh | Native symbols: BlockSparseVsaArgs, block_sparse_supported, launch_block_sparse_sm100a |
| [python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100/primitives.cuh :L33-L57](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/diffusion/vsa_block_sparse_sm100/primitives.cuh#L33-L57) | .cuh | Native symbols: MbarrierPhaseTracker, PhaseTracker, EmptyPhaseTracker, ClcTileInfo, class, mbarrier_arrive, mbarrier_arrive_nostate, mbarrier_arrive_cluster_default |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
